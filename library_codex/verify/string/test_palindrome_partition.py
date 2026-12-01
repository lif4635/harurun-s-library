import itertools
import random

import pytest

from library_codex.string.PalindromePartition import PalindromePartition


def brute(sequence):
    n = len(sequence)
    pal = [[False] * n for _ in range(n)]
    dp = [0] + [n + 1] * n
    for r in range(n):
        for l in range(r, -1, -1):
            if sequence[l] == sequence[r] and (r - l < 2 or pal[l + 1][r - 1]):
                pal[l][r] = True
                dp[r + 1] = min(dp[r + 1], dp[l] + 1)
    return dp


def check(sequence):
    expected = brute(sequence)
    solver = PalindromePartition()
    for i, symbol in enumerate(sequence, 1):
        assert solver.add(symbol) == expected[i]
    assert solver.tolist() == expected
    assert PalindromePartition(sequence).tolist() == expected
    assert len(solver) == len(sequence)
    for end, answer in enumerate(expected):
        assert solver.count(end) == answer
        ranges = solver.ranges(end)
        assert len(ranges) == answer
        position = 0
        for l, r in ranges:
            assert l == position and l < r <= end
            assert sequence[l:r] == sequence[l:r][::-1]
            position = r
        assert position == end
    return solver


def test_exhaustive_binary():
    for n in range(12):
        for sequence in itertools.product(range(2), repeat=n):
            check(sequence)


def test_random_and_types():
    rng = random.Random(4519)
    for _ in range(300):
        check([rng.randrange(5) for _ in range(rng.randrange(70))])
    for value in ("", "abacdc", "あいういあねこ", b"abaabab", bytearray(b"abba"), [None, 1, None], [(1,), (2,), (1,)]):
        check(value)


def test_debug_and_invalid_do_not_change_state():
    solver = check("abacdc")
    expected = solver.tolist()
    assert str(solver) == str(expected)
    assert repr(solver) == "PalindromePartition(" + str(expected) + ")"
    copy = solver.tolist()
    copy.clear()
    for end in (-1, 7):
        with pytest.raises(IndexError):
            solver.count(end)
        with pytest.raises(IndexError):
            solver.ranges(end)
    with pytest.raises(TypeError):
        solver.add([])
    assert solver.tolist() == expected
    assert solver.add("a") == brute("abacdca")[-1]


def test_long_periodic_and_long_failure_chain():
    n = 100000
    solver = PalindromePartition("a" * n)
    assert solver.count() == 1
    assert solver.add("b") == 2
    assert solver.ranges() == [(0, n), (n, n + 1)]
    solver = PalindromePartition("ab" * (n // 2))
    assert solver.count() == 2
    assert solver.count(n - 1) == 1
