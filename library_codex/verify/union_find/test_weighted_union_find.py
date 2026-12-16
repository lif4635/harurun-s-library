from fractions import Fraction
import json
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.union_find.WeightedUnionFind import WeightedUnionFind, RollbackWeightedUnionFind


def graph_state(n, edges):
    graph = [[] for _ in range(n)]
    for edge in edges:
        if edge is not None:
            a, b, d = edge
            graph[a].append((b, d))
            graph[b].append((a, -d))
    groups = [-1] * n
    values = [0] * n
    sizes = []
    for start in range(n):
        if groups[start] >= 0:
            continue
        groups[start] = len(sizes)
        queue = [start]
        for a in queue:
            for b, d in graph[a]:
                if groups[b] < 0:
                    groups[b] = groups[start]
                    values[b] = values[a] + d
                    queue.append(b)
                else:
                    assert values[b] == values[a] + d
        sizes.append(len(queue))
    return groups, values, sizes


def check(solver, edges):
    groups, values, sizes = graph_state(solver.n, edges)
    assert solver.component_count == len(sizes)
    for a in range(solver.n):
        if isinstance(solver, RollbackWeightedUnionFind):
            root, offset = solver.find(a)
            assert solver.leader(a) == root
            assert offset == solver.weight(a)
        else:
            root = solver.find(a)
            assert type(root) is int
        assert groups[root] == groups[a]
        assert solver.weight(a) == values[a] - values[root]
        assert solver.size(a) == sizes[groups[a]]
        for b in range(solver.n):
            together = groups[a] == groups[b]
            assert solver.same(a, b) == together
            assert solver.diff(a, b) == (values[b] - values[a] if together else None)


def test_random_consistent_constraints():
    rng = random.Random(502137)
    size = 200
    values = [rng.randrange(-1000, 1001) for _ in range(size)]
    solver = WeightedUnionFind(size)
    for _ in range(5000):
        first = rng.randrange(size)
        second = rng.randrange(size)
        difference = values[second] - values[first]
        assert solver.merge(first, second, difference)
        assert solver.diff(first, second) == difference
    for first in range(size):
        for second in range(size):
            if solver.same(first, second):
                assert solver.diff(first, second) == values[second] - values[first]


def test_rollback_constraints():
    solver = RollbackWeightedUnionFind(5)
    initial = solver.snapshot()
    assert solver.merge(0, 1, 4)
    assert solver.merge(1, 2, -7)
    middle = solver.snapshot()
    assert solver.diff(0, 2) == -3
    assert solver.merge(2, 3, 9)
    assert solver.diff(0, 3) == 6
    assert not solver.merge(0, 3, 5)
    solver.rollback(middle)
    assert solver.diff(0, 2) == -3
    assert solver.diff(0, 3) is None
    solver.rollback(initial)
    assert solver.component_count == 5


@pytest.mark.parametrize("cls", [WeightedUnionFind, RollbackWeightedUnionFind])
def test_random_conflicts_and_rollback_against_graph(cls):
    rng = random.Random(121611)
    solver = cls(12)
    edges = []
    for _ in range(600):
        if cls is RollbackWeightedUnionFind and edges and rng.randrange(4) == 0:
            if rng.randrange(2):
                target = rng.randrange(len(edges) + 1)
                solver.rollback(target)
            else:
                target = len(edges) - 1
                solver.rollback()
            del edges[target:]
        else:
            a, b = rng.randrange(solver.n), rng.randrange(solver.n)
            groups, values, _ = graph_state(solver.n, edges)
            d = values[b] - values[a] if rng.randrange(2) else rng.randrange(-30, 31)
            valid = groups[a] != groups[b] or values[b] - values[a] == d
            assert solver.merge(a, b, d) is valid
            edges.append((a, b, d) if valid else None)
        check(solver, edges)
        if cls is RollbackWeightedUnionFind:
            assert solver.snapshot() == len(edges)


@pytest.mark.parametrize("cls", [WeightedUnionFind, RollbackWeightedUnionFind])
def test_root_swap_duplicates_self_and_exact_values(cls):
    solver = cls(5)
    edges = []
    for a, b, d in [(3, 4, Fraction(1, 3)), (0, 4, 10 ** 100), (1, 2, -7), (1, 0, -5)]:
        assert solver.merge(a, b, d) is True
        edges.append((a, b, d))
        check(solver, edges)
    assert solver.weight(0) != 0
    known = solver.diff(0, 4)
    count = solver.component_count
    assert solver.merge(0, 4, known) is True
    assert solver.merge(0, 4, known + 1) is False
    assert solver.merge(0, 0, 0) is True
    assert solver.merge(0, 0, Fraction(1, 7)) is False
    assert solver.component_count == count
    check(solver, edges)


@pytest.mark.parametrize("cls", [WeightedUnionFind, RollbackWeightedUnionFind])
def test_empty_and_single_vertex(cls):
    empty = cls(0)
    check(empty, [])
    if cls is RollbackWeightedUnionFind:
        assert empty.snapshot() == 0
        assert empty.rollback(0) is None
        with pytest.raises(IndexError):
            empty.rollback()
    solver = cls(1)
    assert solver.diff(0, 0) == 0
    assert solver.merge(0, 0, 1) is False
    assert solver.merge(0, 0, 0) is True
    check(solver, [])


def test_rollback_counts_calls_and_preserves_query_state():
    solver = RollbackWeightedUnionFind(4)
    assert solver.merge(0, 1, 5)
    saved = solver.snapshot()
    assert solver.merge(1, 2, -2)
    assert solver.merge(0, 2, 3)
    assert not solver.merge(0, 2, 4)
    assert solver.snapshot() == saved + 3
    arrays = solver.parent[:], solver.potential[:], solver.history[:]
    check(solver, [(0, 1, 5), (1, 2, -2)])
    assert arrays == (solver.parent, solver.potential, solver.history)
    for _ in range(2):
        assert solver.rollback() is None
        assert solver.diff(0, 2) == 3
    assert solver.rollback(saved) is None
    assert solver.diff(0, 2) is None
    assert solver.diff(0, 1) == 5
    for invalid in (-1, saved + 1):
        with pytest.raises(IndexError):
            solver.rollback(invalid)
        assert solver.snapshot() == saved
    solver.rollback(saved)
    assert solver.merge(1, 3, 9)
    assert solver.diff(0, 3) == 14
    solver.rollback(0)
    check(solver, [])


@pytest.mark.parametrize("cls", [WeightedUnionFind, RollbackWeightedUnionFind])
def test_balanced_merges_and_queries(cls):
    n = 1024
    solver = cls(n)
    width = 1
    while width < n:
        for a in range(0, n, width * 2):
            assert solver.merge(a, a + width, width)
        width *= 2
    for _ in range(2):
        for i in range(n):
            assert solver.diff(0, i) == i
            assert solver.size(i) == n
    if cls is RollbackWeightedUnionFind:
        assert solver.snapshot() == n - 1
        solver.rollback(0)
        assert solver.component_count == n
        assert all(solver.size(i) == 1 and solver.weight(i) == 0 for i in range(n))


def test_article_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/union_find/WeightedUnionFind.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    checks = "\nassert (first, second, again, conflict) == (True, True, True, False)\nassert (forward, backward, unknown, after) == (3, -3, None, 3)\nassert (saved, joined, root, offset, rejected, still_joined, separated, kept) == (1, 3, 0, 3, False, 3, None, 5)\n"
    exec(examples + checks, {})
    source, dependencies = build_standalone_code(root / "union_find/WeightedUnionFind.py", root)
    assert not dependencies
    assert "from library_codex" not in source
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "weighted_union_find.py"
    script.write_text(source + "\n" + examples + checks, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_catalog_contracts():
    root = Path(__file__).resolve().parents[2]
    catalog = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in catalog["modules"] if item["modulePath"] == "library_codex.union_find.WeightedUnionFind")
    classes = {item["name"]: item for item in module["classes"]}
    for name, cls in classes.items():
        assert "O(N)" in cls["constructorComplexity"]
        methods = {item["name"]: item for item in cls["methods"]}
        assert methods["merge"]["returnFormat"] == "bool"
        assert "成分を併合したかどうかではない" in methods["merge"]["returnDescription"]
        assert "w[second] - w[first]" in methods["diff"]["returnDescription"]
        assert "None" in methods["diff"]["returnFormat"]
        assert "代表" in methods["weight"]["returnDescription"]
        if name == "WeightedUnionFind":
            assert methods["find"]["returnFormat"] == "int"
            assert all("alpha(N)" in item["complexity"] for item in methods.values())
        else:
            assert methods["find"]["returnFormat"] == "tuple[int, number]"
            assert [part["name"] for part in methods["find"]["returnParts"]] == ["root", "offset"]
            assert "log(N+1)" in methods["merge"]["complexity"]
            assert "O(R+1)" in methods["rollback"]["complexity"]
            assert "IndexError" in methods["rollback"]["returnDescription"]
            assert "False" in methods["snapshot"]["returnDescription"]
