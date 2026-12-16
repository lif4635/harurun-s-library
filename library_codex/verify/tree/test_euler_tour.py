import random
import re
import subprocess
import sys
from pathlib import Path

from library_codex.tree.EulerTour import EulerTour
from library_codex.tree.HeavyLightDecomposition import HeavyLightDecomposition
from library_codex.tree.LCA import LCA


def test_euler_tour_random_lca_and_forest():
    rng = random.Random(615923)
    for size in range(1, 150):
        tree = [[] for _ in range(size)]
        for v in range(1, size):
            p = rng.randrange(v)
            _weight = rng.randrange(1, 21)
            tree[v].append(p)
            tree[p].append(v)
        root = rng.randrange(size)
        euler = EulerTour(tree, root)
        lca = LCA(tree, root)
        hld = HeavyLightDecomposition(tree, root)
        assert len(euler) == size * 2 - 1
        for node in range(size):
            left, right = euler.subtree_interval(node)
            assert left < right
            assert euler.tour[left] == node
        for _ in range(100):
            first = rng.randrange(size)
            second = rng.randrange(size)
            assert euler.lca(first, second) == hld.lca(first, second)
            assert euler.distance(first, second) == hld.dist(first, second)
            assert lca(first, second) == hld.lca(first, second)
            assert lca.dis(first, second) == hld.dist(first, second)

    forest = [[1], [0], [3], [2], []]
    euler = EulerTour(forest, 2)
    lca = LCA(forest, 2)
    assert euler.lca(2, 3) == 2
    assert euler.lca(0, 3) == -1
    assert euler.lca(4, 4) == 4
    assert lca(2, 3) == 2
    assert lca(0, 3) == -1
    assert lca.dis(0, 3) == -1


def test_empty_singleton_and_component_boundaries():
    assert len(EulerTour([])) == 0
    et = EulerTour([[1], [0], [], [4], [3]], root=3)
    assert et.tour == [3, 4, 3, 0, 1, 0, 2]
    assert et.idx(3) == (0, et.down[0])
    assert et.idx(0) == (3, et.down[2])
    assert et.idx(2) == (6, len(et))
    assert et.node_intervals(2, 2) == [(6, 7), (7, 7)]
    assert et.edge_intervals(2, 2) == [(7, 7), (7, 7)]
    assert et.node_intervals(3, 0) == et.edge_intervals(3, 0) == []
    assert et.lca(3, 0) == et.distance(3, 0) == -1


def test_signed_events_and_subtree_sums_against_direct_paths():
    rng = random.Random(2323)
    for n in range(1, 36):
        tree = [[] for _ in range(n)]
        for v in range(1, n):
            if n % 2 or rng.randrange(4):
                u = rng.randrange(v)
                weight = rng.randint(-100, 100)
                tree[u].append((v, weight))
                tree[v].append((u, weight))
        root = rng.randrange(n)
        et = EulerTour(tree, root)
        values = [rng.randint(-100, 100) for _ in tree]
        entries = [0] * len(et)
        nodes = [0] * len(et)
        edges = [0] * len(et)
        parent = [-2] * n
        subtree = values.copy()
        for start in [root, *range(n)]:
            if parent[start] != -2:
                continue
            parent[start] = -1
            order = [start]
            for v in order:
                for w, cost in tree[v]:
                    if w != parent[v]:
                        order.append(w)
                        parent[w] = v
                        edges[et.down[w]] = cost
                        edges[et.up[w]] = -cost
            for v in reversed(order[1:]):
                subtree[parent[v]] += subtree[v]
        assert et.parent == parent
        assert len(et) == 2 * n - parent.count(-1)
        for v, x in enumerate(values):
            l, r = et.idx(v)
            assert et.tour[l] == et.tour[r - 1] == v
            entries[l] = nodes[l] = x
            if parent[v] != -1:
                assert et.tour[r] == parent[v]
                nodes[r] = -x
        for start in range(n):
            l, r = et.subtree_interval(start)
            assert (l, r) == et.idx(start)
            assert sum(entries[l:r]) == subtree[start]
            seen = set()
            stack = [(start, values[start], 0, 0)]
            while stack:
                v, node_sum, edge_sum, distance = stack.pop()
                seen.add(v)
                ni = et.node_intervals(start, v)
                ei = et.edge_intervals(start, v)
                assert len(ni) == len(ei) == 2
                assert all(0 <= l <= r <= len(et) for l, r in ni + ei)
                assert sum(sum(nodes[l:r]) for l, r in ni) == node_sum
                assert sum(sum(edges[l:r]) for l, r in ei) == edge_sum
                assert et.distance(start, v) == distance
                for w, cost in tree[v]:
                    if w not in seen:
                        stack.append((w, node_sum + values[w], edge_sum + cost, distance + 1))
            for v in set(range(n)) - seen:
                assert et.node_intervals(start, v) == et.edge_intervals(start, v) == []


def test_article_and_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/tree/EulerTour.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    namespace = {}
    exec(examples, namespace)
    assert namespace["a"] == [1, 2, 8, -8, 16, -16, -2, 4, -4]
    bundle, _ = build_standalone_code(root / "tree/EulerTour.py", root)
    assert "from library_codex" not in bundle
    script = tmp_path / "euler_tour.py"
    script.write_text(bundle + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
