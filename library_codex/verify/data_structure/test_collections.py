import random

from library_codex.ordered_set.PersistentBinaryTrie import PersistentBinaryTrie


def test_persistent_binary_trie_branched_versions():
    rng = random.Random(520183)
    bit_length = 10
    solver = PersistentBinaryTrie(bit_length)
    versions = [[]]
    for _ in range(10000):
        base = rng.randrange(len(versions))
        values = versions[base].copy()
        if values and rng.randrange(3) == 0:
            value = rng.choice(values)
            version = solver.discard(value, base)
            values.remove(value)
        else:
            value = rng.randrange(1 << bit_length)
            version = solver.add(value, base)
            values.append(value)
        values.sort()
        versions.append(values)
        assert version == len(versions) - 1
        for _ in range(3):
            index = rng.randrange(len(versions))
            if versions[index]:
                kth = rng.randrange(len(versions[index]))
                assert solver.kth(kth, index) == versions[index][kth]
                xor = rng.randrange(1 << bit_length)
                assert solver.xor_min(xor, index) == min(
                    value ^ xor for value in versions[index]
                )
