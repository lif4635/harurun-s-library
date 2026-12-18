from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.ordered_set.TopKSum import TopKSum


def check(solver, values, *, historical=False):
    ordered = sorted(values, reverse=solver.largest)
    selected = ordered[:solver.k]
    assert solver.sum() == sum(selected)
    assert solver.selected.tolist() == sorted(selected)
    assert solver.rest.tolist() == sorted(ordered[solver.k:])
    if historical:
        assert solver.selected_count == dict(Counter(selected))
    else:
        assert solver.kth() == (ordered[solver.k - 1] if 0 < solver.k <= len(ordered) else None)
    for heap in (solver.selected, solver.rest):
        assert len(heap.heap) <= 9 * len(heap) + 64
        assert len(heap.erased) <= 8 * len(heap) + 64


def test_random_multiset():
    rng = random.Random(671904)
    for largest in (False, True):
        for k in range(10):
            solver = TopKSum(k, largest)
            values = []
            for step in range(10000):
                if values and rng.randrange(3) == 0:
                    value = rng.choice(values)
                    values.remove(value)
                    assert solver.discard(value) is None
                else:
                    value = rng.randrange(-30, 31)
                    values.append(value)
                    assert solver.add(value) is None
                assert solver.sum() == sum(sorted(values, reverse=largest)[:k])
                if step % 251 == 0:
                    check(solver, values)


@pytest.mark.parametrize("largest", [False, True])
@pytest.mark.parametrize("k", [0, 1, 2, 20])
def test_empty_duplicates_negatives_and_refill(k, largest):
    solver = TopKSum(k, largest)
    check(solver, [])
    assert type(solver.sum()) is int
    for _ in range(3):
        values = [-5, -5, -2, Fraction(1, 3), Fraction(1, 3)]
        for value in values:
            solver.add(value)
        check(solver, values)
        while values:
            solver.discard(values.pop(0))
            check(solver, values)


@pytest.mark.parametrize("largest", [False, True])
def test_set_k_across_ties(largest):
    solver = TopKSum(0, largest)
    assert solver.set_k(3) is None
    check(solver, [])
    tie = Fraction(2, 3)
    values = [-5, tie, tie, tie, tie, 8]
    for value in values:
        solver.add(value)
    for k in (3, 1, 6, 0, 10**18, 2, 3):
        assert solver.set_k(k) is None
        assert solver.k == k
        check(solver, values)
    with pytest.raises(ValueError):
        solver.set_k(-1)
    assert solver.k == 3
    check(solver, values)
    for _ in range(4):
        solver.discard(tie)
        values.remove(tie)
        check(solver, values)


@pytest.mark.parametrize("largest", [False, True])
def test_random_variable_k(largest):
    rng = random.Random(17731)
    solver = TopKSum(0, largest)
    values = []
    k = 0
    for _ in range(3000):
        op = rng.randrange(3)
        if op == 0:
            k = rng.randrange(len(values) + 4)
            assert solver.set_k(k) is None
        elif values and (op == 1 or len(values) >= 80):
            solver.discard(values.pop(rng.randrange(len(values))))
        else:
            values.append(rng.randrange(-8, 9))
            solver.add(values[-1])
        assert solver.k == k
        check(solver, values)


@pytest.mark.parametrize("largest", [False, True])
def test_unhashable_values(largest):
    class Value(int):
        __hash__ = None

    solver = TopKSum(2, largest)
    for value in (1, 5, 5, 8):
        solver.add(Value(value))
    solver.discard(Value(5))
    assert solver.kth() == 5
    assert solver.sum() == (13 if largest else 6)
    solver.set_k(3)
    assert solver.sum() == 14
    assert solver.kth() == (1 if largest else 8)


@pytest.mark.parametrize("largest", [False, True])
def test_fixed_window_and_compaction(largest):
    solver = TopKSum(8, largest)
    values = []
    for i in range(12000):
        value = (i * 37) % 101 - 50
        solver.add(value)
        values.append(value)
        if len(values) > 16:
            solver.discard(values.pop(0))
        check(solver, values)


def test_article_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/ordered_set/TopKSum.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert ".set_k(" in examples and ".kth(" in examples
    checks = """
assert (first, second, third, short) == (16, 11, 11, 2)
assert (cutoff, single, missing) == (8, 8, None)
assert window_sums == [9, 6, 12]
"""
    exec(examples + checks, {})
    source, dependencies = build_standalone_code(root / "ordered_set/TopKSum.py", root)
    assert len(dependencies) == 1
    assert "from library_codex" not in source
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "topk.py"
    script.write_text(source + "\n" + examples + checks, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_catalog_contracts():
    root = Path(__file__).resolve().parents[2]
    catalog = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in catalog["modules"] if item["modulePath"] == "library_codex.ordered_set.TopKSum")
    cls = module["classes"][0]
    assert "O(1)" in cls["constructorComplexity"]
    assert "個数" in cls["constructorArguments"]
    methods = {item["name"]: item for item in cls["methods"]}
    assert methods["discard"]["returnFormat"] == "None"
    assert "存在する" in methods["discard"]["argumentDetails"][0]["description"]
    assert "何もしない動作を保証しない" in methods["discard"]["returnDescription"]
    assert "負数も含める" in methods["sum"]["returnDescription"]
    assert methods["set_k"]["returnFormat"] == "None"
    assert "None" in methods["kth"]["returnDescription"]
    assert "O(1)" in methods["kth"]["complexity"]
    assert all(method["complexity"] for method in methods.values())
    assert "最悪" in methods["add"]["complexity"]


@pytest.mark.parametrize("variant", ["clear", "compact"])
@pytest.mark.parametrize("largest", [False, True])
def test_dictionary_compaction_candidates(variant, largest):
    from library_codex.benchmarks.compare_topk_compaction import load_source

    root = Path(__file__).resolve().parents[3]
    archive = root / "verify/library_checker/benchmarks/comparisons/topk-compaction.json"
    data = json.loads(archive.read_text(encoding="utf-8"))
    cls = load_source(data["sources"][variant], data["heapSource"])
    solver = cls(128, largest)
    values = list(range(512))
    for value in values:
        solver.add(value)
    check(solver, values, historical=True)
    rng = random.Random(121603)
    rng.shuffle(values)
    while values:
        solver.discard(values.pop())
        check(solver, values, historical=True)
        if variant == "compact":
            assert solver._deleted <= len(solver.selected_count) + 64
    for step in range(3000):
        if values and (len(values) > 300 or rng.randrange(2)):
            value = rng.choice(values)
            solver.discard(value)
            values.remove(value)
        else:
            value = rng.randrange(-50, 51)
            solver.add(value)
            values.append(value)
        check(solver, values, historical=True)
