from itertools import accumulate
from math import comb
from random import Random

import pytest

from library_codex.combinatorics.BinomialQueries import (
    BinomialPrefix, comb_prefix_sums, comb_range_sums,
)
from library_codex.combinatorics.Combination import Comb


def test_comb_prefix_sums():
    rng = Random(505)
    queries = []
    for _ in range(5000):
        n = rng.randrange(1000)
        queries.append((n, rng.randrange(n + 1)))
    actual = comb_prefix_sums(queries[:])
    assert len(actual) == len(queries)
    row = sums = [1]
    for (n, m), value in sorted(zip(queries, actual)):
        while len(row) <= n:
            row = [1] + [(x + y) % 998244353 for x, y in zip(row, row[1:])] + [1]
            sums = list(accumulate(row))
        assert value == sums[m] % 998244353


def test_one_row_one_column_and_sparse_queries():
    mod = 998244353
    row = [(63, k) for k in range(63, -1, -1)] * 2
    col = [(n, 1) for n in range(256, 0, -1)] * 2
    assert comb_prefix_sums(row) == [sum(comb(n, i) for i in range(k + 1)) % mod
                                    for n, k in row]
    assert comb_prefix_sums(col) == [n + 1 for n, _ in col]
    n = 50001
    queries = [(n, n - 2), (2, 0), (n, n // 2), (3, 1), (n, 1)]
    assert comb_prefix_sums(queries) == [
        (pow(2, n, mod) - n - 1) % mod, 1, pow(2, n - 1, mod), 4, n + 1,
    ]


def test_binomial_prefix_moves_arbitrarily():
    mod = 998244353
    prefix = BinomialPrefix(Comb(200, mod))
    rng = Random(412)
    for _ in range(2000):
        n = rng.randrange(201)
        m = rng.randrange(n + 1)
        expected = sum(comb(n, k) for k in range(m + 1)) % mod
        assert prefix.move(n, m) == expected
        assert prefix.get() == expected


@pytest.mark.parametrize("mod", [3, 17, 257, 1000000007])
def test_endpoints_centers_and_repeated_moves(mod):
    n = min(256, mod - 1)
    points = [(i, k) for i in (n, 0, n - 1, n, 1)
              for k in (0, i // 2, (i + 1) // 2, i, i)]
    points += points[::-1]
    expected = [sum(comb(i, j) for j in range(k + 1)) % mod for i, k in points]
    assert comb_prefix_sums(queries=points[:], mod=mod) == expected
    prefix = BinomialPrefix(combination=Comb(mod=mod))
    assert prefix.get() == 1
    for (i, k), value in zip(points, expected):
        assert prefix.move(n=i, m=k) == value
        assert (prefix.n, prefix.m, prefix.get()) == (i, k, value)


def test_comb_range_sums():
    queries = [(5, 1, 3), (0, 0, 1), (5, -4, 6), (3, 3, 3), (5, 1, 3),
               (4, -10**12, -1), (4, 5, 10**12), (4, 4, 5)]
    assert comb_range_sums(queries) == [15, 1, 32, 0, 15, 0, 0, 1]
    rng = Random(1041)
    for mod in (7, 97, 998244353):
        queries = []
        for _ in range(800):
            n = rng.randrange(min(mod, 120))
            left, right = sorted((rng.randrange(-5, n + 7), rng.randrange(-5, n + 7)))
            queries.append((n, left, right))
        expected = [sum(comb(n, k) for k in range(n + 1) if left <= k < right) % mod
                    for n, left, right in queries]
        assert comb_range_sums(queries=queries, mod=mod) == expected


def test_empty_and_invalid_queries():
    assert comb_prefix_sums([]) == comb_range_sums([]) == []
    prefix = BinomialPrefix(Comb(mod=7))
    assert prefix.move(4, 1) == 5
    for query in ((-1, 0), (2, -1), (2, 3), (7, 2)):
        with pytest.raises(ValueError):
            comb_prefix_sums([(0, 0), query], mod=7)
        with pytest.raises(ValueError):
            prefix.move(*query)
        assert (prefix.n, prefix.m, prefix.get()) == (4, 1, 5)
    for query in ((-1, 0, 1), (3, 2, 1), (7, 0, 1)):
        with pytest.raises(ValueError):
            comb_range_sums([query], mod=7)
