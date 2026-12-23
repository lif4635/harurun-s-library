import itertools
import random
import re
import subprocess
import sys
from pathlib import Path

from library_codex.string.PrefixFunction import borders, min_period, periods, prefix_counts, prefix_function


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


def direct_counts(s, text):
    return [
        sum(text[i:i + k] == s[:k] for i in range(len(text) - k + 1))
        for k in range(len(s) + 1)
    ]


def test_prefix_counts_boundaries_and_overlaps():
    assert prefix_counts("") == [1]
    assert prefix_counts("", "abc") == [4]
    assert prefix_counts("abc", "") == [1, 0, 0, 0]
    assert prefix_counts("ababa") == [6, 3, 2, 2, 1, 1]
    assert prefix_counts("aaaa", text="aaa") == [4, 3, 2, 1, 0]
    assert prefix_counts("あいあ", "あいあいあ") == [6, 3, 2, 2]
    assert prefix_counts(b"\xff\0", b"\0\xff\0\xff") == [5, 2, 1]
    assert prefix_counts([[1], [], [1]], [[1], [], [1], [], [1]]) == [6, 3, 2, 2]


def test_prefix_counts_exhaustive():
    words = [s for n in range(6) for s in itertools.product((0, 1), repeat=n)]
    for s in words:
        assert prefix_counts(s) == direct_counts(s, s)
        for text in words:
            assert prefix_counts(s, text) == direct_counts(s, text)


def test_random_prefix_counts():
    rng = random.Random(122401)
    for _ in range(500):
        s = [rng.randrange(-1, 2) for _ in range(rng.randrange(25))]
        text = [rng.randrange(-1, 2) for _ in range(rng.randrange(60))]
        original = s.copy(), text.copy()
        assert prefix_counts(s) == direct_counts(s, s)
        assert prefix_counts(s, text) == direct_counts(s, text)
        assert (s, text) == original


def test_prefix_counts_long_chain():
    n = 100000
    s = "a" * n
    assert prefix_counts(s) == list(range(n + 1, 0, -1))
    assert prefix_counts(s, s + s) == list(range(2 * n + 1, n, -1))


def test_article_and_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/string/PrefixFunction.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert "prefix_counts(" in examples
    exec(examples, {})
    bundle, _ = build_standalone_code(root / "string/PrefixFunction.py", root)
    assert "from library_codex" not in bundle
    path = tmp_path / "prefix_function.py"
    path.write_text(bundle + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(path)], cwd=tmp_path, check=True, timeout=30)
