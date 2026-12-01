import inspect
import random
import runpy
from collections import deque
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
    assert LCA([[]])(0, 0) == 0
    assert LCA([[]]).dis(0, 0) == 0
    lca = LCA([[1], [0], []])
    assert lca(0, 2) == lca.dis(0, 2) == -1
    assert lca.on_path(1, 0, 1)
    assert lca.path_intersection(0, 1, 1, 1) == (1, 1)
