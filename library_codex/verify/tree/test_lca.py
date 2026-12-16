import inspect
import random
import re
import runpy
import subprocess
import sys
from collections import deque
from itertools import product
from pathlib import Path

from library_codex.tree.LCA import LCA


ROOT = Path(__file__).resolve().parents[3]
Original = runpy.run_path(str(ROOT / "library/tree/LCA.py"))["LCA"]


def test_existing_call_signatures():
    for name in ("__init__", "__call__", "dis"):
        assert list(inspect.signature(getattr(LCA, name)).parameters) == list(
            inspect.signature(getattr(Original, name)).parameters
        )
    lca = LCA(edge=[[1], [0, 2], [1]], root=0)
    assert lca(u=1, v=2) == 1
    assert lca.dis(u=0, v=2) == 2
    assert not hasattr(lca, "dist")


def test_original_and_bfs_random():
    rng = random.Random(321)
    for n in range(2, 65):
        edge = [[] for _ in range(n)]
        for v in range(1, n):
            p = rng.randrange(v)
            edge[p].append(v)
            edge[v].append(p)
        root = rng.randrange(n)
        old, new = Original(edge, root), LCA(edge, root)
        parent = [-1] * n
        depth = [0] * n
        order = [root]
        for v in order:
            for w in edge[v]:
                if w != parent[v]:
                    parent[w] = v
                    depth[w] = depth[v] + 1
                    order.append(w)
        for u in range(n):
            dist = [-1] * n
            dist[u] = 0
            que = deque([u])
            while que:
                v = que.popleft()
                for w in edge[v]:
                    if dist[w] < 0:
                        dist[w] = dist[v] + 1
                        que.append(w)
            for v in range(n):
                a, b = u, v
                while depth[a] > depth[b]:
                    a = parent[a]
                while depth[b] > depth[a]:
                    b = parent[b]
                while a != b:
                    a, b = parent[a], parent[b]
                assert new(u, v) == old(u, v) == a
                assert new.dis(u, v) == old.dis(u, v) == dist[v]


def test_singleton_and_forest_extensions():
    assert LCA([]).n == 0
    assert LCA([[]])(0, 0) == 0
    assert LCA([[]]).dis(0, 0) == 0
    lca = LCA([[1], [0], []])
    assert lca(0, 2) == lca.dis(0, 2) == -1
    assert lca.on_path(1, 0, 1)
    assert lca.path_intersection(0, 1, 1, 1) == (1, 1)


def test_preorder_intervals_and_ancestors():
    rng = random.Random(913)
    for n in range(1, 51):
        edge = [[] for _ in range(n)]
        for v in range(1, n):
            if rng.randrange(4):
                u = rng.randrange(v)
                edge[u].append(v)
                edge[v].append(u)
        for neighbors in edge:
            rng.shuffle(neighbors)
        root = rng.randrange(n)
        tree = LCA(edge, root)
        ancestors = [set() for _ in edge]
        order = []
        for start in [root, *range(n)]:
            if ancestors[start]:
                continue
            stack = [(start, set())]
            while stack:
                v, above = stack.pop()
                ancestors[v] = above | {v}
                order.append(v)
                for w in reversed(edge[v]):
                    if w not in above:
                        stack.append((w, ancestors[v]))
        for pos, u in enumerate(order):
            descendants = [v for v in order if u in ancestors[v]]
            end = pos + len(descendants)
            assert tree.subtree(u) == (pos, end)
            assert tree.subtree(u, edge=True) == (pos + 1, end)
            assert order[pos:end] == descendants
            for v in range(n):
                assert tree.is_ancestor(u, v) is (u in ancestors[v])


def tree_path(tree, source, target):
    parent = [-1] * len(tree)
    parent[source] = source
    queue = [source]
    for vertex in queue:
        if vertex == target:
            break
        for other in tree[vertex]:
            if parent[other] < 0:
                parent[other] = vertex
                queue.append(other)
    result = []
    vertex = target
    while vertex != source:
        result.append(vertex)
        vertex = parent[vertex]
    result.append(source)
    return result[::-1]


def test_lca_path_intersection_random():
    rng = random.Random(103875)
    for size in range(1, 80):
        tree = [[] for _ in range(size)]
        for vertex in range(1, size):
            parent = rng.randrange(vertex)
            tree[vertex].append(parent)
            tree[parent].append(vertex)
        solver = LCA(tree)
        for _ in range(1000):
            first, second, third, fourth = [rng.randrange(size) for _ in range(4)]
            path1 = tree_path(tree, first, second)
            path2 = tree_path(tree, third, fourth)
            common = set(path1) & set(path2)
            result = solver.path_intersection(first, second, third, fourth)
            if not common:
                assert result is None
                continue
            assert result is not None
            begin, end = result
            assert set(tree_path(tree, begin, end)) == common
            for vertex in range(size):
                assert solver.on_path(vertex, first, second) == (vertex in path1)


def test_all_path_endpoints():
    cases = [
        ([[]], 0),
        ([[1], [0, 2], [1, 3], [2, 4], [3]], 2),
        ([[1, 2, 3, 4], [0], [0], [0], [0]], 3),
        ([[2, 1], [0, 4, 3], [5, 0], [1], [1], [2, 6], [5]], 5),
        ([[1], [0, 5], [], [4, 6], [3], [1], [3]], 6),
    ]
    for edge, root in cases:
        tree = LCA(edge, root)
        vertices = range(len(edge))
        paths = [[set() for _ in edge] for _ in edge]
        for start in vertices:
            paths[start][start] = {start}
            queue = [start]
            for v in queue:
                for w in edge[v]:
                    if not paths[start][w]:
                        paths[start][w] = paths[start][v] | {w}
                        queue.append(w)
        for v, a, b in product(vertices, repeat=3):
            assert tree.on_path(v, a, b) is (v in paths[a][b])
        for a, b, c, d in product(vertices, repeat=4):
            expected = paths[a][b] & paths[c][d]
            result = tree.path_intersection(a, b, c, d)
            if expected:
                assert isinstance(result, tuple)
                u, v = result
                assert u in expected and v in expected
                assert paths[u][v] == expected
            else:
                assert result is None


def test_weighted_chain_with_reverse_root():
    n = 2048
    edge = [[] for _ in range(n)]
    for v in range(1, n):
        edge[v - 1].append((v, 10))
        edge[v].append((v - 1, 10))
    tree = LCA(edge, n - 1)
    assert tree.dis(0, n - 1) == n - 1
    assert tree.is_ancestor(u=n - 1, v=0)
    assert not tree.is_ancestor(0, n - 1)
    assert tree.subtree(v=n - 1) == (0, n)
    assert tree.subtree(0, edge=True) == (n, n)
    assert tree.path_intersection(0, 42, 42, n - 1) == (42, 42)


def test_article_and_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = ROOT / "library_codex"
    article = (root / "docs/articles/tree/LCA.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    namespace = {}
    exec(examples, namespace)
    assert namespace["ordered"] == [10, 20, 40, 50, 30]
    bundle, _ = build_standalone_code(root / "tree/LCA.py", root)
    assert "from library_codex" not in bundle
    script = tmp_path / "lca.py"
    script.write_text(bundle + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
