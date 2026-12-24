import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

from library_codex.algorithm.IntegerUtilities import integer_nth_root


def _binary_root(number, degree):
    lo, hi = 0, 1
    while hi ** degree <= number:
        lo, hi = hi, hi * 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** degree <= number:
            lo = mid
        else:
            hi = mid
    return lo


def test_random_roots_against_binary_search():
    rng = random.Random(411)
    for degree in range(1, 65):
        for _ in range(100):
            number = rng.getrandbits(256)
            root = integer_nth_root(number, degree)
            assert root == _binary_root(number, degree)
            assert root ** degree <= number < (root + 1) ** degree
        for bits in (16, 53, 63, 64, 65):
            for _ in range(12):
                number = rng.getrandbits(bits)
                assert integer_nth_root(number, degree) == _binary_root(number, degree)


def test_perfect_powers_and_neighbors():
    rng = random.Random(412)
    for degree in range(2, 65):
        largest = _binary_root((1 << 64) - 1, degree)
        for base in (2, 3, 4, largest, largest + 1, rng.randrange(2, 10**6)):
            power = base ** degree
            assert integer_nth_root(power - 1, degree) == base - 1
            assert integer_nth_root(power, degree) == base
            assert integer_nth_root(power + 1, degree) == base


def test_small_bases_at_every_high_degree_threshold():
    for degree in range(16, 65):
        for base in range(2, 17):
            power = base ** degree
            if power > 1 << 64:
                break
            for delta in (-1, 0, 1):
                assert integer_nth_root(power + delta, degree) == base - (delta < 0)


def test_bit_boundaries_and_large_degrees():
    for bits in (1, 2, 53, 63, 64, 65, 128, 1024):
        for number in ((1 << bits) - 1, 1 << bits, (1 << bits) + 1):
            for degree in (2, 3, 4, 5, 7, 16, 31, 32, 33, 63, 64, 65, bits, bits + 1):
                assert integer_nth_root(number, degree) == _binary_root(number, degree)
    for number in (0, 1, 2, 3, 10**1000):
        assert integer_nth_root(degree=1, number=number) == number
        assert integer_nth_root(number=number, degree=10**50) == min(number, 1)


def test_invalid_arguments():
    for number, degree in ((-1, 1), (-1, 2), (-8, 3), (0, 0), (1, -1), (10, 0)):
        with pytest.raises(ValueError):
            integer_nth_root(number, degree)


def test_article_and_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/algorithm/IntegerUtilities.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert "assert " in examples
    exec(examples, {})
    bundle, _ = build_standalone_code(root / "algorithm/IntegerUtilities.py", root)
    assert "from library_codex" not in bundle
    script = tmp_path / "example.py"
    script.write_text(bundle + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
