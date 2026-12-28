import itertools
import random
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[3]))

from library_codex.string.Manacher import (
    Manacher,
    PalindromeQuery,
    enumerate_leftmost_palindromes,
    enumerate_palindrome_lengths,
    enumerate_palindromes,
    get_palindromes,
    manacher,
    manacher_even,
    palindrome_radii,
)


def is_palindrome(sequence):
    return sequence == sequence[::-1]


def brute_radii(sequence):
    n = len(sequence)
    odd = [0] * n
    even = [0] * n
    for center in range(n):
        while (
            center - odd[center] >= 0
            and center + odd[center] < n
            and sequence[center - odd[center]]
            == sequence[center + odd[center]]
        ):
            odd[center] += 1
        while (
            center - even[center] - 1 >= 0
            and center + even[center] < n
            and sequence[center - even[center] - 1]
            == sequence[center + even[center]]
        ):
            even[center] += 1
    return odd, even


def validate_manacher(sequence):
    odd, even = brute_radii(sequence)
    assert manacher(sequence) == odd
    assert manacher_even(sequence) == even
    assert palindrome_radii(sequence) == (odd, even)
    lengths = []
    intervals = []
    invalid_empty = []
    for center in range(len(sequence)):
        lengths.append(2 * odd[center] - 1)
        intervals.append((center - odd[center] + 1, center + odd[center]))
        invalid_empty.append(intervals[-1])
        if center + 1 < len(sequence):
            radius = even[center + 1]
            lengths.append(2 * radius)
            intervals.append((center + 1 - radius, center + 1 + radius))
            invalid_empty.append(intervals[-1] if radius else (-1, -1))
    assert enumerate_palindrome_lengths(sequence) == lengths
    assert Manacher(sequence) == lengths
    assert enumerate_palindromes(sequence) == intervals
    assert enumerate_palindromes(sequence, include_empty=False) == invalid_empty
    assert get_palindromes(sequence) == invalid_empty

    expected_leftmost = []
    for right in range(1, len(sequence) + 1):
        expected_leftmost.append(min(
            left for left in range(right)
            if is_palindrome(sequence[left:right])
        ))
    assert enumerate_leftmost_palindromes(sequence) == expected_leftmost

    query = PalindromeQuery(sequence)
    n = len(sequence)
    assert len(query) == n
    assert (query.odd, query.even) == (odd, even)
    assert query.tolist() == lengths
    assert query.is_palindrome() is is_palindrome(sequence)
    count = 0
    best = (0, 0)
    for left in range(n + 1):
        assert query.is_palindrome(left) is is_palindrome(sequence[left:])
        for right in range(left, n + 1):
            expected = is_palindrome(sequence[left:right])
            assert query.is_palindrome(left, right) is expected
            if expected and left < right:
                count += 1
                if right - left > best[1] - best[0]:
                    best = (left, right)
    assert query.count() == count
    assert query.longest() == best


def test_exhaustive_binary():
    for size in range(13):
        for values in itertools.product(("a", "b"), repeat=size):
            validate_manacher("".join(values))


def test_random_against_brute():
    rng = random.Random(0)
    for _ in range(5000):
        validate_manacher("".join(
            rng.choice("abc") for _ in range(rng.randrange(25))
        ))


def test_sequence_types():
    validate_manacher((2, -1, 2, 2, -1, 2))
    validate_manacher(bytes((0, 2, 0, 255, 0, 2, 0)))
    validate_manacher("たけやぶやけた🦊ああ")
    validate_manacher([[0], [], [0], [1], [1]])


def test_invalid_intervals():
    for text in ("", "a", "abba"):
        query = PalindromeQuery(text)
        n = len(query)
        for left, right in ((-1, 0), (-1, -1), (1, 0), (0, n + 1), (n + 1, n + 1), (n + 1, None)):
            with pytest.raises(IndexError):
                query.is_palindrome(left=left, right=right)
        assert query.is_palindrome(left=n, right=n)


def test_debug_output_and_leftmost_tie():
    for text in ("", "abbaXbaab", "abacdc", "aaaa"):
        query = PalindromeQuery(text)
        expected = enumerate_palindrome_lengths(text)
        values = query.tolist()
        assert values == expected
        assert values is not query.tolist()
        values.append(99)
        assert str(query) == str(expected)
        assert repr(query) == f"PalindromeQuery({expected})"
        assert query.tolist() == expected
        assert query.is_palindrome() is is_palindrome(text)
    assert PalindromeQuery("abbaXbaab").longest() == (0, 4)
    assert PalindromeQuery("abacdc").longest() == (0, 3)
    assert PalindromeQuery("aaaa").count() == 10


def test_deep_without_recursion():
    size = 400000
    sequence = "a" * size
    odd, even = palindrome_radii(sequence)
    assert odd[size // 2] == size // 2
    assert even[size // 2] == size // 2
    query = PalindromeQuery(sequence)
    assert query.is_palindrome()
    assert query.is_palindrome(1, size)
    assert query.longest() == (0, size)
    assert query.count() == size * (size + 1) // 2
