import random
import subprocess
import sys
from pathlib import Path

import pytest

from library_codex.graph.RangeEdgeGraph import RangeEdgeGraph
from library_codex.graph.RestorePath import restore_path
from library_codex.shortest_path.Dijkstra import dijkstra


def test_range_edge_graph_against_complete_expansion():
    rng = random.Random(40)
    for n in range(1, 40):
        for _ in range(12):
            compact = RangeEdgeGraph(n)
            explicit = [{} for _ in range(n)]
            for _ in range(rng.randint(1, 80)):
                kind = rng.randrange(4)
                a, b = sorted((rng.randrange(n + 1), rng.randrange(n + 1)))
                c, d = sorted((rng.randrange(n + 1), rng.randrange(n + 1)))
                cost = rng.randrange(10)
                if kind < 2:
                    a = rng.randrange(n)
                    b = a + 1
                if kind % 2 == 0:
                    c = rng.randrange(n)
                    d = c + 1
                if kind == 0:
                    compact.add_point_to_point(a, c, cost)
                elif kind == 1:
                    compact.add_point_to_range(a, c, d, cost)
                elif kind == 2:
                    compact.add_range_to_point(a, b, c, cost)
                else:
                    compact.add_range_to_range(a, b, c, d, cost)
                for u in range(a, b):
                    for v in range(c, d):
                        explicit[u][v] = min(cost, explicit[u].get(v, cost))
            adjacency = [list(row.items()) for row in explicit]
            for start in rng.sample(range(n), min(n, 5)):
                dist, prev = dijkstra(compact.graph, start)
                expected, _ = dijkstra(adjacency, start)
                assert dist[:n] == expected
                for goal in range(n):
                    path = compact.original_path(restore_path(prev, goal, start))
                    if expected[goal] == float("inf"):
                        assert path == []
                    else:
                        assert path[0] == start and path[-1] == goal
                        assert sum(explicit[u][v] for u, v in zip(path, path[1:])) == expected[goal]


def test_every_interval_excludes_outside_vertices():
    for n in range(2, 12):
        for left in range(n + 1):
            for right in range(left, n + 1):
                g = RangeEdgeGraph(n)
                assert len(g) == 3 * n - 2
                assert sum(map(len, g.graph)) == 4 * n - 4
                g.add_range_to_range(left, right, 0, n, 3)
                assert len(g) == 3 * n - 2
                for start in range(n):
                    dist, _ = dijkstra(g.graph, start)
                    cost = 3 if left <= start < right else float("inf")
                    assert dist[:n] == [0 if v == start else cost for v in range(n)]
                g = RangeEdgeGraph(n)
                g.add_range_to_range(0, n, left, right, 4)
                assert len(g) == 3 * n - 2
                for start in range(n):
                    dist, _ = dijkstra(g.graph, start)
                    expected = [4 if left <= v < right else float("inf") for v in range(n)]
                    expected[start] = 0
                    assert dist[:n] == expected


def test_path_through_bridge_and_singletons():
    g = RangeEdgeGraph(7)
    initial = len(g)
    g.add_point_to_range(0, 1, 3, 2)
    g.add_range_to_range(2, 4, 4, 7, 5)
    assert len(g) == initial + 1
    dist, prev = dijkstra(g.graph, 0)
    assert dist[:7] == [0, 2, 2, float("inf"), 7, 7, 7]
    path = restore_path(prev, 6, 0)
    assert initial in path
    assert g.original_path(path) == [0, 2, 6]
    assert g.original_path(iter([2, initial, 2, 6])) == [2, 2, 6]
    g.add_range_to_range(0, 1, 3, 6, 3)
    g.add_range_to_range(3, 6, 6, 7, 1)
    assert len(g) == initial + 1
    assert dijkstra(g.graph, 0)[0][6] == 4


def test_custom_zero_and_distinct_bridges():
    zero = object()
    g = RangeEdgeGraph(7, zero=zero)
    assert all(w is zero for row in g.graph for _, w in row)
    initial = len(g)
    g.add_range_to_range(2, 4, 4, 7, 5)
    g.add_range_to_range(2, 4, 4, 7, 6)
    assert len(g) == initial + 2
    for bridge in range(initial, len(g)):
        assert all(w is zero for _, w in g.graph[bridge])
    assert {w for row in g.graph for _, w in row} == {zero, 5, 6}


def test_zero_size_empty_ranges_and_validation():
    with pytest.raises(ValueError):
        RangeEdgeGraph(-1)
    empty = RangeEdgeGraph(0)
    empty.add_range_to_range(0, 0, 0, 0, 4)
    assert empty.graph == [] and empty.original_path([]) == []
    g = RangeEdgeGraph(1)
    g.add_range_to_range(0, 1, 1, 1, 0)
    g.add_point_to_range(0, 0, 0, 3)
    g.add_range_to_point(1, 1, 0, 4)
    assert g.graph == [[]]
    g.add_range_to_range(0, 1, 0, 1, 0)
    g.add_edge(0, 0, -1)
    assert g.graph == [[(0, 0), (0, -1)]]
    with pytest.raises(IndexError):
        g.add_edge(0, 1, 0)
    with pytest.raises(IndexError):
        g.add_point_to_range(-1, 0, 1, 0)
    with pytest.raises(IndexError):
        g.add_range_to_point(1, 0, 0, 0)
    with pytest.raises(IndexError):
        g.add_range_to_range(0, 0, 0, 2, 0)
    for invalid in (-1, len(g)):
        with pytest.raises(IndexError):
            g.original_path([0, invalid])


def test_standalone_range_edge_graph(tmp_path, monkeypatch):
    root = Path(__file__).resolve().parents[2]
    monkeypatch.syspath_prepend(str(root / "tools"))
    from build_library_catalog import build_standalone_code

    bundle, dependencies = build_standalone_code(root / "graph/RangeEdgeGraph.py", root)
    assert not dependencies
    sample = """
g = RangeEdgeGraph(7)
g.add_range_to_range(2, 4, 4, 7, 5)
stack = [(2, [2], 0)]
while stack:
    u, path, cost = stack.pop()
    if u == 6:
        assert g.original_path(path) == [2, 6] and cost == 5
        break
    for v, w in g.graph[u]:
        stack.append((v, path + [v], cost + w))
else:
    raise AssertionError
"""
    subprocess.run([sys.executable, "-I", "-c", bundle + sample], cwd=tmp_path, check=True, timeout=10)
