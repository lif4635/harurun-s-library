from itertools import combinations_with_replacement, islice, permutations
import random

import pytest

from library_codex.combinatorics.Permutations import (
    distinct_permutations,
    next_permutation,
    prev_permutation,
)


def test_neighbors_and_wraparound():
    for n in range(7):
        for values in combinations_with_replacement(range(3), n):
            rows = sorted(set(permutations(values)))
            for i, row in enumerate(rows):
                a = list(row)
                assert next_permutation(a) is (i + 1 < len(rows))
                assert tuple(a) == rows[(i + 1) % len(rows)]
                a = list(row)
                assert prev_permutation(a) is (i > 0)
                assert tuple(a) == rows[i - 1]


def test_all_lengths_and_duplicates():
    for n in range(7):
        for values in combinations_with_replacement(range(3), n):
            a = list(reversed(values))
            for r in range(n + 2):
                expected = sorted(set(permutations(values, r)))
                assert list(distinct_permutations(a, r)) == expected
                if r == n:
                    assert list(distinct_permutations(a)) == expected
                assert a == list(reversed(values))


def test_random_one_pass_inputs():
    rng = random.Random(130741)
    for _ in range(100):
        values = [rng.randrange(-3, 4) for _ in range(rng.randrange(8))]
        r = rng.randrange(len(values) + 1)
        expected = sorted(set(permutations(values, r)))
        assert list(distinct_permutations((x for x in values), r=r)) == expected


def test_strings_and_invalid_length():
    assert list(distinct_permutations("baa", 2)) == [("a", "a"), ("a", "b"), ("b", "a")]
    assert list(distinct_permutations("", 0)) == [()]
    assert list(distinct_permutations("x", 2)) == []
    with pytest.raises(ValueError):
        list(distinct_permutations("abc", -1))
    with pytest.raises(TypeError):
        list(distinct_permutations("aab", 2.0))
    assert list(distinct_permutations([None, 1], 0)) == [()]


def test_less_than_only():
    class Key:
        __hash__ = None

        def __init__(self, value):
            self.value = value

        def __lt__(self, other):
            return self.value < other.value

    a = [Key(1), Key(2), Key(1)]
    assert next_permutation(a) is True
    assert [x.value for x in a] == [2, 1, 1]
    assert prev_permutation(a) is True
    assert [x.value for x in a] == [1, 2, 1]
    for r in (2, 3):
        rows = [tuple(x.value for x in row) for row in distinct_permutations(a, r)]
        assert rows == sorted(set(permutations([1, 2, 1], r)))


def test_long_duplicate_prefix():
    values = [1] * 2048 + [0]
    stream = distinct_permutations(values)
    assert iter(stream) is stream
    for i, row in enumerate(islice(stream, 3)):
        assert row == (1,) * i + (0,) + (1,) * (2048 - i)
    assert next(stream) == (1, 1, 1, 0) + (1,) * 2045
    assert list(distinct_permutations(values, 2)) == [(0, 1), (1, 0), (1, 1)]
