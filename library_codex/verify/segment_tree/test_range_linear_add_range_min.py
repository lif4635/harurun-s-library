import random
from itertools import product

import pytest

from library_codex.segment_tree.RangeLinearAddRangeMin import RangeLinearAddRangeMin


def check_minimum(tree, values, left, right):
    minimum = min(values[left:right])
    assert tree.query(left, right) == minimum
    assert tree.argmin(left, right) == values.index(minimum, left, right)


def test_range_linear_add_range_min_against_brute_force():
    rng = random.Random(202407)
    for size in range(1, 70):
        values = [rng.randrange(-1000, 1001) for _ in range(size)]
        tree = RangeLinearAddRangeMin(values)
        for _ in range(800):
            left = rng.randrange(size)
            right = rng.randrange(left + 1, size + 1)
            if rng.randrange(3):
                slope = rng.randrange(-100, 101)
                intercept = rng.randrange(-1000, 1001)
                tree.add(left, right, slope, intercept)
                for index in range(left, right):
                    values[index] += slope * index + intercept
            else:
                check_minimum(tree, values, left, right)


def test_argmin_leftmost_after_linear_updates():
    tree = RangeLinearAddRangeMin([3 * i for i in range(9)])
    tree.add(0, 9, -3, 7)
    assert tree.argmin(0, 8) == 0
    assert tree.argmin(0, 7) == 0
    assert tree.argmin(left=2, right=9) == 2
    assert tree.tolist() == [7] * 9
    tree.add(2, 8, -1, 5)
    tree.add(8, 9, 0, -2)
    assert tree.argmin(2, 9) == 7
    assert tree.query(2, 9) == 5
    assert tree.argmin(8, 9) == 8


@pytest.mark.parametrize("n", [29, 32])
def test_boundary_paths_with_nested_lazy_updates(n):
    huge = 10**80
    values = [(i - 5) ** 2 * (i - 23) ** 2 for i in range(n)]
    tree = RangeLinearAddRangeMin(values)
    for left, right, slope, intercept in [
        (0, n, huge, 3 * huge),
        (0, 16, -huge, -huge),
        (16, n, -huge, -huge),
        (4, 24, -huge - 1, 13 * huge),
        (5, 23, 2 * huge + 3, -17 * huge),
        (5, 23, -2 * huge - 3, 17 * huge),
        (4, 24, huge + 1, -13 * huge),
    ]:
        tree.add(left, right, slope, intercept)
        for i in range(left, right):
            values[i] += slope * i + intercept
        pending = tree.lazy_a[:], tree.lazy_b[:]
        for a in range(n):
            for b in range(a + 1, n + 1):
                check_minimum(tree, values, a, b)
        assert (tree.lazy_a, tree.lazy_b) == pending
        assert tree.tolist() == values
    assert tree.argmin(3, 26) == 5


def test_bridges_support_both_halves_after_signed_adds():
    rng = random.Random(7102)
    for size in (15, 32, 65):
        tree = RangeLinearAddRangeMin([0] * size)
        values = [0] * tree.n
        for step in range(90):
            l, r = sorted(rng.sample(range(size + 1), 2))
            a = (-1) ** step * rng.choice((1, 7, 10**30))
            b = rng.randint(-20, 20)
            tree.add(l, r, a, b)
            for i in range(l, r):
                values[i] += a * i + b
            for node in range(1, tree.n):
                width = tree.n >> (node.bit_length() - 1)
                start = node * width - tree.n
                x, y = tree.left_x[node], tree.right_x[node]
                assert start <= x < start + width // 2 <= y < start + width
                p, slope, intercept = node, 0, 0
                while p:
                    slope += tree.lazy_a[p]
                    intercept += tree.lazy_b[p]
                    p >>= 1
                assert tree.left_y[node] + slope * x + intercept == values[x]
                assert tree.right_y[node] + slope * y + intercept == values[y]
                for i in range(start, start + width):
                    assert (values[i] - values[x]) * (y - x) >= (values[y] - values[x]) * (i - x)


def test_all_small_ranges_and_debug():
    for n in range(1, 6):
        for values in product((-2, 0, 3), repeat=n):
            expected = list(values)
            tree = RangeLinearAddRangeMin(iter(values))
            for left in range(n):
                for right in range(left + 1, n + 1):
                    slope, intercept = (left + right) % 5 - 2, 2 - right
                    tree.add(left, right, slope, intercept)
                    for i in range(left, right):
                        expected[i] += slope * i + intercept
                    assert tree.tolist() == expected
                    assert str(tree) == str(expected)
                    assert repr(tree) == "RangeLinearAddRangeMin(%r)" % expected
                    for a in range(n):
                        for b in range(a + 1, n + 1):
                            check_minimum(tree, expected, a, b)


def test_huge_values_empty_and_invalid():
    huge = 10**100
    values = [huge, -huge, huge + 1, 2 * huge, 7]
    tree = RangeLinearAddRangeMin(values)
    tree.add(0, 5, -huge, huge)
    expected = [value + huge * (1 - i) for i, value in enumerate(values)]
    tree.add(3, 3, huge, huge)
    tree.add(0, 5, 0, 0)
    assert tree.tolist() == expected
    for left in range(5):
        for right in range(left + 1, 6):
            check_minimum(tree, expected, left, right)
    empty = RangeLinearAddRangeMin([])
    empty.add(0, 0, 5, 9)
    assert empty.tolist() == []
    with pytest.raises(IndexError):
        empty.query(0, 0)
    with pytest.raises(IndexError):
        empty.argmin(0, 0)
    for left, right in [(-1, 2), (2, 1), (0, 6)]:
        with pytest.raises(IndexError):
            tree.add(left, right, 1, 2)
    for left, right in [(-1, 2), (2, 1), (0, 6), (3, 3)]:
        with pytest.raises(IndexError):
            tree.query(left, right)
        with pytest.raises(IndexError):
            tree.argmin(left, right)
