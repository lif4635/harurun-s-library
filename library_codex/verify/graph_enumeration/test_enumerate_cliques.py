import itertools
import random

import pytest

from library_codex.graph.GraphFromEdges import graph_from_edges
from library_codex.graph_enumeration.EnumerateCliques import enumerate_cliques


def test_clique_enumeration_against_all_subsets():
    rng = random.Random(4)
    for n in range(10):
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        for _ in range(60):
            edges = [edge for edge in pairs if rng.randrange(2)]
            graph = graph_from_edges(n, edges)
            edge_set = set(edges)
            expected = set()
            for mask in range(1, 1 << n):
                vertices = tuple(v for v in range(n) if mask >> v & 1)
                if all((u, v) in edge_set
                       for u, v in itertools.combinations(vertices, 2)):
                    expected.add(vertices)
            actual = {tuple(vertices) for vertices in enumerate_cliques(graph)}
            assert actual == expected
            called = []
            count = enumerate_cliques(graph, called.append, include_empty=True)
            assert count == len(called) == len(expected) + 1
            assert [] in called


def test_order_and_independent_callback_lists():
    graph = [[1, 0, 2, 1], [2, 0, 0], [1, 2, 0], []]
    expected = [[], [0], [0, 2], [0, 1], [0, 1, 2], [1], [1, 2], [2], [3]]
    assert enumerate_cliques(graph, include_empty=True) == expected
    seen = []

    def collect(vertices):
        seen.append(vertices[:])
        vertices.clear()

    assert enumerate_cliques(graph, collect, True) == len(expected)
    assert seen == expected
    assert enumerate_cliques(graph) == expected[1:]


@pytest.mark.parametrize("n", [8, 63, 64, 100])
def test_prefix_products(n):
    vertices = [0, 2, 4, n - 2, n - 1]
    edges = list(itertools.combinations(vertices, 2)) + [(2, 3), (3, 4)]
    graph = graph_from_edges(n, edges + edges[::-1])
    graph[2].append(2)
    weights = [v + 2 for v in range(n)]
    products = [1] * (n + 1)
    seen = []

    def collect(row):
        k = len(row)
        products[k] = products[k - 1] * weights[row[-1]]
        expected = 1
        for v in row:
            expected *= weights[v]
        assert products[k] == expected
        seen.append(row[:])
        row.clear()

    assert enumerate_cliques(graph, collect) == n - 5 + 31 + 3
    assert seen == enumerate_cliques(graph)


def test_sparse_cliques_with_shared_hub():
    rng = random.Random(71)
    hub = 256
    others = [v for v in range(513) if v != hub]
    rng.shuffle(others)
    edges = [(v, hub) for v in others]
    expected = [(hub,)]
    for i in range(0, len(others), 8):
        block = sorted(others[i:i + 8])
        local = {e for e in itertools.combinations(block, 2) if rng.randrange(2)}
        edges.extend(local)
        for k in range(1, 9):
            for clique in itertools.combinations(block, k):
                if all(e in local for e in itertools.combinations(clique, 2)):
                    expected.extend((clique, tuple(sorted(clique + (hub,)))))
    expected.sort(key=lambda c: (c[0], tuple(-v for v in c[1:])))
    graph = graph_from_edges(513, edges)
    assert list(map(tuple, enumerate_cliques(graph))) == expected


@pytest.mark.parametrize("center", [None, 0, 15000, 29999])
def test_sparse_tree_callback(center):
    n = 30000
    if center is None:
        edges = ((v - 1, v) for v in range(1, n))
    else:
        edges = ((center, v) for v in range(n) if v != center)
    counts = [0, 0, 0]

    def collect(vertices):
        counts[len(vertices)] += 1

    assert enumerate_cliques(graph_from_edges(n, edges), collect) == 2 * n - 1
    assert counts == [0, n, n - 1]
