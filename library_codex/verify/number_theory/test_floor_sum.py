import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

from library_codex.number_theory.FloorSum import floor_sum, mod_affine_range_count


def test_floor_sum_and_mod_affine_against_direct_sum():
    rng = random.Random(101)
    for _ in range(5_000):
        n = rng.randrange(100)
        modulus = rng.randrange(1, 100)
        multiplier = rng.randrange(-200, 201)
        addend = rng.randrange(-200, 201)
        assert floor_sum(n, modulus, multiplier, addend) == sum(
            (multiplier * i + addend) // modulus for i in range(n)
        )
        y = rng.randrange(modulus + 1)
        assert mod_affine_range_count(
            multiplier, addend, modulus, n, y
        ) == sum((multiplier * i + addend) % modulus < y for i in range(n))


def test_random_rectangles_against_enumeration():
    rng = random.Random(122303)
    for _ in range(5_000):
        m = rng.randrange(1, 50)
        a = rng.randrange(-200, 201)
        b = rng.randrange(-200, 201)
        left = rng.randrange(-100, 101)
        right = left + rng.randrange(100)
        low = rng.randrange(m + 1)
        high = rng.randrange(low, m + 1)
        expected = sum(low <= (a * x + b) % m < high for x in range(left, right))
        assert mod_affine_range_count(a, b, m, right, high, x_start=left, y_start=low) == expected


def test_keyword_calls_and_half_open_boundaries():
    assert floor_sum(n=4, modulus=10, multiplier=6, addend=3) == 3
    assert mod_affine_range_count(multiplier=1, addend=0, modulus=5, x_limit=8, y_limit=3) == 6
    assert mod_affine_range_count(1, 0, 5, 8, 3, y_start=2) == 2
    assert mod_affine_range_count(1, 0, 5, -1, 3, x_start=-3) == 1
    assert mod_affine_range_count(1, 0, 5, -2, 3, x_start=-3, y_start=2) == 1
    assert mod_affine_range_count(1, 0, 5, -2, 2, x_start=-3, y_start=1) == 0
    assert mod_affine_range_count(1, 0, 5, -2, 5, x_start=-2) == 0
    assert mod_affine_range_count(1, 0, 5, 5, 5, y_start=5) == 0
    with pytest.raises(TypeError):
        mod_affine_range_count(1, 0, 5, 8, 3, 1, 2)


def test_huge_signed_values_and_repeated_residues():
    n = 10**80
    assert floor_sum(0, 1, -n, n) == 0
    assert floor_sum(1, n, n * n, -1) == -1
    assert floor_sum(n, 1, -3, 2) == -3 * n * (n - 1) // 2 + 2 * n
    assert mod_affine_range_count(2, -7, 1, n, 1, x_start=-n) == 2 * n
    assert mod_affine_range_count(-12, -1, 6, n, 6, y_start=5) == n
    assert mod_affine_range_count(0, -1, 6, n, 5) == 0
    for extra in range(3):
        right = 3 * n + extra
        assert mod_affine_range_count(-8, -1, 12, right, 11, x_start=-3 * n, y_start=3) == (
            4 * n + max(0, extra - 1)
        )
    m = n + 17
    a, b = -n * n - 11, n**3 + 13000
    assert floor_sum(40, m, a, b) == sum((a * i + b) // m for i in range(40))
    assert mod_affine_range_count(a, b, m, -n + 40, 3000, x_start=-n, y_start=7) == sum(
        7 <= (a * x + b) % m < 3000 for x in range(-n, -n + 40)
    )


def test_long_ranges_by_period():
    rng = random.Random(122304)
    for _ in range(500):
        m = rng.randrange(1, 90)
        a, b = rng.randrange(-m, m), rng.randrange(-m, m)
        x = -10**45 + rng.randrange(m)
        n = rng.choice((2**63 - 1, 2**63, 10**70 + rng.randrange(m)))
        low = rng.randrange(m)
        high = rng.randrange(low + 1, m + 1)
        hits = [low <= (a * i + b) % m < high for i in range(x, x + m)]
        q, r = divmod(n, m)
        assert mod_affine_range_count(a, b, m, x + n, high, x_start=x, y_start=low) == (
            q * sum(hits) + sum(hits[:r])
        )


def test_reject_invalid_bounds_even_on_empty_ranges():
    for n, m in ((-1, 5), (0, 0), (0, -1)):
        with pytest.raises(ValueError):
            floor_sum(n, m, 0, 0)
    for m, left, right, low, high in (
        (0, 0, 0, 0, 0), (-1, 0, 0, 0, 0), (5, 0, -1, 0, 0),
        (5, -1, -2, 0, 5), (5, 2, 2, -1, 0), (5, 2, 2, 3, 2), (5, 2, 2, 0, 6),
    ):
        with pytest.raises(ValueError):
            mod_affine_range_count(0, 0, m, right, high, x_start=left, y_start=low)


def test_article_and_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/number_theory/FloorSum.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert "x_start" in examples and "y_start" in examples
    exec(examples, {})
    bundle, _ = build_standalone_code(root / "number_theory/FloorSum.py", root)
    assert "from library_codex" not in bundle
    path = tmp_path / "floor_sum.py"
    path.write_text(bundle + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(path)], cwd=tmp_path, check=True, timeout=30)
