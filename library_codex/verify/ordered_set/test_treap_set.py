import bisect
import gc
import random
import weakref
from pathlib import Path
import subprocess
import sys

import pytest

from library_codex.ordered_set.TreapSet import TreapSet


def check_storage(tree):
    active = set()
    stack = [(tree.root, -1)] if tree.root >= 0 else []
    while stack:
        node, parent = stack.pop()
        assert node not in active
        active.add(node)
        assert tree.parent[node] == parent
        size = 1
        for child, less in [(tree.left[node], True), (tree.right[node], False)]:
            if child >= 0:
                assert (tree.key[child] < tree.key[node]) == less
                assert tree.priority[node] <= tree.priority[child]
                size += tree.size[child]
                stack.append((child, node))
        assert tree.size[node] == size
    free = set()
    node = tree._free
    while node >= 0:
        assert node not in active and node not in free
        free.add(node)
        assert tree.left[node] == tree.right[node] == -1
        assert tree.size[node] == 0
        node = tree.parent[node]
    assert active | free == set(range(len(tree.key)))
    assert len(active) == len(tree)


def test_random_order_statistics():
    rng = random.Random(391720)
    solver = TreapSet()
    values = []
    peak = 0
    for step in range(50000):
        value = rng.randrange(-1000, 1001)
        if rng.randrange(2):
            index = bisect.bisect_left(values, value)
            expected = index == len(values) or values[index] != value
            assert solver.add(value) == expected
            if expected:
                values.insert(index, value)
        else:
            index = bisect.bisect_left(values, value)
            expected = index < len(values) and values[index] == value
            assert solver.discard(value) == expected
            if expected:
                values.pop(index)
        query = rng.randrange(-1100, 1101)
        left = bisect.bisect_left(values, query)
        right = bisect.bisect_right(values, query)
        assert solver.bisect_left(query) == left
        assert solver.bisect_right(query) == right
        assert solver.ge(query) == (values[left] if left < len(values) else None)
        assert solver.gt(query) == (values[right] if right < len(values) else None)
        assert solver.le(query) == (values[right - 1] if right else None)
        assert solver.lt(query) == (values[left - 1] if left else None)
        if values:
            assert solver.min() == values[0]
            assert solver.max() == values[-1]
            index = rng.randrange(len(values))
            assert solver.kth(index) == values[index]
        assert list(solver) == values
        peak = max(peak, len(values))
        assert len(solver.key) == peak
        if step % 1000 == 0:
            check_storage(solver)
    check_storage(solver)


def test_empty_reuse_and_duplicate_keys():
    tree = TreapSet()
    for key in range(10000):
        assert tree.add(key)
        assert not tree.add(key)
        assert not tree.discard(key + 1)
        assert tree.discard(key)
        assert not tree.discard(key)
        assert len(tree) == 0
        assert len(tree.key) == 1
    check_storage(tree)
    for index in (-1, 0, 1):
        with pytest.raises(IndexError):
            tree.kth(index)
    for method in (tree.min, tree.max):
        with pytest.raises(IndexError):
            method()


def test_grow_shrink_and_comparable_keys():
    for values in ([str(i) for i in range(80)], [(i, -i) for i in range(80)]):
        tree = TreapSet(values)
        for cycle in range(4):
            for key in values[::2] + values[1::2]:
                assert tree.discard(key)
                check_storage(tree)
            for key in reversed(values):
                assert tree.add(key)
                check_storage(tree)
            assert tree.tolist() == sorted(values)
            assert str(tree) == str(sorted(values))
            assert repr(tree) == "TreapSet(%r)" % sorted(values)
            assert len(tree.key) == len(values)


def test_discard_releases_key_reference():
    class Key:
        pass

    key = Key()
    reference = weakref.ref(key)
    tree = TreapSet([key])
    assert tree.discard(key)
    del key
    gc.collect()
    gc.collect()
    assert reference() is None
    check_storage(tree)


def test_standalone_reuse(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    code, _ = build_standalone_code(root / "ordered_set/TreapSet.py", root)
    assert "from library_codex" not in code
    code += "\ntree = TreapSet()\nfor i in range(1000):\n    tree.add(i)\n    tree.discard(i)\nassert len(tree.key) == 1\nassert list(tree) == []\n"
    script = tmp_path / "standalone.py"
    script.write_text(code, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_ordered_map_uses_recycled_nodes():
    from library_codex.ordered_set.OrderedMap import OrderedMap

    tree = OrderedMap(default_factory=int)
    for key in range(1000):
        tree[key] += 2
        assert tree.kth_element(0) == (key, 2)
        assert tree.erase(key)
    assert len(tree.keys.key) == 1
    assert list(tree.items()) == []
