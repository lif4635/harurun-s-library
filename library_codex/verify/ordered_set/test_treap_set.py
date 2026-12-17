import bisect
import gc
import itertools
import random
import re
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


def test_bulk_structure_matches_sequential_insertion():
    rng = random.Random(123485)
    for reverse in (False, True):
        for n in (0, 1, 2, 50, 4096):
            values = sorted((rng.randrange(n) for _ in range(n)), reverse=reverse)
            for suffix in ([], [0, n + 1, -2, 1, n + 1]):
                seq = values + suffix
                tree = TreapSet(iter(seq))
                reference = TreapSet()
                for key in seq:
                    reference.add(key)
                check_storage(tree)
                assert tree.tolist() == sorted(set(seq))
                for attr in TreapSet.__slots__:
                    assert getattr(tree, attr) == getattr(reference, attr)
                assert tree.add(-7) and tree.discard(-7)
                tree.compact()
                check_storage(tree)


def test_bulk_monotone_priorities_and_ties():
    class Chain(TreapSet):
        def _random(self):
            return 1

    for values in (range(10000), range(9999, -1, -1)):
        tree = Chain(values)
        assert tree.root == 0
        assert tree.kth(5000) == 5000
        check_storage(tree)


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


@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.parametrize("index", [0, 3, 7])
def test_discard_single_child_without_rotation(reverse, index):
    class ChainTreap(TreapSet):
        def _random(self):
            self.state += 1
            return self.state

        def _rotate(self, node):
            raise AssertionError("a single child needs no rotation")

    keys = list(range(8))
    if reverse:
        keys.reverse()
    tree = ChainTreap(keys)
    removed = tree._find(keys[index])
    assert tree.discard(keys[index])
    assert tree.tolist() == sorted(set(keys) - {keys[index]})
    check_storage(tree)
    assert tree.add(20)
    assert tree._find(20) == removed
    check_storage(tree)


def test_discard_all_small_orders():
    for insertion in itertools.permutations(range(5)):
        for deletion in itertools.permutations(range(5)):
            tree = TreapSet(insertion)
            expected = set(insertion)
            state = tree.state
            for key in deletion:
                assert tree.discard(key)
                assert not tree.discard(key)
                expected.remove(key)
                assert tree.tolist() == sorted(expected)
                assert tree.state == state
                check_storage(tree)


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


def compact_and_check(tree):
    def shape():
        def key(i):
            return None if i < 0 else id(tree.key[i])

        return {key(i): (key(tree.left[i]), key(tree.right[i]), tree.priority[i], tree.size[i])
                for i in range(len(tree.key)) if tree.size[i]}

    state = tree.state
    before = shape()
    assert tree.compact() is None
    assert tree.state == state
    assert shape() == before
    assert tree._free == -1
    assert all(len(a) == len(tree) for a in (tree.key, tree.size, tree.priority, tree.parent, tree.left, tree.right))
    check_storage(tree)


def test_compact_random_fragmentation_and_reuse():
    rng = random.Random(121619)
    tree = TreapSet()
    values = set()
    for step in range(5000):
        key = rng.randrange(-200, 201)
        if rng.randrange(2):
            assert tree.add(key) == (key not in values)
            values.add(key)
        else:
            assert tree.discard(key) == (key in values)
            values.discard(key)
        if step % 47 == 0:
            compact_and_check(tree)
            ordered = sorted(values)
            assert tree.tolist() == ordered
            assert [tree.kth(i) for i in range(len(tree))] == ordered
            assert tree.bisect_left(key) == bisect.bisect_left(ordered, key)
            assert tree.ge(key) == next((x for x in ordered if x >= key), None)


def test_compact_empty_singleton_identity_and_noop():
    tree = TreapSet()
    compact_and_check(tree)
    keys = [[i] for i in range(200)]
    for key in keys:
        tree.add(key)
    array = tree.key
    compact_and_check(tree)
    assert tree.key is array
    for key in keys[:-1]:
        tree.discard(key)
    compact_and_check(tree)
    assert tree.kth(0) is keys[-1]
    assert tree.discard(keys[-1])
    compact_and_check(tree)
    assert tree.root == -1
    assert tree.add(keys[0])
    assert tree.tolist() == [[0]]


def test_compact_deep_tree_without_reinsertion():
    class Chain(TreapSet):
        def _random(self):
            self.state -= 1
            return self.state

    tree = Chain(range(5000))
    tree.discard(2500)
    compact_and_check(tree)
    assert tree.kth(2500) == 2501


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
    code += "tree.compact()\nassert tree.key == []\nassert tree.add(4) and tree.kth(0) == 4\n"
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


def test_boundaries_defaults_and_generator_input():
    sentinel = object()
    tree = TreapSet(value for value in [7, 2, 7, 5])
    assert tree.tolist() == [2, 5, 7]
    for key in range(0, 10):
        lower = [value for value in tree if value < key]
        upper = [value for value in tree if value > key]
        assert tree.lt(key, sentinel) == (lower[-1] if lower else sentinel)
        assert tree.gt(key, sentinel) == (upper[0] if upper else sentinel)
        assert tree.le(key, sentinel) == (key if key in tree else tree.lt(key, sentinel))
        assert tree.ge(key, sentinel) == (key if key in tree else tree.gt(key, sentinel))
        assert tree.bisect_left(key) == len(lower)
        assert tree.bisect_right(key) == len(tree) - len(upper)
    for index in (-1, len(tree)):
        with pytest.raises(IndexError):
            tree.kth(index)
    with pytest.raises(TypeError):
        TreapSet(10)
    empty = TreapSet()
    for method in (empty.ge, empty.gt, empty.le, empty.lt):
        assert method(0) is None
        assert method(0, sentinel) is sentinel
    assert empty.bisect_left(0) == empty.bisect_right(0) == 0


def test_list_is_shallow_and_debug_does_not_change_state():
    first, second = [1], [2]
    tree = TreapSet([second, first, first])
    result = tree.tolist()
    assert result == [first, second]
    assert result[0] is first and result[1] is second
    result.clear()
    assert str(tree) == "[[1], [2]]"
    assert repr(tree) == "TreapSet([[1], [2]])"
    assert list(tree) == [first, second]
    assert tree.discard(first)
    assert tree.kth(0) is second


def test_neighbors_do_not_modify_tree_or_need_rank_queries():
    class DirectTreap(TreapSet):
        def bisect_left(self, key):
            raise AssertionError("rank search is unnecessary")

        def bisect_right(self, key):
            raise AssertionError("rank search is unnecessary")

        def kth(self, index):
            raise AssertionError("rank lookup is unnecessary")

    tree = DirectTreap([(-3, 1), (0, 2), (4, 3)])
    before = tuple(getattr(tree, name)[:] for name in ("key", "left", "right", "parent", "size", "priority"))
    assert tree.ge((0, 2)) == (0, 2)
    assert tree.gt((0, 2)) == (4, 3)
    assert tree.le((0, 2)) == (0, 2)
    assert tree.lt((0, 2)) == (-3, 1)
    assert before == tuple(getattr(tree, name) for name in ("key", "left", "right", "parent", "size", "priority"))


def test_article_example_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/ordered_set/TreapSet.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    namespace = {}
    exec(examples, namespace)
    expected = {
        "ordered": [2, 5, 7], "second": 5, "before": 1, "through": 2,
        "at_least": 5, "after": 7, "at_most": 5, "previous": 2,
        "missing": "なし", "added": True, "duplicate": False,
        "removed": True, "remaining": [2, 4, 5],
    }
    for key, value in expected.items():
        assert namespace[key] == value
    source, _ = build_standalone_code(root / "ordered_set/TreapSet.py", root)
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + examples + "\nassert remaining == [2, 4, 5]\nassert missing == 'なし'\n", encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_catalog_explains_ordered_set_contract():
    import json

    root = Path(__file__).resolve().parents[2]
    catalog = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in catalog["modules"] if item["modulePath"] == "library_codex.ordered_set.TreapSet")
    cls = module["classes"][0]
    assert "M log(N+2)" in cls["constructorComplexity"]
    assert "整数sizeではない" in cls["constructorArguments"]
    methods = {item["name"]: item for item in cls["methods"]}
    assert all(item["complexity"] and item["complexity"] != "—" for item in methods.values())
    assert methods["__len__"]["complexity"] == "O(1)"
    assert methods["compact"]["returnFormat"] == "None"
    assert "O(P" in methods["compact"]["complexity"]
    assert "小さい要素の個数" in methods["bisect_left"]["description"]
    assert "以下の要素の個数" in methods["bisect_right"]["description"]
    for name in ("ge", "gt", "le", "lt"):
        assert "default" in methods[name]["returnDescription"]
    for name in ("kth", "min", "max"):
        assert "IndexError" in methods[name]["returnDescription"]
    assert methods["__repr__"]["returnFormat"] == "str"
