import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

from library_codex.algorithm.SequenceAlgorithms import (
    coordinate_compress,
    inversion_count,
    lis,
    lis_count,
    lis_lengths,
    merge_intervals,
)


def test_inversion_lis_against_subsequences():
    rng = random.Random(90)
    for n in range(11):
        for _ in range(300):
            values = [rng.randrange(-5, 6) for _ in range(n)]
            expected_inv = sum(values[i] > values[j]
                               for i in range(n) for j in range(i + 1, n))
            assert inversion_count(values) == expected_inv
            for strict in (False, True):
                expected = count = 0
                for mask in range(1 << n):
                    seq = [values[i] for i in range(n) if mask >> i & 1]
                    valid = all(seq[i] < seq[i + 1] if strict
                                else seq[i] <= seq[i + 1]
                                for i in range(len(seq) - 1))
                    if not valid:
                        continue
                    if len(seq) > expected:
                        expected, count = len(seq), 1
                    elif len(seq) == expected:
                        count += 1
                assert lis_count(iter(values), strict) == (expected, count)
                assert lis_count(values, strict, 3) == (expected, count % 3)
                length, indices, sequence = lis(
                    values, strict, True
                )
                assert length == expected == len(indices) == len(sequence)
                assert sequence == [values[i] for i in indices]
                assert indices == sorted(set(indices))
                assert all(a < b if strict else a <= b for a, b in zip(sequence, sequence[1:]))
                assert lis(iter(values), strict) == expected
                dp = []
                for i, x in enumerate(values):
                    dp.append(1 + max((dp[j] for j in range(i)
                                       if (values[j] < x if strict else values[j] <= x)), default=0))
                assert lis_lengths(iter(values), strict) == dp


def test_lis_count_boundaries():
    assert lis_count([]) == (0, 1)
    assert lis_count(iter(()), mod=1) == (0, 0)
    assert lis_count([7], mod=1) == (1, 0)
    assert lis_count("aaaa") == (1, 4)
    assert lis_count("aaaa", strict=False) == (4, 1)
    assert lis_count([[1], [2], [2], [3]]) == (3, 2)
    assert lis_count([1, 1, 2, 3], mod=2) == (3, 0)
    for mod in (0, -1):
        with pytest.raises(ValueError):
            lis_count([], mod=mod)
        with pytest.raises(ValueError):
            lis_count([1, 2], mod=mod)


def test_lis_count_large():
    values = [x for i in range(100) for x in (2 * i + 1, 2 * i)]
    for strict in (False, True):
        assert lis_count(values, strict) == (100, 2**100)
        assert lis_count(values, strict, 998244353) == (100, pow(2, 100, 998244353))


def test_compression_and_intervals():
    ordered, mapping = coordinate_compress([3, 1, 3, -2])
    assert ordered == [-2, 1, 3] and [mapping[x] for x in ordered] == [0, 1, 2]
    assert merge_intervals([(1, 3), (3, 5), (8, 9)]) == [(1, 5), (8, 9)]
    assert merge_intervals([(1, 3), (3, 5)], False) == [(1, 3), (3, 5)]


def test_restore_last_matching_indices():
    assert lis(iter(()), restore=True) == (0, [], [])
    assert lis((3, 1, 1, 4, 2, 3, 3), restore=True) == (3, [2, 4, 6], [1, 2, 3])
    assert lis("aaaa", strict=False, restore=True) == (4, [0, 1, 2, 3], list("aaaa"))
    assert lis_lengths([1, 3, 2, 4, 0]) == [1, 2, 2, 3, 1]
    assert lis(range(100000)) == 100000
    assert lis(range(100000, 0, -1)) == 1


def test_article_and_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/algorithm/SequenceAlgorithms.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert examples
    exec(examples, {})
    bundle, _ = build_standalone_code(root / "algorithm/SequenceAlgorithms.py", root)
    assert "from library_codex" not in bundle
    script = tmp_path / "sequence.py"
    script.write_text(bundle + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
