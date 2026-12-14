from collections import deque
import json
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.sequence_structure.SWAGDeque import SWAGDeque


def test_random_noncommutative_deque():
    rng = random.Random(973102)
    solver = SWAGDeque(lambda first, second: first + second, "")
    expected = deque()
    for _ in range(20000):
        kind = rng.randrange(4) if expected else rng.randrange(2)
        value = chr(97 + rng.randrange(26))
        if kind == 0:
            solver.appendleft(value)
            expected.appendleft(value)
        elif kind == 1:
            solver.append(value)
            expected.append(value)
        elif kind == 2:
            assert solver.popleft() == expected.popleft()
        else:
            assert solver.pop() == expected.pop()
        assert solver.fold() == "".join(expected)
        assert len(solver) == len(expected)


def test_affine_composition_against_sequential_application():
    mod = 998244353

    def compose(left, right):
        a, b = left
        c, d = right
        return c * a % mod, (c * b + d) % mod

    solver = SWAGDeque(compose, (1, 0))
    expected = deque()
    rng = random.Random(121501)
    for _ in range(6000):
        kind = rng.randrange(4) if expected else rng.randrange(2)
        if len(expected) > 40:
            kind = 2 + rng.randrange(2)
        if kind < 2:
            value = rng.randrange(mod), rng.randrange(mod)
            if kind == 0:
                solver.appendleft(value)
                expected.appendleft(value)
            else:
                solver.append(value)
                expected.append(value)
        elif kind == 2:
            assert solver.popleft() == expected.popleft()
        else:
            assert solver.pop() == expected.pop()
        a, b = solver.fold()
        for x in (0, 1, 73):
            answer = x
            for c, d in expected:
                answer = (c * answer + d) % mod
            assert (a * x + b) % mod == answer


def test_empty_single_and_duplicate_values():
    identity = ()
    solver = SWAGDeque(lambda a, b: a + b, identity)
    assert solver.fold() is identity
    assert solver.tolist() == []
    assert len(solver) == 0
    for push in (solver.append, solver.appendleft):
        for pop in (solver.pop, solver.popleft):
            with pytest.raises(IndexError):
                pop()
            item = (7,)
            assert push(item) is None
            assert solver.fold() is item
            assert pop() is item
            assert solver.fold() is identity
    solver.append((7,))
    solver.appendleft((7,))
    assert solver.fold() == (7, 7)
    assert solver.pop() == (7,)
    assert solver.popleft() == (7,)


@pytest.mark.parametrize("left", [False, True])
def test_rebuild_odd_even_and_alternating_removals(left):
    for n in range(1, 65):
        solver = SWAGDeque(lambda a, b: a + b, ())
        expected = deque()
        for i in range(n):
            value = (i,)
            if left:
                solver.appendleft(value)
                expected.appendleft(value)
            else:
                solver.append(value)
                expected.append(value)
        for i in range(n):
            if (i % 2 == 0) == left:
                assert solver.pop() == expected.pop()
            else:
                assert solver.popleft() == expected.popleft()
            assert solver.tolist() == list(expected)
            assert solver.fold() == tuple(x[0] for x in expected)


def test_debug_output_preserves_state_and_is_shallow():
    solver = SWAGDeque(lambda a, b: a + b, "")
    solver.append("b")
    solver.appendleft("a")
    solver.append("c")
    assert solver.tolist() == ["a", "b", "c"]
    assert repr(solver) == "SWAGDeque(['a', 'b', 'c'])"
    for value in "def":
        solver.append(value)
    assert solver.popleft() == "a"
    assert solver.popleft() == "b"
    before = solver.front[:], solver.back[:]
    assert solver.tolist() == list("cdef")
    assert str(solver) == "['c', 'd', 'e', 'f']"
    assert repr(solver) == "SWAGDeque(['c', 'd', 'e', 'f'])"
    copied = solver.tolist()
    copied[0] = "z"
    assert (solver.front, solver.back) == before
    assert solver.fold() == "cdef"
    assert solver.pop() == "f"
    solver.appendleft("b")
    assert solver.fold() == "bcde"
    mutable = SWAGDeque(lambda a, b: a + b, [])
    item = [1]
    mutable.append(item)
    assert mutable.tolist()[0] is item


@pytest.mark.parametrize("left", [False, True])
def test_operation_count_and_linear_worst_pop(left):
    calls = 0

    def op(a, b):
        nonlocal calls
        calls += 1
        return a + b

    solver = SWAGDeque(op, 0)
    push = solver.appendleft if left else solver.append
    pop = solver.pop if left else solver.popleft
    assert calls == 0
    for value in range(1000):
        before = calls
        push(value)
        assert calls - before <= 1
    before = calls
    assert pop() == 0
    assert calls - before == 998
    while len(solver):
        if len(solver) % 2:
            solver.pop()
        else:
            solver.popleft()
    assert calls <= 3 * 2000
    calls = 0
    rng = random.Random(349)
    for _ in range(10000):
        kind = rng.randrange(4) if len(solver) else rng.randrange(2)
        if kind == 0:
            solver.appendleft(1)
        elif kind == 1:
            solver.append(1)
        elif kind == 2:
            solver.popleft()
        else:
            solver.pop()
        before = calls
        assert solver.fold() == len(solver)
        assert calls - before <= 1
    assert calls <= 4 * 10000


def test_article_examples_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/sequence_structure/SWAGDeque.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    checks = "\nassert values == [7, 5, 2]\nassert minimum == right == 2\nassert after_pop == 5\nassert left == 7\nassert remaining == [5]\nassert combined == (30, 43)\nassert at_two == 103\nassert removed_right == (3, 4)\nassert without_right == (10, 13)\nassert removed_left == (5, 6)\nassert last_function == (2, 1)\n"
    exec(examples + checks, {})
    source, dependencies = build_standalone_code(root / "sequence_structure/SWAGDeque.py", root)
    assert not dependencies
    assert "from library_codex" not in source
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "swag_deque.py"
    script.write_text(source + "\n" + examples + checks, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_catalog_returns_and_costs_are_explicit():
    root = Path(__file__).resolve().parents[2]
    catalog = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in catalog["modules"] if item["modulePath"] == "library_codex.sequence_structure.SWAGDeque")
    cls = module["classes"][0]
    assert "O(1)" in cls["constructorComplexity"]
    assert "appendleft" in cls["constructorCreates"]
    methods = {item["name"]: item for item in cls["methods"]}
    assert all(item["complexity"] and item["returnFormat"] for item in methods.values())
    for name in ("append", "appendleft"):
        assert methods[name]["returnFormat"] == "None"
    for name in ("pop", "popleft"):
        assert "取り除いた要素そのもの" in methods[name]["returnDescription"]
        assert "IndexError" in methods[name]["returnDescription"]
        assert "最悪" in methods[name]["complexity"]
    assert "高々1回" in methods["fold"]["complexity"]
    assert methods["__repr__"]["returnFormat"] == "str"
    assert "浅いコピー" in methods["tolist"]["returnDescription"]
