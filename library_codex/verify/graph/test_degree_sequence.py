import json
import re
import subprocess
import sys
from itertools import combinations, product
from pathlib import Path
from random import Random

from library_codex.graph.DegreeSequence import (
    is_bigraphical,
    is_graphical,
    realize,
    realize_bipartite,
    realize_tree,
)
from library_codex.tools.build_library_catalog import build_standalone_code


def _graphical_sequences(n):
    edges = list(combinations(range(n), 2))
    sequences = set()
    for mask in range(1 << len(edges)):
        degree = [0] * n
        for index, (first, second) in enumerate(edges):
            if mask >> index & 1:
                degree[first] += 1
                degree[second] += 1
        sequences.add(tuple(degree))
    return sequences


def _check_graph(degree, expected):
    original = list(degree)
    assert is_graphical(degree) is expected
    edges = realize(degree)
    assert list(degree) == original
    if not expected:
        assert edges is None
        return
    actual = [0] * len(degree)
    assert isinstance(edges, list)
    assert len(edges) == len(set(tuple(sorted(edge)) for edge in edges))
    for first, second in edges:
        assert 0 <= first < len(degree) and 0 <= second < len(degree)
        assert first != second
        actual[first] += 1
        actual[second] += 1
    assert actual == original


def test_degree_sequence_matches_exhaustive_small_graphs_and_realize():
    rng = Random(5813)
    for n in range(1, 7):
        possible = _graphical_sequences(n)
        samples = list(possible)
        samples += [tuple(rng.randrange(n + 1) for _ in range(n)) for _ in range(500)]
        for degree in samples:
            _check_graph(degree, degree in possible)


def test_simple_boundaries_and_iterators():
    for degree in ([], [0], [0] * 19, [63] * 64, [1] * 100 + [100]):
        _check_graph(degree, True)
    for degree in ([-1, 1], [1], [0, 1], [3, 3, 1, 1], [10**100]):
        _check_graph(degree, False)
    assert is_graphical(degrees=iter([1, 0, 1]))
    edges = realize(degrees=iter([1, 0, 1]))
    assert len(edges) == 1 and set(edges[0]) == {0, 2}


def _tree_diameter(n, edges):
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    start = 0
    for _ in range(2):
        dist = [-1] * n
        dist[start] = 0
        queue = [start]
        for u in queue:
            for v in graph[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    queue.append(v)
        if len(queue) != n:
            return None
        start = queue[-1]
    return dist[start]


def _check_tree(degrees, diameter):
    original = list(degrees)
    edges = realize_tree(degrees=degrees)
    assert list(degrees) == original
    if diameter is None:
        assert edges is None
        return
    n = len(original)
    assert isinstance(edges, list) and len(edges) == n - 1
    actual = [0] * n
    for edge in edges:
        assert isinstance(edge, tuple)
        u, v = edge
        assert 0 <= u < n and 0 <= v < n and u != v
        actual[u] += 1
        actual[v] += 1
    assert actual == original
    assert _tree_diameter(n, edges) == diameter


def test_tree_matches_maximum_diameter_of_all_small_labeled_trees():
    for n in range(1, 7):
        best = {}
        for edges in combinations(combinations(range(n), 2), n - 1):
            diameter = _tree_diameter(n, edges)
            if diameter is None:
                continue
            degrees = [0] * n
            for u, v in edges:
                degrees[u] += 1
                degrees[v] += 1
            key = tuple(degrees)
            best[key] = max(best.get(key, -1), diameter)
        for degrees in product(range(n), repeat=n):
            _check_tree(degrees, best.get(degrees))


def test_tree_random_degree_sequences_and_invalid_sums():
    rng = Random(13027)
    for _ in range(150):
        n = rng.randint(2, 300)
        degrees = [1] * n
        for _ in range(n - 2):
            degrees[rng.randrange(n)] += 1
        _check_tree(degrees, 1 + sum(d > 1 for d in degrees))
        degrees[rng.randrange(n)] += 1
        _check_tree(degrees, None)


def test_tree_boundaries_iterators_and_long_path():
    for degrees in ([], [1], [0, 2, 2, 2], [-1, 3, 2, 2], [10**100, 1]):
        _check_tree(degrees, None)
    _check_tree([0], 0)
    _check_tree([1, 1], 1)
    _check_tree([3, 2, 2, 2, 1, 1, 1], 5)
    _check_tree([1] * 10000 + [10000], 2)
    _check_tree([1] + [2] * 10000 + [1], 10001)
    edges = realize_tree(iter([1, 3, 1, 1]))
    assert {tuple(sorted(edge)) for edge in edges} == {(0, 1), (1, 2), (1, 3)}


def _check_bipartite(left, right, expected):
    rows, cols = list(left), list(right)
    assert is_bigraphical(left, right) is expected
    edges = realize_bipartite(left, right)
    assert list(left) == rows and list(right) == cols
    if not expected:
        assert edges is None
        return
    assert isinstance(edges, list)
    assert len(edges) == len(set(edges))
    for i, j in edges:
        assert 0 <= i < len(rows) and 0 <= j < len(cols)
        rows[i] -= 1
        cols[j] -= 1
    assert not any(rows) and not any(cols)


def test_bipartite_matches_all_small_binary_matrices():
    for h, w in [*product(range(4), repeat=2), (2, 4), (4, 2)]:
        possible = set()
        for cells in product(range(2), repeat=h * w):
            rows = tuple(sum(cells[i * w:(i + 1) * w]) for i in range(h))
            cols = tuple(sum(cells[j::w]) for j in range(w))
            possible.add((rows, cols))
        for left in product(range(w + 1), repeat=h):
            for right in product(range(h + 1), repeat=w):
                _check_bipartite(left, right, (left, right) in possible)


def test_random_bipartite_margins_and_transposes():
    rng = Random(7166)
    for _ in range(200):
        h, w = rng.randint(1, 35), rng.randint(1, 35)
        density = rng.random()
        matrix = [[rng.random() < density for _ in range(w)] for _ in range(h)]
        rows = list(map(sum, matrix))
        cols = list(map(sum, zip(*matrix)))
        _check_bipartite(rows, cols, True)
        _check_bipartite(cols, rows, True)
        rows[rng.randrange(h)] += 1
        _check_bipartite(rows, cols, False)


def test_bipartite_boundaries_and_iterators():
    for left, right in (
        ([-1, 1], [0]),
        ([3], [1, 2]),
        ([2, 2, 0], [3, 1, 0]),
        ([1], []),
        ([10**100], [10**100]),
        ([0, 0], [1, -1]),
    ):
        _check_bipartite(left, right, False)
        _check_bipartite(right, left, False)
    assert is_bigraphical(left=iter([1]), right=iter([1]))
    assert realize_bipartite(left=iter([1]), right=iter([1])) == [(0, 0)]
    _check_bipartite([27] * 13, [13] * 27, True)
    _check_bipartite([0] * 4000 + [3], [1, 1] + [0] * 5000 + [1], True)


def test_article_catalog_and_standalone(tmp_path):
    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/graph/DegreeSequence.md").read_text(encoding="utf-8")
    example = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert "realize_bipartite" in example and "realize(" in example
    assert "realize_tree(" in example
    exec(example, {})
    source, dependencies = build_standalone_code(root / "graph/DegreeSequence.py", root)
    assert dependencies == []
    catalog = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    item = next(m for m in catalog["modules"] if m["modulePath"] == "library_codex.graph.DegreeSequence")
    assert item["standaloneCode"] == source
    methods = {f["name"]: f for f in item["functions"]}
    assert methods["realize"]["complexity"].startswith("O(N + M)")
    assert methods["realize_tree"]["complexity"].startswith("O(N)")
    assert "None" in methods["realize_tree"]["returnDescription"]
    assert "None" in methods["realize_bipartite"]["returnDescription"]
    assert methods["is_bigraphical"]["returnFormat"] == "bool"
    script = tmp_path / "main.py"
    example = re.sub(r"^from library_codex\..*$", "", example, flags=re.M)
    script.write_text(source + "\n" + example, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
