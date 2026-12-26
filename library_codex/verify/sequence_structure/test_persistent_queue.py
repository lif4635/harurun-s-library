from collections import deque
import random

import pytest

from library_codex.sequence_structure.PersistentQueue import PersistentQueue


def test_persistent_queue_branched_versions():
    rng = random.Random(240719)
    solver = PersistentQueue()
    versions = [deque()]
    for _ in range(20000):
        base = rng.randrange(len(versions))
        current = versions[base].copy()
        if current and rng.randrange(3) == 0:
            version = solver.popleft(base)
            current.popleft()
        else:
            value = rng.randrange(1000)
            version = solver.append(value, base)
            current.append(value)
        versions.append(current)
        assert version == len(versions) - 1
        assert len(solver) == solver.size() == len(current)
        assert solver.tolist() == list(current)
        for _ in range(3):
            index = rng.randrange(len(versions))
            expected = versions[index]
            assert solver.size(index) == len(expected)
            if expected:
                assert solver.front(index) == expected[0]
                assert solver.back(index) == expected[-1]
                pos = version % len(expected)
                assert solver.get(pos, index) == expected[pos]


def test_empty_refill_and_debug_output():
    q = PersistentQueue()
    assert q.tolist() == [] and str(q) == "[]" and repr(q) == "PersistentQueue([])"
    v = q.push(value=None, version=0)
    empty = q.pop(v)
    pair = ("a", 1)
    first = q.append(pair, empty)
    second = q.append(pair)
    assert q.get(index=0, version=second) is pair
    assert q.front() is q.back() is pair
    assert str(q) == "[('a', 1), ('a', 1)]"
    assert repr(q) == "PersistentQueue([('a', 1), ('a', 1)])"
    q.tolist().clear()
    assert q.tolist() == [pair, pair]
    assert q.popleft() == second + 1
    assert q.tolist() == q.tolist(first) == [pair]
    assert q.tolist(empty) == []
    assert q.tolist(v) == [None]
    assert q.append("b", v) == second + 2
    assert q.tolist() == [None, "b"]


def test_version_indices_and_errors():
    q = PersistentQueue()
    for call in (q.front, q.back, q.popleft, lambda: q.get(0)):
        with pytest.raises(IndexError):
            call()
    assert q.append(10) == 1
    assert q.append(20, -1) == 2
    assert q.append(30, -2) == 3
    assert q.tolist(-4) == []
    assert q.back(-2) == q.get(1, -2) == 20
    for index in (-1, 2):
        with pytest.raises(IndexError):
            q.get(index)
    for version in (-5, 4):
        for call in (q.front, q.back, q.size, q.tolist, q.popleft,
                     lambda v: q.get(0, v), lambda v: q.append(40, v)):
            with pytest.raises(IndexError):
                call(version)
    assert q.tolist() == [10, 30]
    assert q.popleft(-2) == 4
    assert q.tolist() == [20]
    assert q.tolist(2) == [10, 20]


def test_jump_boundaries_and_long_branches():
    q = PersistentQueue()
    n = (1 << 14) + 1
    for i in range(n):
        q.append(i)
    for power in range(1, 15):
        for version in range((1 << power) - 1, (1 << power) + 2):
            assert q.front(version) == 0
            assert q.back(version) == version - 1
            for pos in range(version):
                assert q.get(pos, version) == pos
    v = n
    for i in range(n):
        assert q.front(v) == i
        v = q.popleft(v)
    assert q.size(v) == 0
    assert q.tolist(n) == list(range(n))
    branch = q.append(-1, n + n // 2)
    assert q.tolist(branch) == list(range(n // 2, n)) + [-1]


def test_cached_head_after_branch_and_pop():
    q = PersistentQueue()
    for i in range(40):
        q.append(i)
    a = q.popleft()
    b = q.append(None, a)
    assert q.front(a) == q.front(b) == 1
    c = q.append("x", a)
    assert q.front(c) == 1 and q.back(c) == "x"
    assert q.front(q.popleft(c)) == 2
    assert q.front(c) == q.front(a) == 1
    assert q.back(b) is None
    with pytest.raises(TypeError):
        q.get(1.5)


def test_article_and_standalone(tmp_path):
    import json
    from pathlib import Path
    import re
    import subprocess
    import sys

    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    entry = next(m for m in data["modules"] if m["modulePath"] == PersistentQueue.__module__)
    cls = next(c for c in entry["classes"] if c["name"] == "PersistentQueue")
    methods = {m["name"]: m for m in cls["methods"]}
    assert "版番号" in methods["popleft"]["returnDescription"]
    assert "IndexError" in methods["get"]["returnDescription"]
    assert "log" in methods["front"]["complexity"]
    assert all(m["complexity"] for m in methods.values())
    example = "\n".join(re.findall(r"```python\n(.*?)```", entry["article"]["markdown"], re.S))
    assert "popleft" in example
    exec(example, {})
    source = entry["standaloneCode"]
    assert "from library_codex" not in source
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + re.sub(r"(?m)^from library_codex.*$", "", example), encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
