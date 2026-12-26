from collections import Counter
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))

from library_codex.string.Trie import Trie


def test_trie_operations():
    for trie in (Trie(), Trie("abc")):
        root = trie.add("", 10, 2)
        ab = trie.add("ab", 11, 3)
        abc = trie.add("abc", 12)
        assert root == 0
        assert trie.word_count == 6
        assert trie.ids(root) == [10]
        assert trie.ids(ab) == [11]
        assert trie.ids(abc) == [12]
        assert list(trie.iter_prefixes("abc")) == [
            (0, root), (2, ab), (3, abc)
        ]
        assert trie.longest_prefix("abca") == (3, abc)
        assert Counter(dict(trie.words())) == Counter({(): 2, ("a", "b"): 3, ("a", "b", "c"): 1})
        assert trie.erase("ab", 2)
        assert trie.count("ab") == 1
        assert trie.prefix_count("a") == 2
        assert not trie.erase("ab", 2)
        assert not trie.erase("ac")


if __name__ == "__main__":
    test_trie_operations()
