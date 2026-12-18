import bisect
import json
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.ordered_set.FastSet import FastSet


def test_inclusive_search_and_missing_values():
    for size in (0, 1, 64, 65, 4097):
        free = FastSet(size)
        assert free.next(-1) == free.prev(size) == -1
        with pytest.raises(ValueError):
            free.min()
        with pytest.raises(ValueError):
            free.max()
        for outside in (-1, size):
            assert outside not in free and not free.discard(outside)
            with pytest.raises(IndexError):
                free.add(outside)
        if size:
            last = size - 1
            assert free.add(last) and not free.add(last)
            assert free.next(last) == free.prev(last) == last
            assert free.next(size) == free.prev(last - 1) == -1
            assert free.discard(last) and not free.discard(last)


def test_constructor_duplicates_and_single_pass():
    values = [64, 0, 64, 63, 0, 4096, 64] * 10
    for source in (values, tuple(values), (v for v in values)):
        free = FastSet(size=4097, values=source)
        assert free.tolist() == [0, 63, 64, 4096]
        assert len(free) == 4
        assert free.min() == 0 and free.max() == 4096
        assert not free.add(value=64) and free.discard(value=64)
        assert free.next(value=64) == 4096 and free.prev(value=64) == 63
    assert FastSet(50, b"01").tolist() == [48, 49]
    with pytest.raises(ValueError):
        FastSet(-1)
    for outside in (-1, 65):
        for values in ([0, 64, outside], (outside, 64, 0)):
            with pytest.raises(IndexError):
                FastSet(65, values)
        stream = (v for v in [0, outside, 1])
        with pytest.raises(IndexError):
            FastSet(65, stream)
        assert next(stream) == 1
    for invalid in (range(-1, 64), range(1, 66), range(65, -1, -1), range(64, -2, -1)):
        with pytest.raises(IndexError):
            FastSet(65, invalid)


def test_partial_and_reversed_ranges():
    for values in (range(4096, -1, -1), range(3, 4095), range(63, 66), range(64, 128),
                   range(4096, 62, -1), range(8, 4000, 13), range(4000, 1, -64),
                   range(-1, -8), range(5000, 5000, -1)):
        free = FastSet(4097, values)
        assert len(free) == len(values)
        assert free.tolist() == sorted(values)
        assert free.next(-1) == min(values, default=-1)
        assert free.prev(4097) == max(values, default=-1)


def test_full_range_and_uniform_bits():
    for size in (0, 1, 63, 64, 65, 4095, 4096, 4097):
        for free in (FastSet(size, range(size)), FastSet.from_bits("1" * size)):
            assert len(free) == size and free.tolist() == list(range(size))
            assert free.next(size) == free.prev(-1) == -1
            for value in reversed(range(size)):
                assert free.max() == value
                assert free.discard(value)
            assert len(free) == 0 and free.next(0) == free.prev(size) == -1
        empty = FastSet.from_bits(b"0" * size)
        assert len(empty) == 0 and empty.tolist() == []
        with pytest.raises(IndexError):
            empty.add(size)
        if size:
            assert empty.add(size - 1) and empty.min() == size - 1


def test_sparse_word_boundaries():
    for size in (63, 64, 65, 4095, 4096, 4097, 262143, 262144, 262145):
        values = [0, size - 1]
        bits = "1" + "0" * (size - 2) + "1"
        for free in (FastSet(size, values), FastSet.from_bits(bits), FastSet.from_bits(bits.encode())):
            assert free.tolist() == values and len(free) == 2
            assert free.next(1) == size - 1 and free.prev(size - 2) == 0
            assert free.discard(0) and free.prev(size - 2) == -1
            assert free.discard(size - 1) and free.next(0) == -1
            assert free.add(size - 1) and free.next(-1) == size - 1


def test_invalid_bits():
    for bits in ("2", "+1", "1_0", " 1", "01\n", "０１", "1" * 64 + "x", b"2", b"10\xff", b"0" * 63 + b"\x00"):
        with pytest.raises(ValueError):
            FastSet.from_bits(bits)
    for value in (None, 1, [0, 1], bytearray(b"01")):
        with pytest.raises(TypeError):
            FastSet.from_bits(value)


def test_debug_output_and_updates():
    for free in (FastSet(6, [4, 0, 4, 1]), FastSet.from_bits(bits="110010")):
        free.tolist().clear()
        assert str(free) == "[0, 1, 4]"
        assert repr(free) == "FastSet([0, 1, 4])"
        assert free.erase(1) and not free.erase(1)
        assert free.insert(5) and not free.insert(5)
        assert free.ge(1) == 4 and free.le(1) == 0
        assert free.tolist() == [0, 4, 5] and len(free) == 3


def test_fast_set_random_next_prev():
    rng = random.Random(624913)
    for size in [1, 2, 63, 64, 65, 100, 1000, 10000]:
        solver = FastSet(size)
        values = []
        present = set()
        for _ in range(10000):
            value = rng.randrange(size)
            if rng.randrange(2):
                expected = value not in present
                assert solver.add(value) == expected
                if expected:
                    present.add(value)
                    bisect.insort(values, value)
            else:
                expected = value in present
                assert solver.discard(value) == expected
                if expected:
                    present.remove(value)
                    values.remove(value)
            query = rng.randrange(-2, size + 2)
            index = bisect.bisect_left(values, query)
            expected_next = values[index] if index < len(values) else -1
            index = bisect.bisect_right(values, query) - 1
            expected_prev = values[index] if index >= 0 else -1
            assert solver.next(query) == expected_next
            assert solver.prev(query) == expected_prev
            assert len(solver) == len(values)


def test_random_bulk_construction_and_updates():
    rng = random.Random(103218)
    for size in (1, 31, 63, 64, 65, 129, 4095, 4096, 4097):
        values = [rng.randrange(size) for _ in range(size)]
        expected = set(values)
        bits = "".join("1" if i in expected else "0" for i in range(size))
        sets = (FastSet(size, values), FastSet.from_bits(bits), FastSet.from_bits(bits.encode()))
        for free in sets:
            assert free.tolist() == sorted(expected)
        for _ in range(100):
            value = rng.randrange(size)
            if rng.randrange(2):
                for free in sets:
                    assert free.add(value) == (value not in expected)
                expected.add(value)
            else:
                for free in sets:
                    assert free.discard(value) == (value in expected)
                expected.discard(value)
            query = rng.randrange(-2, size + 2)
            right = min((v for v in expected if v >= query), default=-1)
            left = max((v for v in expected if v <= query), default=-1)
            for free in sets:
                assert len(free) == len(expected)
                assert (query in free) == (query in expected)
                assert free.next(query) == right and free.prev(query) == left
        for free in sets:
            assert free.tolist() == sorted(expected)


def test_published_seat_example(tmp_path):
    root = Path(__file__).resolve().parents[2]
    catalog = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in catalog["modules"] if item["modulePath"] == "library_codex.ordered_set.FastSet")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", module["article"]["markdown"], re.S))
    checks = """
assert (seat, right, left, missing) == (5, 8, 2, -1)
assert free_bits.tolist() == [2, 5, 8]
assert FastSet.from_bits(b"100").next(0) == 0
assert FastSet(65, range(65)).max() == 64
"""
    exec(examples + checks, {})
    source = module["standaloneCode"]
    assert "from library_codex" not in source
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "fast_set.py"
    script.write_text(source + "\n" + examples + checks, encoding="utf-8")
    subprocess.run([sys.executable, "-I", "-S", str(script)], cwd=tmp_path, check=True, timeout=30)
    methods = {item["name"]: item for item in module["classes"][0]["methods"]}
    assert methods["from_bits"]["returnFormat"] == "FastSet"
    for name in ("next", "prev"):
        assert methods[name]["returnFormat"] == "int"
        assert "-1" in methods[name]["returnDescription"]
    for name in ("min", "max"):
        assert "ValueError" in methods[name]["returnDescription"]
