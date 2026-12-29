import itertools
import random
from collections import Counter

import pytest

from library_codex.range_query.StaticRangeMode import StaticRangeMode


def check_queries(values, width, queries):
    table = StaticRangeMode(values, width)
    assert table.tolist() == values
    assert str(table) == str(values)
    assert repr(table) == "StaticRangeMode(%r)" % values
    copy = table.tolist()
    copy.append("extra")
    assert table.tolist() == values
    for left, right in queries:
        counts = Counter(values[left:right])
        best = max(counts.values(), default=0)
        index = next((i for i in range(left, right) if counts[values[i]] == best), None)
        value = values[index] if index is not None else None
        assert table.mode_index(left, right) == (index, best)
        assert table.mode(left, right) == (value, best)
        assert table.count(value, left, right) == best


def test_exhaustive_ties_and_boundaries():
    for n in range(7):
        for values in itertools.product(range(3), repeat=n):
            values = list(values)
            queries = [(left, right) for left in range(n + 1) for right in range(left, n + 1)]
            for width in (1, 2, 3, n + 1):
                check_queries(values, width, queries)


def test_random_ranges_and_generic_values():
    rng = random.Random(871246)
    for n in (1, 2, 5, 20, 100, 313):
        for distinct in (1, 2, 8, n + 1):
            values = [rng.randrange(distinct) for _ in range(n)]
            queries = []
            for _ in range(400):
                left = rng.randrange(n + 1)
                right = rng.randrange(left, n + 1)
                queries.append((left, right))
            for width in (None, 1, 7, n + 1):
                check_queries(values, width, queries)
    check_queries(["b", None, ("a",), None, "b"], 2, [(0, 5), (1, 4), (2, 5)])


def test_first_position_across_blocks():
    table = StaticRangeMode([5, 8, 5, 3, 3, 5, 8, 8, 3], 3)
    assert table.mode_index(left=1, right=7) == (1, 2)
    assert table.mode_index(2, 7) == (2, 2)
    assert table.mode_index(3, 8) == (3, 2)
    assert table.mode_index(3, 9) == (3, 3)
    assert table.mode_index(4, 8) == (6, 2)


def test_sparse_and_binary_inputs():
    rng = random.Random(414)
    n = 4096
    queries = [(0, n), (1, n - 1), (n, n), (n - 1, n)]
    queries.extend(sorted(rng.sample(range(n + 1), 2)) for _ in range(128))
    values = rng.sample(range(-n, n), n)
    check_queries(values, None, queries)
    values[-1] = values[1]
    check_queries(values, None, queries)
    check_queries([None] * n, None, queries)
    check_queries([None] * (n // 2) + ["a"] * (n // 2), None, queries)
    check_queries([rng.choice([None, "a"]) for _ in range(n)], None, queries)


@pytest.mark.parametrize("values", [
    [], [None] * 5, [9, 4, 9, 4, 4], [1, 2, 3, 4, 5], [2, 1, 1, 3, 2, 2, 1],
])
def test_block_mode_table(values):
    table = StaticRangeMode(values, 2)
    assert table.query(0, len(values)) == table.mode(0, len(values))
    assert table._modes is None
    size = (len(values) + 1) // 2
    rows = table.modes
    assert rows is table.modes
    assert len(rows) == size
    for i in range(size):
        assert rows[i][:i] == [None] * i
        assert len(rows[i]) == size
        for j in range(i, size):
            counts = Counter(values[2 * i:2 * (j + 1)])
            assert rows[i][j] == counts.most_common(1)[0][0]


def test_invalid_ranges_and_block_size():
    for width in (0, -1):
        with pytest.raises(ValueError):
            StaticRangeMode([], width)
    table = StaticRangeMode([1, 2])
    for left, right in ((-1, 1), (1, 0), (0, 3)):
        with pytest.raises(IndexError):
            table.mode(left, right)
        with pytest.raises(IndexError):
            table.mode_index(left, right)
