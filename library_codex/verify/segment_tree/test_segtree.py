import inspect
import random
from pathlib import Path
from types import ModuleType

import pytest

from library_codex.segment_tree.SegTree import SegTree


def test_original_keyword_signatures():
    source = Path(__file__).resolve().parents[3] / "library/SegTree/SegTree.py"
    original = ModuleType("original_segtree")
    exec(compile(source.read_text(), str(source), "exec"), original.__dict__)
    for name in ("__init__", "get", "set", "add", "prod", "all_prod", "max_right", "min_left"):
        assert inspect.signature(getattr(SegTree, name)) == inspect.signature(getattr(original.SegTree, name))
    tree = SegTree(op=lambda a, b: a + b, e="", lst=["a", "b", "c"])
    tree.add(i=1, x="X")
    tree.set(i=2, x="Z")
    assert tree.get(i=1) == "Xb"
    assert tree.prod(l=0, r=3) == "aXbZ"
    assert tree.max_right(l=0, g=lambda s: "b" not in s) == 1
    assert tree.min_left(r=-1, g=lambda s: "b" not in s) == 2
    assert tree.e == ""
    assert not hasattr(tree, "query")


def test_random_noncommutative_updates_and_boundaries():
    rng = random.Random(791520)
    for n in (0, 1, 2, 3, 7, 8, 9, 31, 32, 33):
        values = [rng.choice(("a", "b", "c", "")) for _ in range(n)]
        tree = SegTree(lambda a, b: a + b, "", iter(values))
        for _ in range(200):
            if n and rng.randrange(2):
                i = rng.randrange(n)
                x = rng.choice(("a", "b", "c", ""))
                if rng.randrange(2):
                    tree.set(i=i, x=x)
                    values[i] = x
                else:
                    tree.add(i=i, x=x)
                    values[i] = x + values[i]
            l = rng.randrange(n + 1)
            r = rng.randrange(l, n + 1)
            assert tree.prod(l=l, r=r) == "".join(values[l:r])
            assert tree.all_prod() == "".join(values)
            g = lambda s: "ab" not in s
            end = l
            while end < n and g("".join(values[l:end + 1])):
                end += 1
            start = r
            while start and g("".join(values[start - 1:r])):
                start -= 1
            assert tree.max_right(l=l, g=g) == end
            assert tree.min_left(r=r, g=g) == start
        assert tree.tolist() == values
        assert str(tree) == str(values)
        assert repr(tree) == "SegTree(%r)" % values
        assert tree.all_prod() == "".join(values)


def test_empty_and_size_initialization():
    for n in (0, 1, 8, 9):
        tree = SegTree(op=lambda a, b: a + b, e=0, lst=n)
        assert tree.tolist() == [0] * n
        assert tree.prod(l=0, r=n) == 0
        assert tree.max_right(l=0, g=lambda value: value == 0) == n
        assert tree.min_left(r=-1, g=lambda value: value == 0) == 0
    with pytest.raises(ValueError):
        SegTree(lambda a, b: a + b, 0, -1)
