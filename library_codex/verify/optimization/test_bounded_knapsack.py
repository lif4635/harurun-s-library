import random

import pytest

from library_codex.optimization.BoundedKnapsack import knapsack_bounded


def brute(weights, values, counts, capacity):
    dp = [None] * (capacity + 1)
    dp[0] = 0
    for w, v, c in zip(weights, values, counts):
        result = dp.copy()
        for s, value in enumerate(dp):
            if value is not None:
                for k in range(1, c + 1):
                    t = s + k * w
                    if t > capacity:
                        break
                    candidate = value + k * v
                    if result[t] is None or candidate > result[t]:
                        result[t] = candidate
        dp = result
    return dp


def test_random_exact_weights():
    rng = random.Random(9061)
    for _ in range(1200):
        n = rng.randrange(12)
        w = [rng.randrange(12) for _ in range(n)]
        v = [rng.randrange(-20, 31) for _ in range(n)]
        c = [rng.randrange(8) for _ in range(n)]
        capacity = rng.randrange(45)
        before = w[:], v[:], c[:]
        assert knapsack_bounded(w, v, c, capacity) == brute(w, v, c, capacity)
        assert (w, v, c) == before


def test_boundaries():
    assert knapsack_bounded([], [], [], 3) == [0, None, None, None]
    assert knapsack_bounded([0, 0, 2], [3, -5, -7], [10**20, 9, 10**20], 4) == [3 * 10**20, None, 3 * 10**20 - 7, None, 3 * 10**20 - 14]
    assert knapsack_bounded([3], [-10**50], [2], 8) == [0, None, None, -10**50, None, None, -2 * 10**50, None, None]


@pytest.mark.parametrize("args", [([], [], [], -1), ([1], [], [1], 3), ([1], [1], [], 3), ([-1], [1], [0], 0), ([0], [1], [-1], 0)])
def test_invalid(args):
    with pytest.raises(ValueError):
        knapsack_bounded(*args)
