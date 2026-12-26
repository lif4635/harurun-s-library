from collections import Counter
import random
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))

from library_codex.string.CompressedTrie import CompressedTrie
from library_codex.string.Trie import Trie


def test_trie_and_compressed_trie():
    rng = random.Random(0)
    for _ in range(3000):
        words = [
            "".join(rng.choice("abc") for _ in range(rng.randrange(15)))
            for _ in range(rng.randrange(50))
        ]
        expected = Counter(words)
        trie = Trie()
        dense = Trie("abc")
        compressed = CompressedTrie(words)
        for i, word in enumerate(words):
            trie.add(word, i)
            dense.add(word, i)
        candidates = words + [
            "".join(rng.choice("abcd") for _ in range(rng.randrange(15)))
            for _ in range(30)
        ]
        for word in candidates:
            assert trie.count(word) == expected[word]
            assert dense.count(word) == expected[word]
            assert compressed.count(word) == expected[word]
            for end in range(len(word) + 1):
                prefix = word[:end]
                count = sum(value for key, value in expected.items() if key.startswith(prefix))
                assert trie.prefix_count(prefix) == count
                assert dense.prefix_count(prefix) == count
                assert compressed.prefix_count(prefix) == count
        assert trie.word_count == dense.word_count == compressed.word_count == len(words)
        assert compressed.node_count <= 2 * len(expected) + 1


if __name__ == "__main__":
    test_trie_and_compressed_trie()
