import random
from itertools import combinations, product

import pytest

from library_codex.graph.GraphFromEdges import graph_from_edges
from library_codex.graph_enumeration.ChromaticNumber import (
    chromatic_number,
    chromatic_number_from_edges,
    minimum_vertex_coloring,
)


def _brute_chromatic(graph):
    n = len(graph)
    if n == 0:
        return 0
    color = [-1] * n
    for k in range(1, n + 1):
        stack = [(0, 0)]
        while stack:
            v, next_color = stack.pop()
            if v == n:
                return k
            if next_color == k:
                color[v] = -1
                continue
            stack.append((v, next_color + 1))
            if all(color[u] != next_color for u in graph[v] if u < v):
                color[v] = next_color
                stack.append((v + 1, 0))
    return n


def _check_coloring(n, edges, expected=None):
    graph = graph_from_edges(n, edges)
    if expected is None:
        expected = _brute_chromatic(graph)
    original_graph = [row[:] for row in graph]
    original_edges = edges[:]
    assert chromatic_number(graph) == expected
    assert chromatic_number(graph, exact=True) == expected
    assert chromatic_number_from_edges(n, edges) == expected
    assert chromatic_number_from_edges(n, edges, exact=True) == expected
    colors = minimum_vertex_coloring(graph)
    assert graph == original_graph
    assert edges == original_edges
    assert isinstance(colors, list)
    assert len(colors) == n
    assert all(type(c) is int for c in colors)
    assert set(colors) == set(range(expected))
    for u, v in edges:
        assert colors[u] != colors[v]


def _cycle(start, size):
    return [(start + i, start + (i + 1) % size) for i in range(size)]


def test_subset_fallback(monkeypatch):
    import library_codex.graph_enumeration.ChromaticNumber as module

    graph = graph_from_edges(9, _cycle(0, 7) + [(7, 8)])
    monkeypatch.setattr(module, "_search", lambda *args: None)
    assert chromatic_number(graph) == 3
    assert chromatic_number(graph, exact=True) == 3


def test_chromatic_number_against_bruteforce():
    rng = random.Random(0)
    for n in range(11):
        pairs = list(combinations(range(n), 2))
        for _ in range(80):
            edges = [edge for edge in pairs if rng.randrange(2)]
            _check_coloring(n, edges)


@pytest.mark.parametrize("n, edges, expected", [
    (0, [], 0),
    (1, [], 1),
    (8, [], 1),
    (4, [(1, 0), (0, 1), (1, 0), (1, 2)], 2),
    (59, _cycle(0, 59), 3),
    (60, list(combinations(range(60), 2)), 60),
])
def test_coloring_boundaries(n, edges, expected):
    _check_coloring(n, edges, expected)


def test_coloring_articulation_points_and_bridges():
    edges = list(combinations(range(5), 2))
    edges += _cycle(4, 5) + [(8, 9), (9, 10)] + _cycle(10, 3)
    edges += _cycle(13, 4)
    _check_coloring(18, edges, 5)


def test_coloring_join_of_odd_cycles():
    edges = _cycle(0, 5) + _cycle(5, 7)
    edges.extend(product(range(5), range(5, 12)))
    _check_coloring(12, edges, 6)


def test_coloring_triangle_free_four_chromatic_graph():
    cycle = _cycle(0, 5)
    edges = cycle + [(u + 5, v) for u, v in cycle] + [(u, v + 5) for u, v in cycle]
    edges += [(u, 10) for u in range(5, 10)]
    _check_coloring(11, edges, 4)
