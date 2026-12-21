from collections import deque
import random

from library_codex.ordered_set.PersistentBinaryTrie import PersistentBinaryTrie
from library_codex.sequence_structure.PersistentQueue import PersistentQueue


def test_persistent_queue_branched_versions():
    rng = random.Random(240719)
    solver = PersistentQueue()
    versions = [deque()]
    for _ in range(20000):
        base = rng.randrange(len(versions))
        current = versions[base].copy()
        if current and rng.randrange(3) == 0:
            version = solver.popleft(base)
            current.popleft()
        else:
            value = rng.randrange(1000)
            version = solver.append(value, base)
            current.append(value)
        versions.append(current)
        assert version == len(versions) - 1
        for _ in range(3):
            index = rng.randrange(len(versions))
            if versions[index]:
                assert solver.front(index) == versions[index][0]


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
