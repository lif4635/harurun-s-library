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


def test_restart_discards_partial_coloring(monkeypatch):
    import library_codex.graph_enumeration.ChromaticNumber as module

    search = module._search
    stopped = False

    def stop_once(adj, vertices, colors, budget):
        nonlocal stopped
        if not stopped:
            stopped = True
            colors[:] = [len(adj)] * len(adj)
            return None
        return search(adj, vertices, colors, budget)

    monkeypatch.setattr(module, "_search", stop_once)
    edges = _cycle(0, 5) + [(4, 5), (5, 6), (6, 7)]
    colors = minimum_vertex_coloring(graph_from_edges(9, edges))
    assert stopped
    assert set(colors) == {0, 1, 2}
    assert all(colors[u] != colors[v] for u, v in edges)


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


def test_relabelled_blocks_against_bruteforce():
    rng = random.Random(7201)
    for _ in range(60):
        labels = rng.sample(range(10), 10)
        edges = [(i, i + 1) for i in range(9)]
        for start in (0, 3, 6):
            edges.extend((u, v) for u, v in combinations(range(start, start + 4), 2)
                         if v > u + 1 and rng.randrange(2))
        edges = [(labels[u], labels[v]) for u, v in edges]
        expected = _brute_chromatic(graph_from_edges(10, edges))
        _check_coloring(10, edges, expected)
        _check_coloring(23, edges, expected)


def test_reuse_high_clique_colors_in_attached_triangles():
    edges = list(combinations(range(5), 2))
    n = 5
    for anchor in range(5):
        for _ in range(7):
            edges += [(anchor, n), (n, n + 1), (n + 1, anchor)]
            anchor = n + 1
            n += 2
    edges += _cycle(n, 4) + [(n + 3, n + 4)]
    labels = random.Random(7202).sample(range(n + 6), n + 6)
    _check_coloring(len(labels), [(labels[u], labels[v]) for u, v in edges], 5)


def test_deep_chain_of_bridges_ending_in_triangle():
    edges = [(i, i + 1) for i in range(1100)] + _cycle(1100, 3)
    colors = minimum_vertex_coloring(graph_from_edges(1103, edges))
    assert set(colors) == {0, 1, 2}
    assert all(colors[u] != colors[v] for u, v in edges)


def test_coloring_join_of_odd_cycles():
    edges = _cycle(0, 5) + _cycle(5, 7)
    edges.extend(product(range(5), range(5, 12)))
    _check_coloring(12, edges, 6)


def test_color_constraints_must_match_as_sets():
    edges = [(0, 1), (0, 5), (0, 6), (1, 3), (1, 4), (2, 3),
             (2, 4), (2, 5), (2, 6), (3, 6), (4, 5), (5, 7)]
    _check_coloring(8, edges)


def test_color_constraints_compared_after_undo():
    edges = [(0, 4), (0, 6), (1, 2), (1, 4), (1, 5), (1, 6), (2, 3),
             (2, 7), (3, 4), (3, 7), (4, 6), (5, 6), (5, 7)]
    _check_coloring(8, edges)


def test_symmetric_color_choices_in_one_block():
    from library_codex.graph_enumeration.ChromaticNumber import _adjacency_masks, _search

    edges = list(combinations(range(4), 2))
    edges.extend(product((0, 1), range(4, 36)))
    for i in range(4, 36, 4):
        edges.extend(_cycle(i, 4))
    edges.extend([(0, 36), (1, 37), (36, 37)])
    edges.extend(product((36, 37), range(38, 43)))
    edges.extend(_cycle(38, 5))
    adj = _adjacency_masks(graph_from_edges(43, edges))
    assert _search(adj, (1 << 43) - 1, None, 500) == 5
    rng = random.Random(7301)
    for _ in range(20):
        labels = rng.sample(range(43), 43)
        _check_coloring(43, [(labels[u], labels[v]) for u, v in edges], 5)


def test_almost_interchangeable_colors():
    rng = random.Random(7302)
    for _ in range(80):
        edges = list(combinations(range(3), 2))
        edges.extend((0, v) for v in range(3, 9))
        edges.extend((u, v) for u, v in combinations(range(1, 9), 2)
                     if v >= 3 and rng.randrange(4) == 0)
        _check_coloring(9, edges)


def test_coloring_triangle_free_four_chromatic_graph():
    cycle = _cycle(0, 5)
    edges = cycle + [(u + 5, v) for u, v in cycle] + [(u, v + 5) for u, v in cycle]
    edges += [(u, 10) for u in range(5, 10)]
    _check_coloring(11, edges, 4)
    for count in (2, 3):
        graph = edges + [(10, 11), (11, 12)]
        for start in range(13, 13 + 4 * count, 4):
            ring = [12, *range(start, start + 4), 12]
            graph.extend(zip(ring, ring[1:]))
        _check_coloring(13 + 4 * count, graph, 4)
