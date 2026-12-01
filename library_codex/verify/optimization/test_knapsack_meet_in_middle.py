import random

import pytest

from library_codex.algorithm.DynamicProgramming import knapsack_01_max
from library_codex.optimization.KnapsackMeetInMiddle import _frontier, knapsack_mitm


def test_random_against_exhaustive():
    rng = random.Random(9062)
    for _ in range(300):
        n = rng.randrange(13)
        w = [rng.randrange(20) for _ in range(n)]
        v = [rng.randrange(-30, 40) for _ in range(n)]
        capacity = rng.randrange(70)
        expected = 0
        for mask in range(1 << n):
            if sum(w[i] for i in range(n) if mask >> i & 1) <= capacity:
                expected = max(expected, sum(v[i] for i in range(n) if mask >> i & 1))
        before = w[:], v[:]
        assert knapsack_mitm(w, v, capacity) == expected
        assert (w, v) == before


def test_medium_against_dp():
    rng = random.Random(9063)
    for _ in range(50):
        w = [rng.randrange(30) for _ in range(40)]
        v = [rng.randrange(-50, 100) for _ in w]
        assert knapsack_mitm(w, v, 200) == knapsack_01_max(w, v, 200)


def test_exponential_frontier_and_large_integers():
    w = [1 << i for i in range(14)]
    states = _frontier(list(zip(w, w)), sum(w))
    assert states == [(i, i) for i in range(1 << 14)]
    assert knapsack_mitm([10**50, 10**50 + 1, 0], [4, 7, 3], 10**50 + 1) == 10
    assert knapsack_mitm([], [], 0) == 0
    assert knapsack_mitm([0, 0], [-3, 7], 0) == 7


@pytest.mark.parametrize("args", [([], [], -1), ([1], [], 0), ([-1], [1], 0)])
def test_invalid(args):
    with pytest.raises(ValueError):
        knapsack_mitm(*args)
