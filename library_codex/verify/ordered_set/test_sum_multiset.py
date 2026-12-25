from collections import Counter
from fractions import Fraction
from random import Random

import pytest

from library_codex.ordered_set.SumMultiset import SumMultiset


def check_all(tree, values):
    ordered = sorted(values)
    counts = Counter(values)
    assert len(tree) == len(ordered)
    assert tree.items() == sorted(counts.items())
    for value, amount in counts.items():
        assert tree.count(value) == amount
    for index in (-1, len(ordered)):
        with pytest.raises(IndexError):
            tree.kth(index)
    assert tree.sum_k_smallest(0) == tree.sum_k_largest(0) == 0
    small = large = 0
    for i, value in enumerate(ordered):
        assert tree.kth(i) == value
        small += value
        large += ordered[-i - 1]
        assert tree.sum_k_smallest(i + 1) == small
        assert tree.sum_k_largest(i + 1) == large
    assert tree.sum_k_smallest(10**18) == tree.sum_k_largest(10**18) == sum(ordered)


def test_empty_and_invalid_queries():
    tree = SumMultiset()
    check_all(tree, [])
    assert tree.discard(9) == tree.count(9) == 0
    assert tree.range_freq(-1, 1) == tree.range_sum(-1, 1) == 0
    tree.add(value=4, amount=0)
    check_all(tree, [])
    assert tree.add(4) is None
    assert tree.discard(value=4, amount=0) == 0
    for op in (tree.add, tree.discard):
        with pytest.raises(ValueError):
            op(4, -1)
    for op in (tree.sum_k_smallest, tree.sum_k_largest):
        with pytest.raises(ValueError):
            op(-1)
    check_all(tree, [4])
    assert tree.discard(4, 8) == 1
    check_all(tree, [])


def test_ties_and_half_open_ranges():
    values = [-9, -9, -2, 0, 3, 3, 3, 9]
    tree = SumMultiset(values=reversed(values))
    assert tree.sum_k_largest(k=3) == 15
    assert tree.sum_k_smallest(k=1) == -9
    assert tree.kth(index=6) == 3
    for lower in range(-10, 11):
        for upper in range(-10, 11):
            inside = [v for v in values if lower <= v < upper]
            assert tree.range_freq(lower=lower, upper=upper) == len(inside)
            assert tree.range_sum(lower=lower, upper=upper) == sum(inside)
    snapshot = tree.items()
    assert str(tree) == str(snapshot)
    assert repr(tree) == f"SumMultiset({snapshot})"
    snapshot.clear()
    check_all(tree, values)
    assert tree.discard(3, 2) == 2
    check_all(tree, [-9, -9, -2, 0, 3, 9])


def test_large_multiplicity_without_expansion():
    tree = SumMultiset([-5, 8])
    n = 10**12
    tree.add(3, n)
    assert len(tree) == n + 2
    assert tree.items() == [(-5, 1), (3, n), (8, 1)]
    assert tree.kth(n) == 3 and tree.kth(n + 1) == 8
    assert tree.sum_k_largest(n) == 8 + 3 * (n - 1)
    assert tree.sum_k_smallest(n) == -5 + 3 * (n - 1)
    assert tree.range_sum(3, 8) == 3 * n
    assert tree.range_freq(3, 8) == n
    assert tree.discard(3, n + 1) == n
    check_all(tree, [-5, 8])


def test_exact_values_and_cancellation():
    big = 1 << 200
    x = Fraction(2, 7)
    values = [big, -big, x, x, -x, 0, big + 1]
    tree = SumMultiset(values)
    check_all(tree, values)
    assert tree.range_sum(-big, big + 1) == x
    tree.add(-x, 3)
    assert tree.discard(big) == 1
    check_all(tree, values[1:] + [-x] * 3)


@pytest.mark.parametrize("reverse", [False, True])
def test_ordered_insertions_and_repeated_deletions(reverse):
    tree = SumMultiset()
    keys = sorted(range(255), reverse=reverse)
    for _ in range(2):
        values = []
        for x in keys:
            amount = x % 3 + 1
            tree.add(x, amount)
            values.extend([x] * amount)
        check_all(tree, values)
        for i, x in enumerate(keys[::2] + keys[1::2]):
            assert tree.discard(x, 4) == x % 3 + 1
            values = [v for v in values if v != x]
            if i % 31 == 0:
                check_all(tree, values)
        check_all(tree, [])


def test_excluded_float_does_not_round_an_integer_sum():
    large = (1 << 60) + 1
    assert SumMultiset([1.5, -large]).sum_k_smallest(1) == -large
    assert SumMultiset([1.5, large]).sum_k_largest(1) == large


def test_random_updates_and_varying_k():
    rng = Random(122603)
    tree = SumMultiset()
    values = []
    for step in range(4000):
        x = rng.randrange(-35, 36)
        amount = rng.randrange(6)
        if len(values) < 150 and rng.randrange(2):
            assert tree.add(x, amount) is None
            values.extend([x] * amount)
        else:
            if values and rng.randrange(2):
                x = rng.choice(values)
            removed = min(amount, values.count(x))
            assert tree.discard(x, amount) == removed
            for _ in range(removed):
                values.remove(x)
        values.sort()
        assert len(tree) == len(values)
        assert tree.count(x) == values.count(x)
        if values:
            i = rng.randrange(len(values))
            assert tree.kth(i) == values[i]
        k = rng.randrange(len(values) + 3)
        assert tree.sum_k_smallest(k) == sum(values[:k])
        assert tree.sum_k_largest(k) == sum(values[::-1][:k])
        lower, upper = rng.randrange(-37, 38), rng.randrange(-37, 38)
        inside = [v for v in values if lower <= v < upper]
        assert tree.range_freq(lower, upper) == len(inside)
        assert tree.range_sum(lower, upper) == sum(inside)
        if step % 100 == 0:
            check_all(tree, values)


def test_avl_balance_totals_and_slot_reuse():
    rng = Random(1226)
    tree = SumMultiset()

    def check():
        stack = [tree._root]
        seen = set()
        while stack:
            v = stack.pop()
            if not v:
                continue
            assert v not in seen
            seen.add(v)
            a, b = tree._left[v], tree._right[v]
            assert abs(tree._height[a] - tree._height[b]) <= 1
            assert tree._height[v] == max(tree._height[a], tree._height[b]) + 1
            assert tree._size[v] == tree._size[a] + tree._size[b] + tree._count[v]
            assert tree._total[v] == tree._total[a] + tree._total[b] + tree._key[v] * tree._count[v]
            stack.extend((a, b))
        assert len(tree._free) == len(set(tree._free))
        assert seen.isdisjoint(tree._free)
        assert len(seen) + len(tree._free) == len(tree._key) - 1

    order = list(range(512))
    for _ in range(4):
        for x in order:
            tree.add(x, x + 1)
        check()
        assert len(tree._key) == 513
        rng.shuffle(order)
        for i, x in enumerate(order):
            assert tree.discard(x, 1000) == x + 1
            if not i % 13:
                check()
        check()
        assert tree.items() == []


def test_non_integer_arguments():
    tree = SumMultiset([1, 2])
    for method in (tree.sum_k_largest, tree.sum_k_smallest, tree.kth):
        with pytest.raises(TypeError):
            method(1.5)
    for method in (tree.add, tree.discard):
        with pytest.raises(TypeError):
            method(1, 0.5)
    assert tree.items() == [(1, 1), (2, 1)]


def test_article_and_standalone(tmp_path):
    import json
    from pathlib import Path
    import re
    import subprocess
    import sys

    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    entry = next(m for m in data["modules"] if m["modulePath"] == SumMultiset.__module__)
    cls = entry["classes"][0]
    methods = {m["name"]: m for m in cls["methods"]}
    assert "半開区間" in methods["range_sum"]["description"]
    assert "IndexError" in methods["kth"]["returnDescription"]
    assert all(m["complexity"] for m in methods.values())
    example = "\n".join(re.findall(r"```python\n(.*?)```", entry["article"]["markdown"], re.S))
    assert "sum_k_largest" in example
    exec(example, {})
    source = entry["standaloneCode"]
    assert "from library_codex" not in source
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + re.sub(r"(?m)^from library_codex.*$", "", example), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
