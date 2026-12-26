from collections import Counter
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))

from library_codex.string.AhoCorasick import AhoCorasick


def occurrence_positions(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))
    return [
        start for start in range(len(text) - len(pattern) + 1)
        if text[start:start + len(pattern)] == pattern
    ]


def validate_aho(patterns, text, alphabet=None, complete_transitions=True):
    aho = AhoCorasick(alphabet)
    for pattern_id, pattern in enumerate(patterns):
        assert aho.add(pattern, pattern_id + 1000) == pattern_id
    aho.build(complete_transitions)
    expected_positions = [
        occurrence_positions(text, pattern) for pattern in patterns
    ]
    expected_counts = list(map(len, expected_positions))
    assert aho.count_by_pattern(text) == expected_counts
    assert aho.count_matches(text) == sum(expected_counts)
    assert aho.match(text) == sum(expected_counts)
    assert aho.match(text, True) == {
        pattern_id + 1000: count
        for pattern_id, count in enumerate(expected_counts)
    }
    assert aho.match_positions(text) == expected_positions
    actual = Counter(aho.finditer(text))
    expected = Counter(
        (start + len(pattern), pattern_id + 1000)
        for pattern_id, pattern in enumerate(patterns)
        for start in expected_positions[pattern_id]
    )
    assert actual == expected
    failure_tree = aho.failure_tree()
    assert sum(map(len, failure_tree)) == len(aho) - 1


def test_random_aho_against_brute():
    rng = random.Random(1)
    for trial in range(5000):
        patterns = [
            "".join(rng.choice("abc") for _ in range(rng.randrange(10)))
            for _ in range(rng.randrange(20))
        ]
        text = "".join(rng.choice("abcd") for _ in range(rng.randrange(50)))
        validate_aho(patterns, text)
        validate_aho(patterns, text, "abc")
        if trial < 100:
            validate_aho(patterns, text, "abc", False)


def test_integer_alphabet():
    patterns = [(), (1,), (1, 2), (2, 1), (1, 2)]
    text = (1, 2, 1, 2, 3, 1)
    validate_aho(patterns, text)
    validate_aho(patterns, text, range(4))


def test_dense_without_completed_transitions():
    patterns = ["aabx", "ab", "bx", "x", ""]
    text = "aaabxaabxabx"
    validate_aho(patterns, text, "abx", False)


def test_repeated_short_texts_and_shared_ids():
    patterns = ["", "a", "ba", "aba", "ba", "", "ab" * 2048, "b" * 4096]
    ids = [5, 1, 2, 1, 2, 5, 3, 4]
    for alphabet, complete in ((None, True), ("ab", False), ("ab", True)):
        aho = AhoCorasick(alphabet)
        for pattern, label in zip(patterns, ids):
            aho.add(pattern, label)
        aho.build(complete)
        state = 0
        for symbol in "aba":
            state = aho.step(state, symbol)
        assert state == aho.pattern_nodes[3]
        assert aho.step(state, "#") == 0
        for text in ("ababa", "", "aba#ba", "#", "ab", "a", "ababa"):
            counts = [len(occurrence_positions(text, p)) for p in patterns]
            grouped = Counter()
            for label, count in zip(ids, counts):
                grouped[label] += count
            assert aho.count_by_pattern(iter(text)) == counts
            assert aho.count_by_id(iter(text)) == dict(grouped)
            assert aho.count_matches(iter(text)) == sum(counts)


def test_many_overlapping_matches():
    n = 8192
    text = "a" * n + "!" + "a" * n
    for alphabet, complete in ((None, True), ("a", False), ("a", True)):
        aho = AhoCorasick(alphabet)
        for length in range(97):
            aho.add("a" * length)
        aho.build(complete)
        expected = [len(text) + 1] + [2 * (n + 1 - k) for k in range(1, 97)]
        assert aho.count_by_pattern(iter(text)) == expected
        assert aho.count_matches(text) == sum(expected)


def test_deep_pattern_without_recursion():
    n = 300000
    pattern = "a" * n
    aho = AhoCorasick("ab")
    aho.add(pattern)
    aho.add("b")
    aho.build()
    assert aho.count_by_pattern(pattern + "b") == [1, 1]
    assert aho.node_count == n + 2


def test_article_and_standalone(tmp_path):
    import json
    from pathlib import Path
    import re
    import subprocess
    import sys

    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    entry = next(m for m in data["modules"] if m["modulePath"] == AhoCorasick.__module__)
    cls = next(c for c in entry["classes"] if c["name"] == "AhoCorasick")
    methods = {m["name"]: m for m in cls["methods"]}
    assert "半開区間" in methods["finditer"]["returnDescription"]
    assert "登録番号" in methods["count_by_pattern"]["returnDescription"]
    assert "キー" in methods["count_by_id"]["returnDescription"]
    assert all(m["complexity"] for m in methods.values())
    example = "\n".join(re.findall(r"```python\n(.*?)```", entry["article"]["markdown"], re.S))
    assert "count_by_pattern" in example
    exec(example, {})
    source = entry["standaloneCode"]
    assert "from library_codex" not in source
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + re.sub(r"(?m)^from library_codex.*$", "", example), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


if __name__ == "__main__":
    test_random_aho_against_brute()
    test_integer_alphabet()
    test_dense_without_completed_transitions()
    test_repeated_short_texts_and_shared_ids()
    test_many_overlapping_matches()
    test_deep_pattern_without_recursion()
