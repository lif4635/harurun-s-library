import random
import re
import subprocess
import sys
from itertools import permutations
from pathlib import Path

import pytest

from library_codex.graph.TopologicalSort import topological_sort


def _check_orders(n, edges):
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1
    valid = [list(p) for p in permutations(range(n))
             if all(p.index(u) < p.index(v) for u, v in edges)]
    for lex in (False, True):
        order, unique = topological_sort(graph, lex, check_unique=True)
        assert unique is (len(valid) == 1)
        if not valid:
            assert order is None
        elif lex:
            assert order == valid[0]
        else:
            assert order in valid
        assert topological_sort(graph, lex) == order
        assert topological_sort(graph, lex, check_unique=True, in_deg=tuple(indegree)) == (order, unique)


def test_all_digraphs_up_to_three_vertices():
    for n in range(4):
        for mask in range(1 << (n * n)):
            _check_orders(n, [divmod(i, n) for i in range(n * n) if mask >> i & 1])


def test_random_multigraphs_against_permutations():
    rng = random.Random(122302)
    for n in range(4, 8):
        for trial in range(24):
            p = rng.sample(range(n), n)
            edges = [(p[i], p[j]) for i in range(n) for j in range(i + 1, n)
                     for _ in range(rng.randrange(3))]
            if trial % 2:
                edges.append((p[-1], p[0]))
            rng.shuffle(edges)
            _check_orders(n, edges)


def test_fifo_lexicographical_and_cycles():
    assert topological_sort([[1, 2], [3], [3], []], True) == [0, 1, 2, 3]
    assert topological_sort([[1], [0]]) is None
    graph = [[3, 1], [], [], []]
    assert topological_sort(graph) == [0, 2, 3, 1]
    assert topological_sort(graph, True, check_unique=True) == ([0, 1, 2, 3], False)
    for lex in (False, True):
        assert topological_sort([], lex, check_unique=True) == ([], True)
        assert topological_sort([[1, 2], [3], [3], [4], [3]], lex, check_unique=True) == (None, False)


def test_parallel_weighted_edges_and_reusable_degrees():
    graph = [[(2, -5), (2, 1)], [], [(1, 0)]]
    saved = [row[:] for row in graph]
    degrees = [0, 1, 2]
    for lex in (False, True):
        assert topological_sort(graph, lex, check_unique=True) == ([0, 2, 1], True)
        assert topological_sort(graph, lex, in_deg=degrees) == [0, 2, 1]
        assert degrees == [0, 1, 2]
        assert graph == saved
    for wrong in ([], degrees + [0]):
        with pytest.raises(ValueError):
            topological_sort(graph, in_deg=wrong)


def test_ready_vertices_across_bit_blocks():
    for n in (31, 32, 33, 1024, 1025, 32769):
        graph = [[] for _ in range(n)]
        graph[-1] = list(reversed(range(n - 1)))
        assert topological_sort(graph, True, check_unique=True) == ([n - 1] + list(range(n - 1)), False)
    graph = [[] for _ in range(100)]
    graph[99] = [70, 60, 36]
    graph[36] = [1, 32]
    graph[1] = [0]
    prefix = [v for v in range(99) if v not in (70, 60, 36, 1, 32, 0)]
    assert topological_sort(graph, True) == prefix + [99, 36, 1, 0, 32, 60, 70]


def test_long_path():
    n = 100000
    graph = [[]] + [[i - 1] for i in range(1, n)]
    assert topological_sort(graph, check_unique=True) == (list(reversed(range(n))), True)


def test_article_and_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/graph/TopologicalSort.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert "check_unique=True" in examples
    exec(examples, {})
    bundle, _ = build_standalone_code(root / "graph/TopologicalSort.py", root)
    assert "from library_codex" not in bundle
    path = tmp_path / "topological_sort.py"
    path.write_text(bundle + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(path)], cwd=tmp_path, check=True, timeout=30)
