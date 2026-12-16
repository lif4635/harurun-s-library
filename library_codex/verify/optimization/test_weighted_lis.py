import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

from library_codex.algorithm.SequenceAlgorithms import lis, lis_lengths
from library_codex.optimization.WeightedLIS import weighted_lis, weighted_lis_values
from library_codex.tools.build_library_catalog import build_standalone_code


def increasing(seq, strict):
    if strict:
        return all(x < y for x, y in zip(seq, seq[1:]))
    return all(x <= y for x, y in zip(seq, seq[1:]))


def brute(values, weights, strict):
    scores = list(weights)
    for mask in range(1, 1 << len(values)):
        chosen = [i for i in range(len(values)) if mask >> i & 1]
        if increasing([values[i] for i in chosen], strict):
            last = chosen[-1]
            scores[last] = max(scores[last], sum(weights[i] for i in chosen))
    return scores


def test_random_subsequences():
    rng = random.Random(4719)
    for n in range(1, 11):
        for _ in range(12):
            values = [rng.randrange(-2, 4) for _ in range(n)]
            weights = [rng.randrange(-6, 8) for _ in range(n)]
            for strict in (True, False):
                scores = brute(values, weights, strict)
                assert weighted_lis_values(values, weights, strict) == scores
                for allow_empty in (True, False):
                    expected = max(0, max(scores)) if allow_empty else max(scores)
                    assert weighted_lis(values, weights, strict, allow_empty=allow_empty) == expected
                    score, indices, seq = weighted_lis(values, weights, strict, True, allow_empty)
                    assert score == expected == sum(weights[i] for i in indices)
                    assert all(0 <= i < n for i in indices)
                    assert increasing(indices, True)
                    assert seq == [values[i] for i in indices]
                    assert increasing(seq, strict)
                    assert indices or allow_empty


def test_empty_and_nonpositive():
    assert weighted_lis([], []) == 0
    assert weighted_lis([], [], restore=True) == (0, [], [])
    assert weighted_lis([3], [0], restore=True) == (0, [], [])
    assert weighted_lis([3], [0], restore=True, allow_empty=False) == (0, [0], [3])
    assert weighted_lis((3, 2, 5), (-4, -2, -8), True, True, False) == (-2, [1], [2])
    with pytest.raises(ValueError):
        weighted_lis([], [], allow_empty=False)
    with pytest.raises(ValueError):
        weighted_lis([1], [1, 2])
    with pytest.raises(ValueError):
        weighted_lis([1, 2], [1])


def test_fixed_endpoint_includes_nonpositive_weights():
    assert weighted_lis_values([], []) == []
    assert weighted_lis_values([1, 2, 3], [-3, 0, -7]) == [-3, 0, -7]
    assert weighted_lis_values([1, 2, 3, 4], [3, -2, 0, 5]) == [3, 1, 3, 8]
    assert weighted_lis_values([1, 1, 1], [4, -3, 2]) == [4, -3, 2]
    assert weighted_lis_values([1, 1, 1], [4, -3, 2], False) == [4, 1, 6]
    with pytest.raises(ValueError):
        weighted_lis_values([], [1])


def test_ties_and_large_weights():
    x = 10**50
    values = [-x, 1, 1, x]
    weights = [x, -1, x, x]
    assert weighted_lis(values, weights, restore=True) == (3 * x, [0, 2, 3], [-x, 1, x])
    assert weighted_lis([2, 2, 2], [5, 2, 4]) == 5
    assert weighted_lis([2, 2, 2], [5, 2, 4], False, True) == (11, [0, 1, 2], [2, 2, 2])
    assert weighted_lis(range(4096), [3] * 4096, restore=True)[1] == list(range(4096))


def test_unit_weights_match_lis():
    rng = random.Random(17298)
    for n in (0, 1, 33, 127, 8192):
        values = [rng.randrange(100) for _ in range(n)]
        for strict in (True, False):
            assert weighted_lis(values, [1] * n, strict) == lis(values, strict)
            assert weighted_lis_values(values, [1] * n, strict) == lis_lengths(values, strict)


def test_article_and_standalone(tmp_path):
    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/optimization/WeightedLIS.md").read_text(encoding="utf-8")
    example, = re.findall(r"```python\n(.*?)```", article, re.S)
    exec(example, {})
    source, dependencies = build_standalone_code(root / "optimization/WeightedLIS.py", root)
    assert dependencies == []
    script = tmp_path / "main.py"
    example = re.sub(r"^from library_codex\..*$", "", example, flags=re.M)
    script.write_text(source + "\n" + example, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
