import math
import random
import subprocess
import sys
from pathlib import Path

import pytest

from library_codex.combinatorial_series.StirlingNumbers import (
    stirling_first_column,
    stirling_first_row,
    stirling_second_column,
    stirling_second_row,
)


def tables(size, mod):
    first = [[1]]
    second = [[1]]
    for n in range(1, size + 1):
        a = [0] * (n + 1)
        b = [0] * (n + 1)
        for k in range(1, n + 1):
            a[k] = (first[-1][k - 1] + (n - 1) * (first[-1][k] if k < n else 0)) % mod
            b[k] = (second[-1][k - 1] + k * (second[-1][k] if k < n else 0)) % mod
        first.append(a)
        second.append(b)
    return first, second


def test_rows_and_columns_against_recurrences():
    for mod in (2, 3, 17, 257, 998244353, 1000000007):
        size = min(35, mod - 1)
        first, second = tables(size, mod)
        for n in range(size + 1):
            assert stirling_first_row(n, mod) == first[n]
            assert stirling_first_row(n, mod, signed=True) == [
                (-value if (n - k) & 1 else value) % mod for k, value in enumerate(first[n])
            ]
            assert stirling_second_row(n, mod) == second[n]
            for k in range(n + 1):
                assert stirling_first_column(k, n, mod) == [
                    first[i][k] if k <= i else 0 for i in range(n + 1)
                ]
                assert stirling_second_column(k, n, mod) == [
                    second[i][k] if k <= i else 0 for i in range(n + 1)
                ]


def test_columns_across_transform_and_truncation_boundaries():
    for mod in (998244353, 1000000007):
        first, second = tables(260, mod)
        for n in (63, 64, 65, 127, 128, 129, 255, 256, 260):
            for k in (0, 1, 2, 3, 4, 16, n // 2, n - 2, n - 1, n):
                assert stirling_first_column(k, n, mod) == [
                    first[i][k] if k <= i else 0 for i in range(n + 1)
                ]
                assert stirling_second_column(k, n, mod) == [
                    second[i][k] if k <= i else 0 for i in range(n + 1)
                ]


def test_column_validation():
    for function in (stirling_first_column, stirling_second_column):
        assert function(0, 0) == [1]
        assert function(2, 1) == []
        for k in range(3):
            with pytest.raises(ValueError):
                function(k, 17, 17)
        with pytest.raises(ValueError):
            function(-1, 3)
        with pytest.raises(ValueError):
            function(1, -1)


def test_random_columns():
    rng = random.Random(123039)
    for mod in (101, 998244353, 1000000007):
        first, second = tables(100, mod)
        for _ in range(100):
            n = rng.randrange(101)
            k = rng.randrange(n + 1)
            for function, table in ((stirling_first_column, first), (stirling_second_column, second)):
                assert function(column=k, upper=n, mod=mod) == [
                    table[i][k] if i >= k else 0 for i in range(n + 1)
                ]


def test_large_near_diagonal_columns():
    n = 20000
    mod = 998244353
    for function, coefficient in ((stirling_first_column, 2), (stirling_second_column, 1)):
        assert function(n, n) == [0] * n + [1]
        assert function(n - 1, n) == [0] * (n - 1) + [1, math.comb(n, 2) % mod]
        assert function(n - 2, n) == [0] * (n - 2) + [
            1, math.comb(n - 1, 2) % mod,
            (3 * math.comb(n, 4) + coefficient * math.comb(n, 3)) % mod,
        ]


def test_columns_keep_modulus_bound_in_fast_paths():
    for function in (stirling_first_column, stirling_second_column):
        for k in (0, 1, 2, 3, 16, 17):
            with pytest.raises(ValueError):
                function(k, 17, 17)
        assert function(18, 17, 17) == []


def test_precomputation_uses_only_nonzero_suffix(monkeypatch):
    import library_codex.combinatorial_series.StirlingNumbers as module

    original = module._factorials
    sizes = []

    def recorded(size, mod):
        sizes.append(size)
        return original(size, mod)

    monkeypatch.setattr(module, "_factorials", recorded)
    first, second = tables(20, 998244353)
    for function, table in ((stirling_first_column, first), (stirling_second_column, second)):
        for k in range(3):
            assert function(k, 20) == [table[i][k] if i >= k else 0 for i in range(21)]
        assert not sizes
    for function in (stirling_first_column, stirling_second_column):
        assert len(function(19936, 20000)) == 20001
    assert sizes == [65, 65]


def test_standalone_columns(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    source = root / "combinatorial_series/StirlingNumbers.py"
    code, _ = build_standalone_code(source, root)
    code += "\nassert stirling_first_column(2, 4) == [0, 0, 1, 3, 11]\n"
    code += "assert stirling_second_column(2, 4) == [0, 0, 1, 3, 7]\n"
    code += "assert stirling_first_column(3, 5) == [0, 0, 0, 1, 6, 35]\n"
    code += "assert stirling_second_column(3, 5) == [0, 0, 0, 1, 6, 25]\n"
    script = tmp_path / "solution.py"
    script.write_text(code, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=60)
