import random
import re
import subprocess
import sys
from bisect import bisect_left
from itertools import product
from pathlib import Path

import pytest

from library_codex.linear_algebra.XorBasis import XorBasis
from library_codex.tools.build_library_catalog import build_standalone_code


def span(values):
    result = {0}
    for value in values:
        result |= {previous ^ value for previous in tuple(result)}
    return result


def test_intersection_all_small_values_and_nonmutation():
    rng = random.Random(618742)
    for width in range(9):
        for _ in range(200):
            first = [rng.getrandbits(width) for _ in range(rng.randrange(12))]
            second = [rng.getrandbits(width) for _ in range(rng.randrange(12))]
            a = XorBasis(first)
            b = XorBasis(second)
            before_a, before_b = a.basis[:], b.basis[:]
            common = a.intersection(b)
            expected = span(first) & span(second)
            assert span(common.basis) == expected
            assert len(expected) == 1 << len(common)
            assert common.basis == b.intersection(a).basis
            assert common.intersection(common).basis == common.basis
            assert a.basis == before_a and b.basis == before_b
    a = XorBasis([1 << 10000, 3 << 5000, 7])
    b = XorBasis([(1 << 10000) ^ 7, 3 << 5000])
    assert a.intersection(b).basis == b.basis
    assert XorBasis().intersection(a).basis == []
    assert a.intersection(XorBasis()).basis == []
    basis = XorBasis([3, 1, 3])
    assert basis.tolist() == [1, 2]
    assert str(basis) == "[1, 2]"
    assert repr(basis) == "XorBasis([1, 2])"
    values = basis.tolist()
    values.clear()
    assert basis.contains(3)


def test_xor_basis_all_generated_values():
    rng = random.Random(121)
    for n in range(13):
        for _ in range(500):
            values = [rng.randrange(1 << 14) for _ in range(n)]
            basis = XorBasis(values)
            generated = {0}
            for value in values:
                generated |= {x ^ value for x in tuple(generated)}
            ordered = sorted(generated)
            assert len(ordered) == 1 << len(basis)
            assert [basis.kth_smallest(i) for i in range(len(ordered))] == ordered
            for i, value in enumerate(ordered):
                assert basis.contains(value)
                assert basis.rank(value) == i
            for xor in (0, rng.randrange(1 << 14), rng.randrange(1 << 14)):
                transformed = sorted(value ^ xor for value in ordered)
                assert basis.minimum(xor) == transformed[0]
                assert basis.maximum(xor) == transformed[-1]
                assert [basis.xor_kth(xor, i) for i in range(len(ordered))] == transformed


def test_bulk_constructor_matches_incremental():
    rng = random.Random(812373)
    for width in (0, 1, 30, 63, 129, 1024):
        for count in (0, 1, 8, 31, 60, 130):
            values = [rng.getrandbits(width) for _ in range(count)]
            incremental = XorBasis()
            for value in values:
                incremental.insert(value)
            bulk = XorBasis(iter(values))
            assert bulk.basis == incremental.basis
            assert bulk.intersection(bulk).basis == bulk.basis
            duplicate = bulk.intersection(bulk)
            duplicate.basis.clear()
            assert bulk.basis == incremental.basis


def check_bounds(basis, values, xor, boundaries):
    ordered = sorted(xor ^ x for x in span(values))
    for value in boundaries:
        i = bisect_left(ordered, value)
        assert basis.count_less(value, xor) == i
        assert basis.predecessor(value, xor) == (ordered[i - 1] if i else -1)
        assert basis.lower_bound(value, xor) == (ordered[i] if i < len(ordered) else -1)


def test_bounds_exhaustive():
    for size in range(4):
        for values in product(range(8), repeat=size):
            basis = XorBasis(values)
            before = basis.tolist()
            assert [basis.kth_smallest(i) for i in range(1 << len(basis))] == sorted(span(values))
            for xor in range(8):
                check_bounds(basis, values, xor, range(-1, 10))
            assert basis.tolist() == before


def test_bounds_after_insert_and_intersection():
    rng = random.Random(401613)
    for _ in range(240):
        width = rng.choice([0, 6, 30, 63, 128, 157])
        values = []
        basis = XorBasis()
        for _ in range(7):
            x = rng.getrandbits(width)
            values.append(x)
            basis.insert(x)
            xor = rng.getrandbits(width + 1)
            boundary = xor ^ x
            check_bounds(basis, values, xor, [boundary - 1, boundary, boundary + 1, rng.getrandbits(width + 1)])
        subset = values[::2]
        common = basis.intersection(XorBasis(subset))
        check_bounds(common, subset, xor, [xor ^ x for x in values])


def test_bounds_large_rank_sparse_bits_and_negative_inputs():
    basis = XorBasis(1 << i for i in range(160))
    offset = 1 << 10000
    maximum = offset + (1 << 160) - 1
    assert basis.count_less(maximum + 1, offset) == 1 << 160
    assert basis.lower_bound(maximum + 1, offset) == -1
    assert basis.lower_bound(maximum, offset) == maximum
    assert basis.predecessor(maximum, offset) == maximum - 1
    assert basis.lower_bound(-1) == 0
    assert basis.predecessor(-1) == -1
    assert basis.count_less(-1) == 0
    values = [1, offset | 5, (1 << 6789) | 6, 100]
    check_bounds(XorBasis(values), values, offset, [offset + i for i in range(-10, 115)])
    for method in (basis.count_less, basis.lower_bound, basis.predecessor):
        with pytest.raises(ValueError):
            method(1, xor=-1)


def test_article_and_standalone(tmp_path):
    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/linear_algebra/XorBasis.md").read_text(encoding="utf-8")
    examples = re.findall(r"```python\n(.*?)```", article, re.S)
    assert examples
    example = "\n".join(examples)
    exec(example, {})
    source, dependencies = build_standalone_code(root / "linear_algebra/XorBasis.py", root)
    assert dependencies == []
    script = tmp_path / "main.py"
    example = example.replace("from library_codex.linear_algebra.XorBasis import XorBasis", "")
    script.write_text(source + "\n" + example, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
