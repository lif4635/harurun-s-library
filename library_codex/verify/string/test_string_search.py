import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))

from library_codex.string.StringSearch import (
    StringSearch,
    kmp_search,
    lcp_naive,
    prefix_function,
)


def compare(first, second):
    return (first > second) - (first < second)


def test_string_search_against_brute():
    rng = random.Random(4)
    for _ in range(1000):
        sequence = tuple(
            rng.randrange(5) for _ in range(rng.randrange(1, 50))
        )
        search = StringSearch(sequence)
        for _ in range(50):
            first = rng.randrange(len(sequence))
            second = rng.randrange(len(sequence))
            assert search.lcp(first, second) == lcp_naive(
                sequence[first:], sequence[second:]
            )
            assert search.strcmp(first, second) == compare(
                sequence[first:], sequence[second:]
            )
            left1 = rng.randrange(len(sequence) + 1)
            right1 = rng.randrange(left1, len(sequence) + 1)
            left2 = rng.randrange(len(sequence) + 1)
            right2 = rng.randrange(left2, len(sequence) + 1)
            expected_lcp = lcp_naive(
                sequence[left1:right1], sequence[left2:right2]
            )
            assert search.lcp(left1, right1, left2, right2) == expected_lcp
            assert search.lcp((left1, right1), (left2, right2)) == expected_lcp
            expected_compare = compare(
                sequence[left1:right1], sequence[left2:right2]
            )
            assert search.strcmp(left1, right1, left2, right2) == expected_compare
            assert search.strcmp((left1, right1), (left2, right2)) == expected_compare
        pattern = tuple(rng.randrange(5) for _ in range(rng.randrange(8)))
        limit = len(sequence) if not pattern else len(sequence) - len(pattern) + 1
        positions = [
            index for index in range(limit)
            if sequence[index:index + len(pattern)] == pattern
        ]
        assert search.count(pattern) == len(positions)
        assert search.occurrences(pattern, True) == positions

    empty = StringSearch(())
    assert empty.lcp(0, 0, 0, 0) == 0
    assert empty.strcmp((0, 0), (0, 0)) == 0


def test_kmp_random():
    rng = random.Random(81420)
    for n in range(40):
        for m in range(12):
            text = [rng.randrange(4) for _ in range(n)]
            pattern = [rng.randrange(4) for _ in range(m)]
            expected = [i for i in range(n - m + 1) if text[i:i + m] == pattern]
            assert kmp_search(text, pattern) == expected
    assert prefix_function("ababa") == [0, 0, 1, 2, 3]


def test_overlapping_occurrences():
    search = StringSearch("banana")
    assert search.search("ana") == (1, 3)
    assert search.count("ana") == 2
    assert search.occurrences("ana") == [3, 1]
    assert search.occurrences("ana", True) == kmp_search("banana", "ana") == [1, 3]


def test_empty_pattern():
    for text in ("", "a", "banana"):
        n = len(text)
        search = StringSearch(text)
        assert search.search("") == (0, n)
        assert search.count("") == n
        assert search.occurrences("", True) == list(range(n))
        assert kmp_search(text, "") == list(range(n + 1))


if __name__ == "__main__":
    test_string_search_against_brute()
    test_kmp_random()
    test_overlapping_occurrences()
    test_empty_pattern()
