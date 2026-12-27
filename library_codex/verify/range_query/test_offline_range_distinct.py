import random

import pytest

from library_codex.range_query.OfflineRangeDistinct import range_distinct
from library_codex.range_query.StaticRangeDistinct import StaticRangeDistinct


def check(values, queries):
    expected = [len(set(values[l:r])) for l, r in queries]
    assert range_distinct(values, queries) == expected


def test_boundaries_and_invalid_intervals():
    assert range_distinct([1], []) == []
    assert range_distinct([], [(0, 0)] * 3) == [0, 0, 0]
    assert range_distinct([1], [(1, 1), (0, 1), (0, 0)]) == [0, 1, 0]
    for invalid in ((-1, 2), (1, 0), (0, 4), (4, 4), (), (0,), (0, 1, 2)):
        with pytest.raises(ValueError):
            range_distinct([1, 1, 2], [(0, 3), invalid])


def test_hashable_values_and_one_shot_iterators():
    def intervals():
        pair = [0, 0]
        for right in (6, 0, 3, 6):
            pair[1] = right
            yield pair
        yield iter((1, 4))

    values = [None, "a", (1, 2), "a", None, -(1 << 96)]
    assert range_distinct(iter(values), intervals()) == [4, 0, 3, 4, 2]


def test_short_disjoint_ranges_and_input_preservation():
    values = [1, 2] * 50000
    values[37:41] = [-2, -2, 7, -2]
    queries = [[99999, 100000], [37, 39], [38, 41], [11, 11], [37, 39], [0, 2]]
    original = values[:], [pair[:] for pair in queries]
    assert range_distinct(values=values, queries=queries) == [1, 1, 2, 0, 1, 2]
    assert (values, queries) == original


def test_shared_endpoints_and_repeats():
    n = 4097
    queries = [(37, r) for r in range(n, 36, -79)]
    values = [i % 521 for i in range(n)]
    check(values, queries)
    queries += [(l, n) for l in range(0, n, 31)]
    queries += [(l, l + 1) for l in range(0, n, 29)]
    for a in (values, [5] * n, [i & 1 for i in range(n)], list(range(n))):
        check(a, queries)


def test_random_against_set_and_online_counts():
    rng = random.Random(70306)
    for n in (0, 1, 7, 31, 32, 63, 64, 65, 127, 256, 513):
        for kinds in (3, 40, 10000):
            values = [rng.randrange(-kinds, kinds) for _ in range(n)]
            queries = [sorted((rng.randrange(n + 1), rng.randrange(n + 1))) for _ in range(200)]
            table = StaticRangeDistinct(values)
            expected = [len(set(values[l:r])) for l, r in queries]
            assert [table.count(l, r) for l, r in queries] == expected
            assert range_distinct(values, queries) == expected
