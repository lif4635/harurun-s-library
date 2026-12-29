from itertools import permutations
from random import Random

from library_codex.combinatorics.PermutationConstruction import (
    inversion_permutation,
    lis_lds_permutation,
)


def statistics(p):
    inc = [1] * len(p)
    dec = [1] * len(p)
    inversions = 0
    for i, x in enumerate(p):
        for j in range(i):
            if p[j] < x:
                inc[i] = max(inc[i], inc[j] + 1)
            else:
                dec[i] = max(dec[i], dec[j] + 1)
                inversions += 1
    return max(inc, default=0), max(dec, default=0), inversions


def test_lexicographic_minima_against_all_permutations():
    for n in range(9):
        lengths = {}
        counts = {}
        for p in permutations(range(n)):
            a, b, k = statistics(p)
            lengths.setdefault((a, b), list(p))
            counts.setdefault(k, list(p))
        for a in range(-1, n + 2):
            for b in range(-1, n + 2):
                assert lis_lds_permutation(n, a, b) == lengths.get((a, b)), (n, a, b)
        for k in range(-1, n * (n - 1) // 2 + 2):
            assert inversion_permutation(n, k) == counts.get(k), (n, k)


def test_random_feasible_and_impossible_inputs():
    rng = Random(91267)
    for _ in range(120):
        n = rng.randrange(9, 101)
        a = rng.randint(1, n)
        lower = (n + a - 1) // a
        upper = n - a + 1
        b = rng.choice([lower, upper, rng.randint(lower, upper)])
        p = lis_lds_permutation(n=n, lis=a, lds=b)
        assert sorted(p) == list(range(n))
        assert statistics(p)[:2] == (a, b)
        assert lis_lds_permutation(n, a, lower - 1) is None
        assert lis_lds_permutation(n, a, upper + 1) is None

        limit = n * (n - 1) // 2
        m = rng.randrange(2, n)
        pivot = m * (m - 1) // 2
        for k in (pivot - 1, pivot, pivot + 1, rng.randint(0, limit)):
            p = inversion_permutation(n=n, k=k)
            assert sorted(p) == list(range(n))
            assert statistics(p)[2] == k
        assert inversion_permutation(n, limit + rng.randint(1, n)) is None


def test_negative_size_and_large_inversion_count():
    assert lis_lds_permutation(-1, 0, 0) is None
    assert inversion_permutation(-1, 0) is None
    n = 100000
    limit = n * (n - 1) // 2
    assert inversion_permutation(n, limit - 1) == [n - 2, n - 1, *range(n - 3, -1, -1)]
    assert inversion_permutation(n, limit + 1) is None
