import itertools
import random

from library_codex.string.PrefixFunction import borders, min_period, periods, prefix_function


def check_periods(sequence):
    n = len(sequence)
    expected = [
        p for p in range(1, n + 1)
        if all(sequence[i] == sequence[i % p] for i in range(p, n))
    ]
    exact = [p for p in range(1, n + 1) if sequence[:p] * (n // p) == sequence]
    common = [k for k in range(1, n) if sequence[:k] == sequence[-k:]]
    pi = prefix_function(sequence)
    assert len(pi) == n
    if n:
        assert pi[-1] == (common[-1] if common else 0)
    assert periods(sequence) == expected
    assert periods(sequence, exact=True) == exact
    assert min_period(sequence) == (expected[0] if expected else 0)
    assert min_period(sequence, exact=True) == (exact[0] if exact else 0)
    assert borders(sequence) == common


def test_periods_complete_and_partial_repeats():
    assert periods("ababa") == [2, 4, 5]
    assert periods("ababa", exact=True) == [5]
    assert min_period("ababa") == 2
    assert min_period("ababa", exact=True) == 5
    assert borders("ababa") == [1, 3]
    assert periods("abc" * 4, exact=True) == [3, 6, 12]
    assert borders("abc" * 4) == [3, 6, 9]
    assert periods("aabaaabaa") == [4, 7, 8, 9]
    assert borders("aabaaabaa") == [1, 2, 5]
    assert periods("ab" * 36, exact=True) == [2, 4, 6, 8, 12, 18, 24, 36, 72]
    for s in ("", "a", "aaaa", "abcde", "あいあいあ", b"\xff\0\xff", [[1], [], [1], []]):
        check_periods(s)


def test_exhaustive_binary_periods():
    for size in range(11):
        for s in itertools.product((0, 1), repeat=size):
            check_periods(s)
            assert prefix_function(s) == [
                max(k for k in range(end) if s[:k] == s[end - k:end])
                for end in range(1, size + 1)
            ]


def test_random_periods():
    rng = random.Random(122201)
    for _ in range(500):
        block = [rng.randrange(-2, 3) for _ in range(rng.randrange(1, 16))]
        s = (block * 5)[:rng.randrange(5 * len(block) + 1)]
        if s and rng.randrange(2):
            s[rng.randrange(len(s))] = -3
        original = s.copy()
        check_periods(s)
        assert s == original


def test_deep_without_recursion():
    size = 300000
    s = "ab" * (size // 2) + "a"
    assert min_period(s) == 2
    assert min_period(s, exact=True) == size + 1
    assert periods(s, exact=True) == [size + 1]
    assert borders(s) == list(range(1, size, 2))
