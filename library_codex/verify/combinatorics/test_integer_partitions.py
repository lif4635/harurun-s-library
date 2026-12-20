from itertools import islice
import random

import pytest

from library_codex.combinatorics.IntegerPartitions import (
    integer_partitions,
    integer_partitions_up_to,
    iter_partitions,
)


def partitions_by_largest_part(limit):
    table = [[()]] + [[] for _ in range(limit)]
    for part in range(1, limit + 1):
        for total in range(part, limit + 1):
            table[total].extend((part,) + row for row in table[total - part])
    return [sorted(rows, reverse=True) for rows in table]


def test_integer_partitions():
    known = [1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56]
    for number, count in enumerate(known):
        partitions = integer_partitions(number)
        assert len(partitions) == count
        assert len(partitions) == len(set(partitions))
        assert all(sum(partition) == number and all(
            partition[i] >= partition[i + 1] for i in range(len(partition) - 1)
        ) for partition in partitions)


def test_all_small_sizes_and_part_counts():
    table = partitions_by_largest_part(16)
    assert integer_partitions_up_to(limit=16) == table
    for n, rows in enumerate(table):
        assert integer_partitions(number=n) == rows
        assert list(iter_partitions(n)) == rows
        for k in range(-1, n + 2):
            expected = [row for row in rows if len(row) == k]
            assert integer_partitions(n, k) == expected
            assert list(iter_partitions(number=n, parts=k)) == expected


def test_random_part_counts():
    rng = random.Random(312671)
    table = partitions_by_largest_part(28)
    for _ in range(100):
        n = rng.randrange(17, 29)
        k = rng.randrange(1, n + 1)
        expected = [row for row in table[n] if len(row) == k]
        assert integer_partitions(number=n, parts=k) == expected
        assert list(iter_partitions(n, k)) == expected


def test_empty_and_negative():
    assert integer_partitions_up_to(0) == [[()]]
    assert integer_partitions(0, parts=None) == [()]
    assert list(iter_partitions(0, 0)) == [()]
    with pytest.raises(ValueError):
        integer_partitions(-1)
    with pytest.raises(ValueError):
        integer_partitions_up_to(-1)
    stream = iter_partitions(-1, 0)
    with pytest.raises(ValueError):
        next(stream)


def test_pause_and_resume():
    stream = iter_partitions(40)
    assert iter(stream) is stream
    assert list(islice(stream, 3)) == [(40,), (39, 1), (38, 2)]
    fixed = iter_partitions(40, parts=3)
    assert next(fixed) == (38, 1, 1)
    assert next(stream) == (38, 1, 1)
    assert next(fixed) == (37, 2, 1)
    assert next(stream) == (37, 3)


def test_many_parts_with_only_two_answers():
    k = 4096
    stream = iter_partitions(k + 2, k)
    assert next(stream) == (3,) + (1,) * (k - 1)
    assert next(stream) == (2, 2) + (1,) * (k - 2)
    assert next(stream, None) is None
