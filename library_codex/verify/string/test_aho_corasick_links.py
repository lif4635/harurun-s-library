import random

from library_codex.string.AhoCorasick import AhoCorasick
from library_codex.string.AhoCorasickLinks import aho_links


def brute_links(patterns):
    index = {(): 0}
    terminal = []
    for pattern in patterns:
        word = tuple(pattern)
        for end in range(1, len(word) + 1):
            index.setdefault(word[:end], len(index))
        terminal.append(index[word])
    parent = [index[prefix[:-1]] for prefix in index]
    failure = [0]
    for prefix in index:
        for start in range(1, len(prefix) + 1):
            suffix = prefix[start:]
            if suffix in index:
                failure.append(index[suffix])
                break
    return parent, failure, terminal


def test_empty_duplicates_and_late_suffixes():
    assert aho_links([]) == ([0], [0], [])
    assert aho_links(["", ""]) == ([0], [0], [0, 0])
    assert aho_links([b"x"]) == ([0, 0], [0, 0], [1])
    assert aho_links(["aba"]) == ([0, 0, 1, 2], [0, 0, 0, 1], [3])
    assert aho_links(patterns=["aba", "ba", "b", "a", "aba", ""]) == (
        [0, 0, 1, 2, 0, 4], [0, 0, 4, 5, 0, 1], [3, 5, 4, 1, 3, 0]
    )


def test_hashable_symbols_and_single_pass_iterators():
    patterns = [
        [None, -1, (2, 3)], [None, 0], [None, -1, 1 << 90],
        [-1, (2, 3)], [(2, 3)], [], [None], [None, -1, (2, 3)],
    ]
    assert aho_links(iter(p) for p in patterns) == brute_links(patterns)
    words = ["あいう", "いう", "いあ", "うい", "いうえ", "あい"]
    assert aho_links(words) == brute_links(words)


def test_branching_at_root_and_below():
    words = [bytes([0, x, 255]) for x in range(256)]
    words += [bytes([x, 255]) for x in reversed(range(256))]
    assert aho_links(iter(words)) == brute_links(words)


def test_random_against_all_prefixes_and_search_automaton():
    rng = random.Random(20317)
    for sigma in (1, 2, 5, 256):
        for _ in range(125):
            words = [
                bytes(rng.randrange(sigma) for _ in range(rng.randrange(12)))
                for _ in range(rng.randrange(25))
            ]
            if words:
                words.extend(rng.choices(words, k=3))
            expected = brute_links(words)
            assert aho_links(words) == expected
            ac = AhoCorasick()
            for word in words:
                ac.add(word)
            ac.build()
            assert ([0] + ac.parent[1:], ac.failure, ac.pattern_nodes) == expected


def test_deep_chain_with_branch_and_long_fallback():
    n = 100000
    word = b"a" * n
    parent, failure, terminal = aho_links([word, word[:n // 2] + b"b", b"b", word + b"b"])
    assert terminal == [n, n + 1, n + 2, n + 3]
    assert parent == [0, *range(n), n // 2, 0, n]
    assert failure == [0, *range(n), n + 2, 0, n + 1]
