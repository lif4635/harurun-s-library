import random
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[3]))

from library_codex.string.PrefixSubstringLCS import (
    PrefixSubstringLCS,
    prefix_substring_lcs,
)
from library_codex.string.RunLengthEncoding import (
    run_length_decode,
    run_length_encode,
)
from library_codex.string.Subsequence import (
    count_distinct_subsequences,
    is_subsequence,
)


def brute_lcs_length(first, second):
    row = [0] * (len(second) + 1)
    for left_value in first:
        diagonal = 0
        for column, right_value in enumerate(second, 1):
            old = row[column]
            if left_value == right_value:
                row[column] = diagonal + 1
            elif row[column - 1] > old:
                row[column] = row[column - 1]
            diagonal = old
    return row[-1]


def brute_distinct_subsequences(sequence):
    result = {()}
    for value in sequence:
        result |= {subsequence + (value,) for subsequence in result}
    return len(result) - 1


def brute_rle(sequence):
    result = []
    for value in sequence:
        if result and result[-1][0] == value:
            result[-1] = value, result[-1][1] + 1
        else:
            result.append((value, 1))
    return result


def test_run_length_encoding():
    rng = random.Random(0)
    for _ in range(5000):
        sequence = tuple(
            rng.randrange(5) for _ in range(rng.randrange(100))
        )
        encoded = run_length_encode(sequence)
        assert encoded == brute_rle(sequence)
        assert run_length_decode(encoded, tuple) == sequence
        assert run_length_encode(iter(sequence)) == encoded
    text = "aaabbccccdaa"
    assert run_length_decode(run_length_encode(text), str) == text
    data = bytes((0, 0, 1, 2, 2, 2))
    assert run_length_decode(run_length_encode(data), bytes) == data
    with pytest.raises(ValueError):
        run_length_decode(((1, -1),))


def test_distinct_subsequences_against_brute():
    rng = random.Random(1)
    for _ in range(3000):
        sequence = tuple(
            rng.randrange(5) for _ in range(rng.randrange(16))
        )
        expected = brute_distinct_subsequences(sequence)
        assert count_distinct_subsequences(sequence) == expected
        assert count_distinct_subsequences(sequence, include_empty=True) == expected + 1
        for mod in (2, 7, 998244353):
            assert count_distinct_subsequences(sequence, mod) == expected % mod
    unhashable = [[1], [2], [1], [3]]
    assert count_distinct_subsequences(unhashable) == 13
    assert is_subsequence([1, 3, 5], range(10))
    assert not is_subsequence([3, 2], range(10))


def test_prefix_substring_lcs_against_brute():
    rng = random.Random(3)
    for _ in range(2000):
        first = tuple(
            rng.randrange(4) for _ in range(rng.randrange(16))
        )
        second = tuple(
            rng.randrange(4) for _ in range(rng.randrange(16))
        )
        queries = []
        solver = PrefixSubstringLCS(first, second)
        for query_id in range(50):
            prefix = rng.randrange(len(first) + 1)
            left = rng.randrange(len(second) + 1)
            right = rng.randrange(left, len(second) + 1)
            queries.append((prefix, left, right))
            assert solver.add(prefix, left, right) == query_id
        expected = [
            brute_lcs_length(first[:prefix], second[left:right])
            for prefix, left, right in queries
        ]
        assert solver.run() == expected
        assert prefix_substring_lcs(first, second, queries) == expected


def test_deep_and_large_without_recursion():
    assert count_distinct_subsequences("a" * 300000) == 300000


if __name__ == "__main__":
    test_run_length_encoding()
    test_distinct_subsequences_against_brute()
    test_prefix_substring_lcs_against_brute()
    test_deep_and_large_without_recursion()
