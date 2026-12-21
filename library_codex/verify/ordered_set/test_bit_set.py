import random

import pytest

from library_codex.ordered_set.BitSet import BitSet


def test_bitset_random_against_integer():
    rng = random.Random(810529)
    size = 500
    solver = BitSet(size)
    value = 0
    mask = (1 << size) - 1
    for _ in range(20000):
        kind = rng.randrange(4)
        index = rng.randrange(size)
        if kind == 0:
            solver.set(index)
            value |= 1 << index
        elif kind == 1:
            solver.reset(index)
            value &= ~(1 << index)
        elif kind == 2:
            solver.flip(index)
            value ^= 1 << index
        else:
            solver.flip()
            value ^= mask
        assert int(solver) == value
        assert solver.count() == value.bit_count()
        query = rng.randrange(-2, size + 2)
        shifted = value >> max(0, query)
        expected_next = (
            max(0, query) + (shifted & -shifted).bit_length() - 1
            if shifted
            else -1
        )
        clipped = min(query, size - 1)
        expected_prev = (
            (value & ((1 << (clipped + 1)) - 1)).bit_length() - 1
            if clipped >= 0
            else -1
        )
        assert solver.find_next(query) == expected_next
        assert solver.find_prev(query) == expected_prev


def test_boundaries_with_and_without_rank():
    for n in (0, 1, 31, 32, 33, 63, 64, 65, 127, 128, 129, 513):
        cuts = [i for i in (0, 1, 31, 32, 33, 63, 64, 65, 127, 128, 512) if i < n] + [n]
        for value in (0, -1, (1 << (n + 2)) // 3):
            bits = BitSet(n, value)
            a = [(value >> i) & 1 for i in range(n)]
            expected = [i for i in range(n) if a[i]]
            for indexed in (False, True):
                if indexed:
                    assert bits.build_rank() is None
                assert len(bits) == n
                assert bits.tolist() == expected
                assert str(bits) == str(expected)
                assert repr(bits) == f"BitSet({expected})"
                assert int(bits) == value & ((1 << n) - 1)
                assert bits.any() == any(a)
                assert bits.all() == all(a)
                assert bits.count() == sum(a)
                for l in cuts:
                    assert bits.count(l) == sum(a[l:])
                    assert bits.count(right=l) == sum(a[:l])
                    for r in cuts:
                        if l <= r:
                            assert bits.count(left=l, right=r) == sum(a[l:r])
                assert bits.set_range(n, n) is None
                assert bits.flip_range(0, 0) is None
                assert bits.tolist() == expected


def test_counts_after_updates():
    rng = random.Random(122103)
    for n in (1, 32, 63, 64, 65, 128, 257, 1025):
        bits = BitSet(n)
        a = [0] * n
        for step in range(160):
            l, r = sorted((rng.randrange(n + 1), rng.randrange(n + 1)))
            i = rng.randrange(n)
            op = rng.randrange(8)
            if step % 3:
                assert bits.build_rank() is None
                assert bits.count(l, r) == sum(a[l:r])
            if op == 0:
                assert bits.set_range(l, r) is None
                a[l:r] = [1] * (r - l)
            elif op == 1:
                assert bits.flip_range(l, r) is None
                a[l:r] = [1 - x for x in a[l:r]]
            elif op == 2:
                assert bits.set_range(l, r, value=False) is None
                a[l:r] = [0] * (r - l)
            elif op == 3:
                assert bits.set(i, value=False) is None
                a[i] = 0
            elif op == 4:
                assert bits.flip(i) is None
                a[i] ^= 1
            elif op == 5:
                assert bits.flip() is None
                a = [1 - x for x in a]
            elif op == 6:
                assert bits.reset(i) is None
                a[i] = 0
            else:
                assert bits.reset() is None
                a = [0] * n
            assert bits.count(l, r) == sum(a[l:r])
            assert bits.count() == sum(a)
            assert bits.count(i, i + 1) == bits.get(i) == bits[i] == a[i]
            assert bits.tolist() == [j for j in range(n) if a[j]]
            assert bits.find_next(i) == next((j for j in range(i, n) if a[j]), -1)
            assert bits.find_prev(i) == next((j for j in range(i, -1, -1) if a[j]), -1)
        bits.set_range(0, n)
        bits.build_rank()
        bits.flip_range(0, n)
        assert bits.count(0, n) == 0
        bits.build_rank()
        assert bits.set(0) is None
        assert bits.count(0, 1) == 1


def test_count_after_replacing_integer():
    s = BitSet(72, 15)
    s.build_rank()
    s.bits = 1 << 68
    assert s.count() == s.count(68) == 1
    assert s.count(0, 4) == 0
    for shift in (72, 10**12):
        assert int(s << shift) == int(s >> shift) == 0


def test_bitwise_operations_keep_lengths_and_inputs():
    a = BitSet(4, 0b1011)
    b = BitSet(7, 0b1100110)
    a.build_rank()
    b.build_rank()
    for result, width, value in (
        (a & b, 7, 0b10),
        (b | a, 7, 0b1101111),
        (a ^ b, 7, 0b1101101),
        (~a, 4, 0b0100),
        (a << 1, 4, 0b0110),
        (a >> 1, 4, 0b0101),
        (b << 7, 7, 0),
        (b >> 8, 7, 0),
    ):
        assert (len(result), int(result)) == (width, value)
        assert result.count() == value.bit_count()
    assert a.tolist() == [0, 1, 3]
    assert b.tolist() == [1, 2, 5, 6]


def test_out_of_bounds_do_not_modify_bits():
    with pytest.raises(ValueError):
        BitSet(-1)
    for n in (0, 65):
        bits = BitSet(n, -1)
        bits.build_rank()
        for method in (bits.set, bits.get, bits.reset, bits.flip, bits.__getitem__):
            for i in (-1, n, n + 1):
                with pytest.raises(IndexError):
                    method(i)
        for method in (bits.count, bits.set_range, bits.flip_range):
            for l, r in ((-1, 0), (0, n + 1), (1, 0), (n + 1, n + 1)):
                with pytest.raises(IndexError):
                    method(l, r)
        assert bits.find_next(-1) == (0 if n else -1)
        assert bits.find_next(n) == -1
        assert bits.find_prev(n) == n - 1
        assert bits.find_prev(-1) == -1
        assert bits.count() == n
        assert int(bits) == (1 << n) - 1
