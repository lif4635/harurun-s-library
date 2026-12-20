import random

import pytest

from library_codex.graph_connectivity.CutConnectivity import CutConnectivity
from library_codex.graph_connectivity.LowLink import LowLink


def _components(n, edges, vertex=-1, edge_id=-1):
    graph = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        if i != edge_id and vertex not in (u, v):
            graph[u].append(v)
            graph[v].append(u)
    reachable = [set() for _ in range(n)]
    count = 0
    for start in range(n):
        if start == vertex or reachable[start]:
            continue
        count += 1
        seen = {start}
        queue = [start]
        for u in queue:
            reachable[u] = seen
            for v in graph[u]:
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
    return reachable, count


def test_all_deletions_against_bfs():
    rng = random.Random(149)
    for n in range(1, 10):
        for _ in range(40):
            edges = [(rng.randrange(n), rng.randrange(n))
                     for _ in range(rng.randrange(2 * n + 1))]
            cut = CutConnectivity(n, edges)
            counts = []
            for x in range(n):
                reach, count = _components(n, edges, vertex=x)
                counts.append(count)
                for u in range(n):
                    assert cut.size_without_vertex(u, x) == len(reach[u])
                    for v in range(n):
                        assert cut.without_vertex(u, v, x) is (v in reach[u])
            assert cut.tolist() == counts
            for i in range(len(edges)):
                reach, _ = _components(n, edges, edge_id=i)
                for u in range(n):
                    assert cut.size_without_edge(u, i) == len(reach[u])
                    for v in range(n):
                        assert cut.without_edge(u, v, i) is (v in reach[u])


def test_lowlink_reuse_parallel_edges_and_debug_output():
    graph = LowLink(8)
    for u, v in [(0, 1), (1, 2), (1, 3), (3, 0), (1, 4), (4, 1), (5, 6), (7, 7)]:
        graph.add_edge(u, v)
    cut = CutConnectivity(graph)
    counts = [3, 5, 3, 3, 3, 3, 3, 2]
    assert cut.tolist() == counts
    assert str(cut) == str(counts)
    assert repr(cut) == f"CutConnectivity({counts})"
    assert cut.without_vertex(0, 3, 1)
    assert not cut.without_vertex(2, 4, 1)
    assert not cut.without_vertex(0, 5, 7)
    assert cut.size_without_vertex(5, 1) == 2
    assert cut.without_edge(1, 4, 4)
    assert cut.without_edge(1, 4, 5)
    assert not cut.without_edge(0, 2, 1)
    assert cut.size_without_edge(0, 6) == 5
    assert CutConnectivity(graph.build()).tolist() == counts


def test_empty_singleton_and_root_cut():
    assert CutConnectivity(0, []).tolist() == []
    assert CutConnectivity(3).tolist() == [2, 2, 2]
    with pytest.raises(ValueError):
        CutConnectivity(LowLink(2), [(0, 1)])
    cut = CutConnectivity(1, [(0, 0)])
    assert cut.tolist() == [0]
    assert not cut.without_vertex(0, 0, 0)
    assert cut.size_without_vertex(0, 0) == 0
    assert cut.without_edge(0, 0, 0)
    cut = CutConnectivity(5, [(0, 4), (0, 2), (0, 1), (0, 3)])
    assert cut.tolist() == [4, 1, 1, 1, 1]
    assert not cut.without_vertex(4, 3, 0)
    assert cut.size_without_vertex(3, 0) == 1


def test_out_of_range_ids():
    cut = CutConnectivity(3, [(0, 1)])
    for method, limits in (
        (cut.without_vertex, (3, 3, 3)),
        (cut.without_edge, (3, 3, 1)),
        (cut.size_without_vertex, (3, 3)),
        (cut.size_without_edge, (3, 1)),
    ):
        for i, limit in enumerate(limits):
            args = [0] * len(limits)
            for invalid in (-1, limit):
                args[i] = invalid
                with pytest.raises(IndexError):
                    method(*args)


def test_long_path():
    n = 20001
    cut = CutConnectivity(n, [(v, v - 1) for v in range(1, n)])
    mid = n // 2
    assert not cut.without_vertex(0, n - 1, mid)
    assert cut.size_without_vertex(0, mid) == mid
    assert not cut.without_edge(0, n - 1, mid)
    assert cut.size_without_edge(0, mid) == mid + 1
    assert cut.size_without_edge(n - 1, mid) == mid
