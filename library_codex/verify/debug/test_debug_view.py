import contextlib
import io
import json
import os
import tempfile
import unittest
import random
from unittest.mock import patch

from library_codex.debug.DebugView import dump, dump_array, dump_flow, dump_graph
from library_codex.graph_flow.MaxFlow import MaxFlowGraph
from library_codex.graph_flow.MinCostFlow import MinCostFlowGraph
from library_codex.graph_flow.MinCostBFlow import MinCostBFlow
from library_codex.graph_flow.PushRelabel import PushRelabel
from library_codex.fenwick_tree.BIT import BIT
from library_codex.segment_tree.SegTree import SegTree


class TestDebugView(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)

    def read(self, path):
        with open(path, encoding="utf-8") as stream:
            return json.load(stream)

    def dump_text(self, data):
        return "".join(segment["text"] for segment in data["segments"])

    def test_flow_snapshots_do_not_mutate(self):
        g = MaxFlowGraph(4)
        for edge in [(0, 1, 3), (0, 2, 2), (1, 2, 1), (1, 3, 2), (2, 3, 3), (2, 2, 8), (0, 1, 0)]:
            g.add_edge(*edge)
        g.flow(0, 3, 1)
        before = g.edges()
        path = dump_flow(g, 0, 3, directory=self.directory.name)
        partial = self.read(path)
        self.assertFalse(partial["minimumCut"])
        self.assertEqual(before, g.edges())
        g.flow(0, 3)
        self.assertEqual(path, dump_flow(g, 0, 3, directory=self.directory.name))
        result = self.read(path)
        self.assertTrue(result["minimumCut"])
        self.assertEqual(result["edges"][0]["flow"], "3")
        self.assertEqual(result["edges"][0]["reverse"], "3")
        g.change_edge(0, 3, 0)
        self.assertFalse(self.read(dump_flow(g, 0, 3, directory=self.directory.name))["minimumCut"])

    def test_cost_flow_and_large_integer(self):
        g = MinCostFlowGraph(2)
        g.add_edge(0, 1, 10 ** 30, 7)
        g.flow(0, 1, 10 ** 20)
        edge = self.read(dump_flow(g, 0, 1, directory=self.directory.name))["edges"][0]
        self.assertEqual(edge["capacity"], str(10 ** 30))
        self.assertEqual(edge["flow"], str(10 ** 20))
        self.assertEqual(edge["cost"], "7")

    def test_graph_and_array_protocol(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            path = dump_graph(2, [(0, 1, 10 ** 30), (1, 1)], directed=True,
                              labels=["<script>", "終点"], positions=[(0, 0), (2, 4)], directory=self.directory.name)
        result = self.read(path)
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(result["nodes"][1]["position"], [2.0, 4.0])
        self.assertEqual(result["edges"][0]["weight"], str(10 ** 30))
        class Values:
            def tolist(self):
                return [0, 10 ** 30, "</script>"]
        array = self.read(dump_array(Values(), directory=self.directory.name))
        self.assertEqual(array["kind"], "dump")
        self.assertEqual(self.dump_text(array), "[0, " + str(10 ** 30) + ", '</script>']")
        self.assertEqual(self.read(dump_graph(0, [], directory=self.directory.name))["nodes"], [])

    def test_atomic_failure_and_bounds(self):
        path = dump_array([1], directory=self.directory.name)
        with patch("os.replace", side_effect=OSError("failure")):
            with self.assertRaises(OSError):
                dump_array([2], directory=self.directory.name)
        self.assertEqual(self.dump_text(self.read(path)), "[1]")
        self.assertFalse(any(name.endswith(".tmp") for name in os.listdir(self.directory.name)))
        for n, edges in [(501, []), (1, [(0, 1)]), (1, [(0, 0)] * 3001), (1, [(0, 0, float("inf"))])]:
            with self.assertRaises(ValueError):
                dump_graph(n, edges, directory=self.directory.name)
        with self.assertRaises(ValueError):
            dump_array(range(10001), directory=self.directory.name)
        with self.assertRaises(ValueError):
            dump_array(["x" * 2100000], directory=self.directory.name)
        self.assertEqual(self.dump_text(self.read(path)), "[1]")

    def test_environment_and_name_is_not_a_path(self):
        with patch.dict(os.environ, {"HARU_DUMP_DIR": self.directory.name}):
            path = dump_array([3], name="../../unsafe")
        self.assertEqual(os.path.dirname(path), self.directory.name)
        self.assertEqual(self.read(path)["name"], "../../unsafe")

    def test_named_dump_recognizes_expression_source_and_infinity(self):
        INF = 10 ** 18
        dist = [0, 4, INF // 2 - 1, INF // 2, INF - 1, INF, -INF // 2, -INF, float("inf"), None]
        result = self.read(dump(dist, directory=self.directory.name))
        self.assertEqual(result["name"], "dist")
        self.assertEqual(result["expression"], "dist")
        self.assertEqual(self.dump_text(result), "[0, 4, 499999999999999999, INF, INF, INF, -INF, -INF, INF, None]")
        symbols = [segment for segment in result["segments"] if segment.get("kind") == "symbol"]
        self.assertEqual([segment["text"] for segment in symbols], ["INF", "INF", "INF", "-INF", "-INF", "INF"])
        self.assertEqual(symbols[0]["raw"], str(INF // 2))
        self.assertTrue(result["source"]["file"].endswith("test_debug_view.py"))
        self.assertGreater(result["source"]["line"], 0)

    def test_lowercase_inf_uses_half_as_cutoff(self):
        inf = 10 ** 18
        values = [inf // 2 - 1, inf // 2, inf - 1, -inf // 2, -(inf // 2 - 1)]
        result = self.read(dump(values, directory=self.directory.name))
        self.assertEqual(self.dump_text(result), "[499999999999999999, inf, inf, -inf, -499999999999999999]")

    def test_dump_can_be_disabled_without_touching_standard_output(self):
        with patch.dict(os.environ, {"HARU_DUMP_ENABLED": "0"}):
            self.assertIsNone(dump([1, 2, 3], directory=self.directory.name))
            self.assertIsNone(dump_graph(0, [], directory=self.directory.name))
        self.assertEqual(os.listdir(self.directory.name), [])

    def test_nested_values_cycles_and_shared_values(self):
        shared = [1, (2,)]
        values = {"a": shared, "b": shared, "c": {4, 3}}
        result = self.read(dump(values, directory=self.directory.name))
        self.assertEqual(self.dump_text(result), "{'a': [1, (2,)], 'b': [1, (2,)], 'c': {3, 4}}")
        shared.append(shared)
        self.assertEqual(self.dump_text(self.read(dump(shared, directory=self.directory.name))), "[1, (2,), <cycle>]")
        deep = 1
        for _ in range(100):
            deep = [deep]
        self.assertEqual(self.dump_text(self.read(dump(deep, directory=self.directory.name))), "[" * 10 + "…" + "]" * 10)

    def test_disabled_dump_does_not_consume_input(self):
        def values():
            raise AssertionError("input consumed")
            yield 1
        with patch.dict(os.environ, {"HARU_DUMP_ENABLED": "off"}):
            self.assertIsNone(dump_array(values(), directory=self.directory.name))
            self.assertIsNone(dump_flow(None, directory=self.directory.name))
        self.assertEqual(os.listdir(self.directory.name), [])

    def test_unbounded_iterator_is_rejected(self):
        import itertools
        with self.assertRaises(ValueError):
            dump_array(itertools.count(), directory=self.directory.name)
        self.assertEqual(os.listdir(self.directory.name), [])

    def test_source_mapping_and_millisecond_timestamp(self):
        import inspect
        import time
        start = int(time.time() * 1000)
        with patch.dict(os.environ, {"HARU_DUMP_SOURCE": "solution.py", "HARU_DUMP_SOURCE_START": "10"}):
            expected = inspect.currentframe().f_lineno + 1
            result = self.read(dump(42, directory=self.directory.name))
        self.assertEqual(result["source"], {"file": os.path.abspath("solution.py"), "line": expected - 9})
        self.assertGreaterEqual(result["capturedAt"], start)
        self.assertLessEqual(result["capturedAt"], int(time.time() * 1000))

    def test_viewer_segment_limit_preserves_previous_snapshot(self):
        path = dump([1], name="bounded", directory=self.directory.name)
        with self.assertRaises(ValueError):
            dump([(1,)] * 4999, name="bounded", directory=self.directory.name)
        self.assertEqual(self.dump_text(self.read(path)), "[1]")

    def test_random_maxflow_backends(self):
        rng = random.Random(20261014)
        for backend in (MaxFlowGraph, PushRelabel):
            for _ in range(20):
                g = backend(6)
                for _ in range(20):
                    g.add_edge(rng.randrange(6), rng.randrange(6), rng.randrange(9))
                g.flow(0, 5)
                before = g.edges()
                result = self.read(dump_flow(g, 0, 5, directory=self.directory.name))
                self.assertEqual(result["reachable"], g.min_cut(0))
                self.assertTrue(result["minimumCut"])
                self.assertEqual(g.edges(), before)

    def test_bflow_and_real_array_structures(self):
        g = MinCostBFlow(2)
        g.add_edge(0, 1, -2, 5, 3)
        g.add_supply(0, 2)
        g.add_demand(1, 2)
        self.assertTrue(g.run()[0])
        edge = self.read(dump_flow(g, directory=self.directory.name))["edges"][0]
        self.assertEqual((edge["lower"], edge["flow"], edge["reverse"]), ("-2", "2", "4"))
        for values in (BIT([2, 5, 7]), SegTree(min, 10 ** 9, [2, 5, 7])):
            self.assertEqual(self.dump_text(self.read(dump_array(values, directory=self.directory.name))), "[2, 5, 7]")
            self.assertEqual(values.tolist(), [2, 5, 7])


if __name__ == "__main__":
    unittest.main()
