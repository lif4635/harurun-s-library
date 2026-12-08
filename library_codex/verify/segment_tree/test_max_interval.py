import itertools
from pathlib import Path
import random
import re

from library_codex.segment_tree.MaxInterval import MaxInterval, max_interval_segment_tree, merge_max_interval


def brute_subarray_extrema(values):
    sums = [sum(values[left:right])
            for left in range(len(values))
            for right in range(left + 1, len(values) + 1)]
    return max(sums), min(sums)


def test_max_interval_segment_tree_random_point_updates():
    rng = random.Random(20260803)
    values = [rng.randrange(-30, 31) for _ in range(40)]
    tree = max_interval_segment_tree(values)
    for _ in range(1000):
        aggregate = tree.all_prod()
        expected_maximum, expected_minimum = brute_subarray_extrema(values)
        assert aggregate.sum == sum(values)
        assert aggregate.maximum == expected_maximum
        assert aggregate.minimum == expected_minimum

        index = rng.randrange(len(values))
        values[index] = rng.randrange(-30, 31)
        tree.set(index, type(aggregate).single(values[index]))


def assert_aggregate(actual, values):
    assert actual.length == len(values)
    assert actual.sum == sum(values)
    if not values:
        assert all(getattr(actual, field) == 0 for field in MaxInterval.__slots__)
        return
    maximum, minimum = brute_subarray_extrema(values)
    assert (actual.maximum, actual.minimum) == (maximum, minimum)
    prefixes = [sum(values[:i]) for i in range(1, len(values) + 1)]
    suffixes = [sum(values[i:]) for i in range(len(values))]
    assert (actual.left_maximum, actual.left_minimum) == (max(prefixes), min(prefixes))
    assert (actual.right_maximum, actual.right_minimum) == (max(suffixes), min(suffixes))


def test_all_fields_empty_ranges_and_merge_order():
    for n in range(5):
        for values in itertools.product((-2, 0, 3), repeat=n):
            tree = max_interval_segment_tree(values)
            assert_aggregate(tree.all_prod(), values)
            for l in range(n + 1):
                for r in range(l, n + 1):
                    assert_aggregate(tree.prod(l, r), values[l:r])
            for cut in range(n + 1):
                first, second = tree.prod(0, cut), tree.prod(cut, n)
                snapshot = [tuple(getattr(obj, field) for field in MaxInterval.__slots__) for obj in (first, second)]
                assert_aggregate(merge_max_interval(first, second), values)
                assert snapshot == [tuple(getattr(obj, field) for field in MaxInterval.__slots__) for obj in (first, second)]


def test_repeated_values_and_identity_alias():
    for value in (-5, 0, 7):
        for count in (0, 1, 2, 10):
            assert_aggregate(MaxInterval(value, count), [value] * count)
        assert_aggregate(MaxInterval(value), [])
        state = MaxInterval.single(value)
        assert_aggregate(state, [value])
        assert merge_max_interval(MaxInterval(), state) is state
        assert merge_max_interval(state, MaxInterval()) is state


def test_random_updated_subranges():
    rng = random.Random(91209)
    values = [rng.randrange(-9, 10) for _ in range(16)]
    tree = max_interval_segment_tree(values)
    for _ in range(300):
        i = rng.randrange(len(values))
        delta = rng.randrange(-8, 9)
        tree.set(i, MaxInterval.single(tree.get(i).sum + delta))
        values[i] += delta
        l = rng.randrange(len(values) + 1)
        r = rng.randrange(l, len(values) + 1)
        assert_aggregate(tree.prod(l, r), values[l:r])
        assert_aggregate(tree.all_prod(), values)


def test_article_examples_and_standalone():
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/segment_tree/MaxInterval.md").read_text(encoding="utf-8")
    namespace = {}
    for code in re.findall(r"```python\n(.*?)```", article, re.S):
        exec(code, namespace)
    assert namespace["summary"] == (-1, 6, -5)
    assert namespace["middle_best"] == 6
    assert namespace["after"] == 4
    assert namespace["middle"].left_minimum == 2
    assert namespace["negative_summary"] == (-12, -3, -12)
    assert namespace["combined_best"] == 5
    assert_aggregate(namespace["empty"], [])
    assert_aggregate(namespace["identity"], [])
    source, _ = build_standalone_code(root / "segment_tree/MaxInterval.py", root)
    assert "from library_codex" not in source
    standalone = {}
    exec(source, standalone)
    tree = standalone["max_interval_segment_tree"]([-2, 3, -1, 4, -5])
    assert_aggregate(tree.all_prod(), [-2, 3, -1, 4, -5])
