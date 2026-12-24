import bisect
import inspect
import random
import re
import runpy
import subprocess
import sys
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


def test_invalid_indices_do_not_touch_storage():
    class GuardedList(list):
        def __setitem__(self, index, value):
            pytest.fail(f"invalid update reached data[{index}]")

    for n in (0, 1, 8, 9):
        bit = BIT(n)
        bit.build(range(n))
        before = bit.data.copy()
        bit.data = GuardedList(bit.data)
        for p in (-1, -2, n, n + 1):
            with pytest.raises(IndexError):
                bit.add(p=p, x=5)
            with pytest.raises(IndexError):
                bit.get(p=p)
            with pytest.raises(IndexError):
                bit.set(index=p, value=42)
        for r in (-1, n + 1):
            with pytest.raises(IndexError):
                bit.sum0(r=r)
        for l, r in ((-1, 0), (0, -1), (n, n + 1), (n + 1, n + 1), (1, 0), (-1, -1)):
            with pytest.raises(IndexError):
                bit.sum(l=l, r=r)
        assert bit.data == before


def test_signed_updates_and_ranges_against_list():
    rng = random.Random(122402)
    for n in (1, 2, 3, 7, 8, 9, 15, 16, 17, 63, 64, 65, 256, 257):
        values = [rng.randrange(-1000, 1001) for _ in range(n)]
        bit = BIT(values)
        for turn in range(200):
            p = rng.choice((0, n - 1, rng.randrange(n)))
            x = rng.randrange(-1000, 1001)
            if turn % 2:
                bit.add(p=p, x=x)
                values[p] += x
            else:
                bit.set(index=p, value=x)
                values[p] = x
            l, r = sorted((rng.randrange(n + 1), rng.randrange(n + 1)))
            assert bit.get(p=p) == bit.sum(p, p + 1) == values[p]
            assert bit.sum0(r) == sum(values[:r])
            assert bit.sum(l, r) == sum(values[l:r])
            if turn % 25 == 0:
                assert bit.tolist() == values
                assert repr(bit) == f"BIT({values})"
                assert [bit.get(i) for i in range(n)] == values
        assert bit.sum(0, 0) == bit.sum(n, n) == 0
        assert bit.sum0(n) == bit.sum(0, n) == sum(values)


def test_article_and_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = ROOT / "library_codex"
    article = (root / "docs/articles/fenwick_tree/BIT.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert "BIT(" in examples
    exec(examples, {"BIT": BIT})
    bundle, _ = build_standalone_code(root / "fenwick_tree/BIT.py", root)
    assert "from library_codex" not in bundle
    path = tmp_path / "bit.py"
    path.write_text(bundle + "\n" + re.sub(r"(?m)^from library_codex.*$", "", examples), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(path)], cwd=tmp_path, check=True, timeout=30)
