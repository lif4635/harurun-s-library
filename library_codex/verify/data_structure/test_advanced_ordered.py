import bisect
import random

from library_codex.ordered_set.PersistentRBSTSet import PersistentRBSTSet


def test_persistent_rbst_set_branching_versions():
    rng = random.Random(112)
    tree = PersistentRBSTSet()
    versions = [set()]
    for _ in range(10000):
        base = rng.randrange(len(versions))
        key = rng.randrange(500)
        expected = versions[base].copy()
        if rng.randrange(2):
            version = tree.insert(key, base)
            expected.add(key)
        else:
            version = tree.erase(key, base)
            expected.discard(key)
        versions.append(expected)
        assert version == len(versions) - 1
        keys = sorted(expected)
        assert tree.to_list(version) == keys
        assert tree.contains(key, version) == (key in expected)
        assert tree.lower_bound(key, version) == bisect.bisect_left(keys, key)
        assert tree.upper_bound(key, version) == bisect.bisect_right(keys, key)
        if keys:
            index = rng.randrange(len(keys))
            assert tree.kth(index, version) == keys[index]
