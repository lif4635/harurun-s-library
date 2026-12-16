import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from graph.DimensionExpandedGraph import DimensionExpandedGraph  # noqa: E402
from graph.GridToGraph import grid_to_graph  # noqa: E402
from graph.ReverseGraph import reverse_graph  # noqa: E402


def test_dimension_expanded_ids_neighbors_and_searches():
    expanded = DimensionExpandedGraph(3, 4, 5, extra=2)
    assert len(expanded) == 62
    for vertex in range(60):
        coordinate = expanded.coordinate(vertex)
        assert expanded.id(coordinate) == vertex
        assert all(sum(abs(a - b) for a, b in zip(coordinate, other)) == 1
                   for other in expanded.neighbors(coordinate))
    assert expanded.extra_id(1) == 61
    distance = expanded.bfs((0, 0, 0))
    for vertex in range(60):
        assert distance[vertex] == sum(expanded.coordinate(vertex))
    weighted = lambda v: [
        (expanded.id(to), (axis + 1) & 1)
        for to in expanded.neighbors(expanded.coordinate(v))
        for axis in [next(i for i, (a, b) in enumerate(
            zip(expanded.coordinate(v), to)) if a != b)]
    ] if v < 60 else []
    assert expanded.bfs01((0, 0, 0), weighted) == expanded.dijkstra(
        (0, 0, 0), weighted
    )


def test_reverse_and_grid_graph():
    graph = [[(1, 2), (2, 3)], [], [(1, 4)]]
    assert reverse_graph(graph) == [[], [(0, 2), (2, 4)], [(0, 3)]]
    grid = ["..#", ".#.", "..."]
    graph, to_id, coordinate = grid_to_graph(grid)
    assert to_id(2, 2) == 8 and coordinate(8) == (2, 2)
    assert sorted(graph[to_id(2, 2)]) == [to_id(1, 2), to_id(2, 1)]
    assert graph[to_id(0, 2)] == []
