import random

import pytest

from library_codex.string.LongestCommonSubsequence import lcs_length, restore_lcs
from library_codex.string.Subsequence import is_subsequence


def brute(first, second):
    row = [0] * (len(second) + 1)
    for value in first:
        old = row
        row = [0] * len(old)
        for j, other in enumerate(second, 1):
            row[j] = old[j - 1] + 1 if value == other else max(old[j], row[j - 1])
    return row[-1]


def validate(first, second, sparse):
    expected = brute(first, second)
    assert lcs_length(first, second, sparse=sparse) == expected
    result = restore_lcs(first, second, sparse=sparse)
    assert len(result) == expected
    assert is_subsequence(result, first)
    assert is_subsequence(result, second)
    expected_type = type(first) if isinstance(first, (str, bytes, bytearray, tuple)) else list
    assert type(result) is expected_type


def test_random_against_dp():
    rng = random.Random(2)
    for _ in range(5000):
        first = "".join(rng.choice("abcd") for _ in range(rng.randrange(30)))
        second = "".join(rng.choice("abcd") for _ in range(rng.randrange(30)))
        validate(first, second, False)
        validate(first, second, True)


@pytest.mark.parametrize("sparse", [False, True])
def test_types_and_swapped_lengths(sparse):
    for cast in (str, bytes, bytearray, tuple, list):
        for a, b in (([0, 1, 1, 2], [2, 1]), ([2, 1], [0, 1, 1, 2]), ([], []), ([1], []), ([], [1])):
            first, second = cast(a), cast(b)
            validate(first, second, sparse)
    validate([10**40, -3, None, 10**40], [None, 10**40], sparse)


def test_unhashable_default_and_sparse_rejection():
    validate([[1], [2], [3], [2]], [[2], [1], [3], [2]], False)
    with pytest.raises(TypeError):
        lcs_length([[1]], [[1]], sparse=True)
    with pytest.raises(TypeError):
        restore_lcs([[1]], [[1]], sparse=True)


def test_deep_and_large_without_recursion():
    size = 20000
    assert lcs_length("a" * size + "b" * size, "b" * size + "a" * size) == size
    result = restore_lcs("ab" * 1500, "ba" * 1500)
    assert len(result) == 2999
    assert is_subsequence(result, "ab" * 1500)
    assert is_subsequence(result, "ba" * 1500)
    first = list(range(100000))
    second = first[::2]
    assert lcs_length(first, second, sparse=True) == len(second)
    assert restore_lcs(first, second, sparse=True) == second
