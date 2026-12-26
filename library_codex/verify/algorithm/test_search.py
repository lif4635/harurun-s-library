import random

import pytest

from library_codex.algorithm.Search import binary_search_float, binary_search_int, kth_element


def test_binary_search_boundaries():
    for target in range(-100, 101):
        assert binary_search_int(lambda x: x >= target, target - 1000, target + 1000) == target
        assert binary_search_int(lambda x: x <= target, target + 1000, target - 1000) == target
    for iterations in (0, 1, 5, 20):
        gap = 1 / (1 << iterations)
        above = binary_search_float(lambda x: x * 3 >= 1, 0.0, 1.0, iterations)
        below = binary_search_float(lambda x: x * 3 <= 1, 1.0, 0.0, iterations)
        assert below < 1 / 3 < above and above - below == gap


@pytest.mark.parametrize("size", [1, 2, 3, 64, 65, 1000])
def test_kth_element_matches_sorted(size):
    rng = random.Random(9000 + size)
    cases = [
        [rng.randrange(10**9) for _ in range(size)],
        list(range(size)),
        list(range(size - 1, -1, -1)),
        [rng.randrange(8) for _ in range(size)],
    ]
    for values in cases:
        before = values[:]
        expected = sorted(values)
        for index in {0, size // 2, size - 1}:
            assert kth_element(values, index) == expected[index]
        assert values == before


def test_kth_element_near_both_ends():
    cases = [
        [x for i in range(200) for x in (i, 399 - i)],
        [0] * 300 + [-1, 1, -2, 2] * 16,
        list(range(201)) + list(range(199, -1, -1)),
        [(i % 7, str(i)) for i in range(300)],
    ]
    for values in cases:
        before = values[:]
        expected = sorted(values)
        for offset in (0, 1, 15, 16, 31, 32):
            for index in (offset, len(values) - 1 - offset):
                assert kth_element(values, index) == expected[index]
                assert values == before
                assert kth_element(iter(values), index) == expected[index]


@pytest.mark.parametrize("size", [8191, 8192, 8193, 8704])
def test_kth_element_sample_boundaries(size):
    rng = random.Random(size)
    step = size // 512
    ties = [0] * size
    ties[1:32 * step:step] = [-1, 1] * 16
    cases = [
        ties,
        [i if i % step else -1 for i in range(size)],
        [i if i % step else size for i in range(size)],
        tuple((rng.randrange(7), i) for i in range(size)),
    ]
    for values in cases:
        before = values[:]
        expected = sorted(values)
        offsets = (0, 1, 15, 16, 31, 32, rng.randrange(1, 32), rng.randrange(size))
        for offset in offsets:
            for index in (offset, size - 1 - offset):
                assert kth_element(values, index) == expected[index]
                assert values == before


def test_kth_element_rejects_out_of_range_index():
    with pytest.raises(IndexError):
        kth_element([], 0)
    with pytest.raises(IndexError):
        kth_element([1], -1)
    with pytest.raises(IndexError):
        kth_element([1], 1)


def test_article_and_standalone(tmp_path):
    import json
    from pathlib import Path
    import re
    import subprocess
    import sys

    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    entry = next(m for m in data["modules"] if m["modulePath"] == kth_element.__module__)
    functions = {f["name"]: f for f in entry["functions"]}
    assert "IndexError" in functions["kth_element"]["returnDescription"]
    assert all(f["complexity"] for f in functions.values())
    example = "\n".join(re.findall(r"```python\n(.*?)```", entry["article"]["markdown"], re.S))
    assert "kth_element" in example
    exec(example, {})
    source = entry["standaloneCode"]
    assert "from library_codex" not in source
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + re.sub(r"(?m)^from library_codex.*$", "", example), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
