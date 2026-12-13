from collections import deque
import json
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.sequence_structure.SWAGQueue import SWAGQueue


def test_random_noncommutative_queue():
    rng = random.Random(973102)
    queue = SWAGQueue(lambda first, second: first + second, "")
    expected = deque()
    for _ in range(10000):
        if expected and rng.randrange(3) == 0:
            assert queue.popleft() == expected.popleft()
        else:
            value = chr(97 + rng.randrange(26))
            queue.append(value)
            expected.append(value)
        assert queue.fold() == "".join(expected)
        assert len(queue) == len(expected)


def test_affine_composition_against_sequential_application():
    mod = 998244353

    def compose(left, right):
        a, b = left
        c, d = right
        return c * a % mod, (c * b + d) % mod

    rng = random.Random(121402)
    queue = SWAGQueue(compose, (1, 0))
    expected = deque()
    for _ in range(4000):
        if expected and (len(expected) > 40 or rng.randrange(2)):
            assert queue.popleft() == expected.popleft()
        else:
            value = rng.randrange(mod), rng.randrange(mod)
            queue.append(value)
            expected.append(value)
        a, b = queue.fold()
        for x in (0, 1, 73):
            answer = x
            for c, d in expected:
                answer = (c * answer + d) % mod
            assert (a * x + b) % mod == answer


def test_empty_single_repeated_and_identity():
    identity = ()
    queue = SWAGQueue(lambda a, b: a + b, identity)
    assert queue.fold() is identity
    with pytest.raises(IndexError):
        queue.popleft()
    for _ in range(4):
        item = (7,)
        assert queue.append(item) is None
        assert queue.fold() is item
        assert queue.popleft() is item
        assert queue.fold() is identity
    queue.append((7,))
    queue.append((7,))
    assert queue.fold() == (7, 7)


def test_debug_output_preserves_both_stacks_and_order():
    queue = SWAGQueue(lambda a, b: a + b, "")
    for value in "abcd":
        queue.append(value)
    assert queue.popleft() == "a"
    queue.append("e")
    before = queue.front[:], queue.back[:]
    assert queue.tolist() == list("bcde")
    assert str(queue) == "['b', 'c', 'd', 'e']"
    assert repr(queue) == "SWAGQueue(['b', 'c', 'd', 'e'])"
    copied = queue.tolist()
    copied[0] = "z"
    assert (queue.front, queue.back) == before
    assert queue.fold() == "bcde"
    assert [queue.popleft() for _ in range(4)] == list("bcde")
    queue.append("f")
    assert queue.fold() == "f"
    mutable = SWAGQueue(lambda a, b: a + b, [])
    value = [1]
    mutable.append(value)
    assert mutable.tolist()[0] is value


def test_operation_count_and_linear_worst_pop():
    calls = 0

    def op(a, b):
        nonlocal calls
        calls += 1
        return a + b

    queue = SWAGQueue(op, 0)
    assert calls == 0
    for value in range(1000):
        before = calls
        queue.append(value)
        assert calls - before <= 1
    before = calls
    assert queue.popleft() == 0
    assert calls - before == 999
    for value in range(1, 1000):
        before = calls
        assert queue.popleft() == value
        assert calls == before
    calls = 0
    adds = folds = 0
    rng = random.Random(182)
    for _ in range(10000):
        if len(queue) and rng.randrange(2):
            queue.popleft()
        else:
            queue.append(1)
            adds += 1
        before = calls
        queue.fold()
        folds += 1
        assert calls - before <= 1
    assert calls <= 2 * adds + folds


def test_article_examples_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/sequence_structure/SWAGQueue.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    checks = "\nassert minimums == [1, 1, 2]\nassert remaining == [4, 2, 5]\nassert combined == (6, 7)\nassert at_five == 37\nassert removed == (2, 1)\nassert next_combined == (15, 26)\n"
    exec(examples + checks, {})
    source, dependencies = build_standalone_code(root / "sequence_structure/SWAGQueue.py", root)
    assert not dependencies
    assert "from library_codex" not in source
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "swag.py"
    script.write_text(source + "\n" + examples + checks, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_catalog_returns_and_costs_are_explicit():
    root = Path(__file__).resolve().parents[2]
    catalog = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in catalog["modules"] if item["modulePath"] == "library_codex.sequence_structure.SWAGQueue")
    cls = module["classes"][0]
    assert "O(1)" in cls["constructorComplexity"]
    methods = {item["name"]: item for item in cls["methods"]}
    assert all(item["complexity"] and item["returnFormat"] for item in methods.values())
    assert methods["append"]["returnFormat"] == "None"
    assert "取り除いた要素そのもの" in methods["popleft"]["returnDescription"]
    assert "IndexError" in methods["popleft"]["returnDescription"]
    assert "最悪" in methods["popleft"]["complexity"]
    assert "高々1回" in methods["fold"]["complexity"]
    assert methods["__repr__"]["returnFormat"] == "str"
    assert "浅いコピー" in methods["tolist"]["returnDescription"]
