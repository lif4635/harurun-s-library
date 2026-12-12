import bisect
import json
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.ordered_set.OrderedMap import OrderedMap


ROOT = Path(__file__).resolve().parents[2]


def test_random_updates_against_dict_and_sorted_keys():
    rng = random.Random(111)
    ordered = OrderedMap(default_factory=int)
    expected = {}
    for step in range(20000):
        key = rng.randrange(-500, 500)
        operation = rng.randrange(4)
        if operation == 0:
            value = rng.randrange(100000)
            ordered[key] = value
            expected[key] = value
        elif operation == 1:
            assert ordered.erase(key) == (key in expected)
            expected.pop(key, None)
        elif operation == 2:
            ordered[key] += 1
            expected[key] = expected.get(key, 0) + 1
        else:
            assert ordered.get(key) == expected.get(key)
        keys = sorted(expected)
        assert len(ordered) == len(keys)
        assert ordered.lower_bound(key) == bisect.bisect_left(keys, key)
        assert ordered.upper_bound(key) == bisect.bisect_right(keys, key)
        assert ordered.find(key) == ((key, expected[key]) if key in expected else None)
        assert ordered.count(key) == int(key in expected)
        assert (key in ordered) == (key in expected)
        if keys:
            index = rng.randrange(len(keys))
            assert ordered.kth_element(index) == (keys[index], expected[keys[index]])
        if step % 100 == 0:
            assert list(ordered.items()) == sorted(expected.items())


def test_factory_failure_leaves_no_partial_key():
    calls = []

    def fail():
        calls.append(1)
        raise ValueError("factory failure")

    tree = OrderedMap([(2, 20), (7, 70)], default_factory=fail)
    for key in (1, 4, 9, 4):
        before = tree.keys.state
        with pytest.raises(ValueError, match="factory failure"):
            tree[key]
        assert tree.keys.state == before
        assert list(tree) == [2, 7]
        assert list(tree.items()) == [(2, 20), (7, 70)]
        assert len(tree) == 2 and key not in tree
        assert tree.find(key) is None and not tree.erase(key)
    assert len(calls) == 4
    assert tree[2] == 20 and len(calls) == 4
    tree.default_factory = int
    assert tree[4] == 0
    assert tree.kth_element(1) == (4, 0)


def test_default_none_mutable_factory_and_read_only_lookups():
    tree = OrderedMap()
    marker = object()
    assert tree.get(1, marker) is marker
    assert tree.find(1) is None and len(tree) == 0
    assert tree[1] is None
    assert tree.find(1) == (1, None) and tree.count(1) == 1
    assert tree.erase(1) and not tree.erase(1)
    buckets = OrderedMap(default_factory=list)
    buckets[3].append("a")
    assert buckets[3] is not buckets[5]
    assert list(buckets.items()) == [(3, ["a"]), (5, [])]
    assert buckets.find(3)[1] is buckets[3]


def test_duplicate_generator_input_and_boundaries():
    tree = OrderedMap((key, value) for key, value in [(7, 70), (2, 20), (5, 50), (2, 21)])
    assert list(tree.items()) == [(2, 21), (5, 50), (7, 70)]
    for key in range(-1, 11):
        assert tree.lower_bound(key) == bisect.bisect_left([2, 5, 7], key)
        assert tree.upper_bound(key) == bisect.bisect_right([2, 5, 7], key)
    for index in (-1, 3, 10):
        with pytest.raises(IndexError):
            tree.kth_element(index)
    empty = OrderedMap()
    assert empty.lower_bound(4) == empty.upper_bound(4) == 0
    assert list(empty.items()) == []
    with pytest.raises(IndexError):
        empty.kth_element(0)


def test_tuple_keys_shallow_values_and_debug_output():
    first, second = [1], [2]
    tree = OrderedMap([((2, 0), second), ((1, 0), first)])
    assert list(tree) == [(1, 0), (2, 0)]
    assert tree.kth_element(0)[1] is first
    items = list(tree.items())
    items.clear()
    assert str(tree) == "{(1, 0): [1], (2, 0): [2]}"
    assert repr(tree) == "OrderedMap({(1, 0): [1], (2, 0): [2]})"
    assert len(tree) == 2 and tree[(2, 0)] is second


def test_article_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    article = (ROOT / "docs/articles/ordered_set/OrderedMap.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    expected = {"ordered": [(2, 21), (5, 50), (7, 70)], "found": (5, 50), "missing": None,
                "left": 1, "right": 2, "second": (5, 50), "fallback": -1,
                "unchanged": [2, 5, 7], "removed": True, "remaining": [(2, 21), (5, 55)],
                "created": 0, "count_items": [(3, 0), (8, 2)]}
    namespace = {}
    exec(examples, namespace)
    assert all(namespace[name] == value for name, value in expected.items())
    source, _ = build_standalone_code(ROOT / "ordered_set/OrderedMap.py", ROOT)
    assert "from library_codex" not in source
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    checks = "\n".join(f"assert {name} == {value!r}" for name, value in expected.items())
    failure = "\nm = OrderedMap(default_factory=lambda: 1 / 0)\ntry:\n    m[9]\nexcept ZeroDivisionError:\n    pass\nassert list(m.items()) == [] and len(m) == 0\n"
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + examples + "\n" + checks + failure, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_catalog_return_formats_and_complexities():
    catalog = json.loads((ROOT / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(row for row in catalog["modules"] if row["modulePath"] == "library_codex.ordered_set.OrderedMap")
    cls = module["classes"][0]
    assert "M log(N+2)" in cls["constructorComplexity"]
    assert "default_factory" in cls["constructorArguments"]
    methods = {row["name"]: row for row in cls["methods"]}
    assert all(row["complexity"] and row["complexity"] != "—" for row in methods.values())
    assert methods["find"]["returnFormat"] == "tuple[object, object] | None"
    assert methods["items"]["returnFormat"] == "iterator[tuple[object, object]]"
    for name in ("find", "kth_element"):
        assert [part["name"] for part in methods[name]["returnParts"]] == ["key", "value"]
    assert "例外" in methods["__getitem__"]["returnDescription"]
    assert "以下" in methods["upper_bound"]["description"]
