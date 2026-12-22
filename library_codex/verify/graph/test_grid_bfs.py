import random
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT.parent))

from library_codex.shortest_path.GridBFS import DIR4, grid_bfs, grid_path, grid_shortest_path


def test_grid_bfs_distance_matrix_and_goal():
    grid = [
        "...#.",
        ".#.#.",
        ".#...",
        "...#.",
    ]
    distance = grid_bfs(grid, (0, 0))
    assert distance[0][0] == 0
    assert distance[3][2] == 5
    assert distance[0][3] == -1
    assert grid_shortest_path(grid, (0, 0), (2, 4)) == 6
    assert grid_shortest_path(grid, (0, 0), (0, 3)) == -1
    assert grid_bfs([".#", ".."], (0, 1)) == [[-1, -1], [-1, -1]]


def test_grid_bfs_custom_moves_and_block_value():
    grid = [[0, 1, 0], [0, 0, 0], [1, 0, 0]]
    moves = ((1, 1), (1, -1), (-1, 1), (-1, -1))
    distance = grid_bfs(grid, (0, 0), moves=moves, blocked=1)
    assert distance[2][2] == 2
    assert distance[1][1] == 1


def test_multiple_sources_and_blocked_cells():
    grid = [".#....."]
    starts = [(0, 0), (0, 1), (0, 2), (0, 6), (0, 6)]
    distance = grid_bfs(grid, iter(starts))
    assert distance == [[0, -1, 0, 1, 2, 1, 0]]
    path = [(0, 6), (0, 5)]
    assert grid_path(distance, (0, 5)) == path
    assert grid_shortest_path(grid, iter(starts), (0, 5), restore=True) == (1, path)
    assert grid_shortest_path(grid, starts, (0, 1), restore=True) == (-1, [])
    assert grid_shortest_path(["."], (0, 0), (0, 0), restore=True) == (0, [(0, 0)])
    assert grid_bfs([".."], []) == [[-1, -1]]
    assert grid_shortest_path(["."], [], (0, 0), restore=True) == (-1, [])


def test_directed_jumps_with_iterators():
    grid = [[0, 1, 0, 1, 0]]
    moves = [(0, 2)]
    start, goal = (0, 0), (0, 4)
    expected = [start, (0, 2), goal]
    distance = grid_bfs(grid, start, iter(moves), 1)
    assert distance == [[0, -1, 1, -1, 2]]
    assert grid_path(distance, goal, iter(moves)) == expected
    assert grid_shortest_path(grid, start, goal, iter(moves), 1, restore=True) == (2, expected)
    assert grid_shortest_path(grid, goal, start, moves, 1) == -1
    with pytest.raises(ValueError):
        grid_path(distance, goal, [(0, -2)])


def test_invalid_grid_and_coordinates():
    with pytest.raises(ValueError):
        grid_bfs(["..", "."], (0, 0))
    with pytest.raises(IndexError):
        grid_bfs([], (0, 0))
    with pytest.raises(IndexError):
        grid_bfs([".."], [(0, 0), (-1, 1)])
    with pytest.raises(IndexError):
        grid_shortest_path(["."], [(0, 0), (1, 0)], (0, 0))
    with pytest.raises(IndexError):
        grid_shortest_path(["."], (0, 0), (0, -1))
    with pytest.raises(IndexError):
        grid_path([[0]], (0, 1))


def brute_distances(grid, starts, moves):
    cells = {(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x != "#"}
    dist = dict.fromkeys(cells.intersection(starts), 0)
    for step in range(1, len(cells)):
        new = {p for p in cells - dist.keys()
               if any((p[0] - dr, p[1] - dc) in dist for dr, dc in moves)}
        if not new:
            break
        dist.update(dict.fromkeys(new, step))
    return [[dist.get((r, c), -1) for c in range(len(row))] for r, row in enumerate(grid)]


def test_paths_against_reachability_by_step():
    rng = random.Random(122203)
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-2, 1), (0, 0)]
    for case in range(240):
        h, w = rng.randint(1, 5), rng.randint(1, 5)
        grid = ["".join(rng.choices("...#", k=w)) for _ in range(h)]
        starts = [(rng.randrange(h), rng.randrange(w)) for _ in range(rng.randrange(6))]
        moves = DIR4 if case % 3 == 0 else rng.sample(directions, rng.randrange(len(directions) + 1))
        expected = brute_distances(grid, starts, moves)
        distance = grid_bfs(grid, starts, moves)
        assert distance == expected
        for r, row in enumerate(expected):
            for c, d in enumerate(row):
                goal = (r, c)
                assert grid_shortest_path(grid, starts, goal, moves) == d
                cost, path = grid_shortest_path(grid, starts, goal, moves, restore=True)
                assert cost == d
                for route in (path, grid_path(distance, goal, moves)):
                    if d < 0:
                        assert route == []
                        continue
                    assert len(route) == d + 1
                    assert route[0] in starts and route[-1] == goal
                    for i, (x, y) in enumerate(route):
                        assert 0 <= x < h and 0 <= y < w and expected[x][y] == i
                        if i:
                            a, b = route[i - 1]
                            assert (x - a, y - b) in moves
        assert distance == expected
