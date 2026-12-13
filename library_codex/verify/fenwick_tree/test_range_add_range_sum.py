from fractions import Fraction
import itertools
import json
from pathlib import Path
import random
import re
import subprocess
import sys

from library_codex.fenwick_tree.BIT import BIT
from library_codex.fenwick_tree.RangeAddRangeSum import RangeAddRangeSum


def check_values(tree, values):
    assert len(tree) == len(values)
    assert tree.tolist() == values
    assert str(tree) == str(values)
    assert repr(tree) == "RangeAddRangeSum(%r)" % values
    for right in range(len(values) + 1):
        assert tree.prefix_sum(right) == sum(values[:right])
        for left in range(right + 1):
            assert tree.sum(left, right) == sum(values[left:right])
    assert [tree.get(i) for i in range(len(values))] == values


def test_linear_build_matches_point_update_layout():
    for n in range(6):
        for items in itertools.product((-2, 0, 3), repeat=n):
            tree = RangeAddRangeSum(items)
            first, second = BIT(n + 1), BIT(n + 1)
            previous = 0
            for index, value in enumerate(items):
                delta = value - previous
                first.add(index, delta)
                second.add(index, delta * index)
                previous = value
            assert tree.first.data == first.data
            assert tree.second.data == second.data
            check_values(tree, list(items))


def test_random_range_updates_against_list():
    rng = random.Random(820413)
    values = [0] * 80
    tree = RangeAddRangeSum(values)
    for step in range(5000):
        left = rng.randrange(81)
        right = rng.randrange(left, 81)
        if rng.randrange(2):
            delta = rng.randrange(-50, 51)
            assert tree.add(left, right, delta) is None
            for index in range(left, right):
                values[index] += delta
        else:
            assert tree.sum(left, right) == sum(values[left:right])
        if step % 100 == 0:
            assert tree.tolist() == values
    check_values(tree, values)


def test_empty_single_boundary_and_input_copy():
    for arg in (0, [], iter([])):
        tree = RangeAddRangeSum(arg)
        tree.add(0, 0, 3)
        check_values(tree, [])
    for n in (1, 2, 3, 4, 7, 8, 9, 15, 16, 17):
        tree = RangeAddRangeSum(n)
        tree.add(0, n, 5)
        tree.add(n - 1, n, -7)
        tree.add(n, n, 100)
        expected = [5] * n
        expected[-1] -= 7
        check_values(tree, expected)
    values = [2, -4, 8]
    tree = RangeAddRangeSum(iter(values))
    values[0] = 99
    result = tree.tolist()
    result[1] = 99
    check_values(tree, [2, -4, 8])


def test_exact_numbers_and_debug_preserve_state():
    values = [Fraction(1, 3), Fraction(-5, 7), Fraction(2, 3)]
    tree = RangeAddRangeSum(values)
    tree.add(1, 3, Fraction(1, 2))
    values[1] += Fraction(1, 2)
    values[2] += Fraction(1, 2)
    before = tree.first.data[:], tree.second.data[:]
    check_values(tree, values)
    assert before == (tree.first.data, tree.second.data)
    tree.add(0, 3, 10**40)
    check_values(tree, [value + 10**40 for value in values])


def test_constructor_does_not_call_point_add(monkeypatch):
    def fail(*args):
        raise AssertionError("linear construction needs no point updates")

    monkeypatch.setattr(BIT, "add", fail)
    check_values(RangeAddRangeSum(range(20)), list(range(20)))


def test_article_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/fenwick_tree/RangeAddRangeSum.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    namespace = {}
    exec(examples, namespace)
    for key, value in {"current": [2, 3, 8, 5], "middle": 11, "prefix": 13, "last": 5, "empty": 0}.items():
        assert namespace[key] == value
    source, _ = build_standalone_code(root / "fenwick_tree/RangeAddRangeSum.py", root)
    assert "from library_codex" not in source
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + examples + "\nassert current == [2, 3, 8, 5]\nassert middle == 11\nassert prefix == 13\nassert last == 5\nassert empty == 0\n", encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_catalog_describes_values_and_complexities():
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in data["modules"] if item["modulePath"] == "library_codex.fenwick_tree.RangeAddRangeSum")
    cls = module["classes"][0]
    assert "O(N)" in cls["constructorComplexity"]
    methods = {item["name"]: item for item in cls["methods"]}
    assert methods["add"]["returnFormat"] == "None"
    assert methods["get"]["returnFormat"] == "number"
    assert "左端を含み、右端を含まない" in methods["sum"]["returnDescription"]
    assert methods["tolist"]["complexity"].startswith("O(N)")
    assert methods["__len__"]["complexity"] == "O(1)"
