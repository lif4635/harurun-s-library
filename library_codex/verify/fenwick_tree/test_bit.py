import bisect
import inspect
import random
import runpy
from pathlib import Path

import pytest

from library_codex.fenwick_tree.BIT import BIT


ROOT = Path(__file__).resolve().parents[3]
Original = runpy.run_path(str(ROOT / "library/SegTree/BIT.py"))["BIT"]


def test_existing_call_signatures():
    for name in ("__init__", "build", "add", "sum0", "sum", "get", "bisect_left", "bisect_right"):
        assert list(inspect.signature(getattr(BIT, name)).parameters) == list(
            inspect.signature(getattr(Original, name)).parameters
        )
    bit = BIT(n=3)
    bit.build(arr=[2, 0, 3])
    bit.add(p=1, x=1)
    assert bit.sum0(r=2) == 3
    assert bit.sum(l=1, r=3) == 4
    assert bit.get(p=1) == 1
    assert bit.bisect_left(w=3) == 2
    assert bit.bisect_right(w=3) == 2
    assert not hasattr(bit, "lower_bound")
    assert not hasattr(bit, "prefix_sum")


def test_random_updates_build_search_and_debug():
    rng = random.Random(84201)
    for n in range(81):
        values = [rng.randrange(7) for _ in range(n)]
        old, new = Original(n), BIT(n)
        old.build(values)
        new.build(values)
        for turn in range(40):
            if n:
                p = rng.randrange(n)
                x = rng.randrange(-values[p], 8)
                values[p] += x
                old.add(p, x)
                new.add(p, x)
            prefix = [0]
            for x in values:
                prefix.append(prefix[-1] + x)
            for w in (-2, 0, 1, prefix[-1], prefix[-1] + 1, rng.randrange(prefix[-1] + 2)):
                assert new.bisect_left(w) == old.bisect_left(w) == bisect.bisect_left(prefix, w)
                if w >= 0:
                    assert new.bisect_right(w) == old.bisect_right(w) == bisect.bisect_right(prefix, w) - 1
            l = rng.randrange(n + 1)
            r = rng.randrange(l, n + 1)
            assert new.sum0(r) == old.sum0(r) == prefix[r]
            assert new.sum(l, r) == old.sum(l, r) == sum(values[l:r])
            assert new.data == old.data
            assert new.tolist() == values
            assert str(new) == str(values)
            assert repr(new) == "BIT(%r)" % values
            if turn == 20:
                values = [rng.randrange(7) for _ in range(n)]
                old.build(values)
                new.build(values)


def test_signed_values_and_rebuild_validation():
    bit = BIT([2, -7, 4])
    bit.set(0, -3)
    assert bit.sum0(3) == -6
    assert bit.tolist() == [-3, -7, 4]
    before = bit.tolist()
    with pytest.raises(ValueError):
        bit.build([1, 2])
    assert bit.tolist() == before
    with pytest.raises(ValueError):
        bit.bisect_right(-1)
    with pytest.raises(ValueError):
        BIT(-1)
    empty = BIT(0)
    assert empty.sum0(0) == empty.sum(0, 0) == 0
    assert empty.bisect_left(1) == 1
    assert empty.bisect_right(1) == 0
