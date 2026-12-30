from itertools import permutations, product
from random import Random

import pytest

from library_codex.graph_matching.Hungarian import hungarian, hungarian_max


def check(cost, solve, expected):
    original = [row[:] for row in cost]
    value, assignment = solve(cost=cost)
    assert cost == original
    assert isinstance(assignment, list)
    assert len(assignment) == len(set(assignment)) == len(cost)
    assert all(0 <= j < len(row) for row, j in zip(cost, assignment))
    assert value == expected == sum(row[j] for row, j in zip(cost, assignment))


def check_permutations(cost):
    choices = permutations(range(len(cost[0])), len(cost))
    totals = [sum(row[j] for row, j in zip(cost, p)) for p in choices]
    check(cost, hungarian, min(totals))
    check(cost, hungarian_max, max(totals))


def test_empty_and_invalid_shapes():
    for solve in (hungarian, hungarian_max):
        assert solve([]) == (0, [])
        for cost in ([[]], [[1], [2]], [[1, 2], [3]], [[1, 2], [3, 4, 5]]):
            with pytest.raises(ValueError):
                solve(cost)


def test_exhaustive_ties():
    for rows, columns, values in ((2, 3, (-1, 0, 1)), (3, 3, (0, 1))):
        for flat in product(values, repeat=rows * columns):
            check_permutations([list(flat[i:i + columns]) for i in range(0, len(flat), columns)])


def test_hungarian_rectangular_against_permutations():
    rng = Random(10)
    for rows in range(1, 6):
        for columns in range(rows, 7):
            for _ in range(80):
                cost = [[rng.randrange(-20, 21) for _ in range(columns)]
                        for _ in range(rows)]
                check_permutations(cost)


def test_exact_fractions_and_large_integers():
    big = 1 << 120
    for cost in (
        [[-0.25, 1.5, 0.5], [-0.5, 0.25, 1.5]],
        [[1.5, 0.25, -1.75], [1.5, 0.5, -1.75], [-0.25, 2.25, 1.0]],
        [[big, big + 1], [big, big + 2]],
        [[-big, -big, 2], [-big - 1, 3, big], [big + 2, -big, 5]],
    ):
        check_permutations(cost)


def test_permuted_monge_and_reversed_columns():
    rng = Random(4971)
    n = 49
    x = sorted(rng.randrange(-80, 80) for _ in range(n))
    y = sorted(rng.randrange(-80, 80) for _ in range(n))
    low = sum((a - b) ** 2 for a, b in zip(x, y))
    high = sum((a - b) ** 2 for a, b in zip(x, reversed(y)))
    for _ in range(4):
        cost = [[(a - b) ** 2 for b in y] for a in x]
        check(cost, hungarian, low)
        check(cost, hungarian_max, high)
        cost = [row[::-1] for row in cost]
        check(cost, hungarian, low)
        check(cost, hungarian_max, high)
        rng.shuffle(x)
        rng.shuffle(y)


def test_monge_violation_at_last_entry():
    cost = [[(i - j) ** 2 for j in range(64)] for i in range(64)]
    cost[-1][-1] = 100
    check(cost, hungarian, 2)
    check([[-x for x in row] for row in cost], hungarian_max, -2)


def test_large_tied_assignments_with_known_optimum():
    rng = Random(8294)
    for n, m in ((64, 64), (32, 97)):
        target = rng.sample(range(m), n)
        u = [rng.randrange(-100, 100) for _ in range(n)]
        v = [0] * m
        for j in target:
            v[j] = -rng.randrange(100)
        cost = [[a + b + rng.randrange(4) for b in v] for a in u]
        for i, j in enumerate(target):
            cost[i][j] = u[i] + v[j]
        optimum = sum(u) + sum(v)
        check(cost, hungarian, optimum)
        check([[-x for x in row] for row in cost], hungarian_max, -optimum)
