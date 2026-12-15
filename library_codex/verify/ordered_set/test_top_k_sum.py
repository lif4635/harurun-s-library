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


def check(solver, values):
    ordered = sorted(values, reverse=solver.largest)
    selected = ordered[:solver.k]
    assert solver.sum() == sum(selected)
    assert solver.selected.tolist() == sorted(selected)
    assert solver.rest.tolist() == sorted(ordered[solver.k:])
    assert solver.selected_count == dict(Counter(selected))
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
    checks = "\nassert (first, second, third, short) == (16, 11, 11, 2)\nassert window_sums == [9, 6, 12]\n"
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
    assert "順位ではない" in cls["constructorArguments"]
    methods = {item["name"]: item for item in cls["methods"]}
    assert methods["discard"]["returnFormat"] == "None"
    assert "存在する" in methods["discard"]["argumentDetails"][0]["description"]
    assert "何もしない動作を保証しない" in methods["discard"]["returnDescription"]
    assert "負数も含める" in methods["sum"]["returnDescription"]
    assert all(method["complexity"] for method in methods.values())
    assert "最悪" in methods["add"]["complexity"]


@pytest.mark.parametrize("variant", ["clear", "compact"])
@pytest.mark.parametrize("largest", [False, True])
def test_dictionary_compaction_candidates(variant, largest):
    from library_codex.benchmarks.compare_topk_compaction import SOURCE, HEAP, load_source, source_for

    root = Path(__file__).resolve().parents[3]
    source = (root / SOURCE).read_text(encoding="utf-8")
    heap = (root / HEAP).read_text(encoding="utf-8")
    cls = load_source(source_for(source, variant), heap)
    solver = cls(128, largest)
    values = list(range(512))
    for value in values:
        solver.add(value)
    check(solver, values)
    rng = random.Random(121603)
    rng.shuffle(values)
    while values:
        solver.discard(values.pop())
        check(solver, values)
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
        check(solver, values)
