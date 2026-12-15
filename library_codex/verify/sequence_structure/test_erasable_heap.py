import itertools
import json
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.sequence_structure.ErasableHeap import ErasableHeap


def check(heap, values):
    assert len(heap) == len(values)
    assert heap.tolist() == sorted(values)
    assert str(heap) == str(sorted(values))
    assert repr(heap) == "ErasableHeap(%r)" % sorted(values)
    assert len(heap.heap) - len(heap.erased) == len(values)
    assert len(heap.erased) <= 8 * len(values) + 64
    assert not heap.erased or heap.heap[0] < heap.erased[0]
    if values:
        assert heap.top() == (max(values) if heap.sign < 0 else min(values))
    else:
        with pytest.raises(IndexError):
            heap.top()
        with pytest.raises(IndexError):
            heap.pop()


@pytest.mark.parametrize("maximize", [False, True])
def test_all_small_deletion_orders(maximize):
    for n in range(5):
        for values in itertools.product((-1, 0, 1), repeat=n):
            for order in set(itertools.permutations(values)):
                heap = ErasableHeap(iter(values), maximize=maximize)
                remaining = list(values)
                check(heap, remaining)
                for value in order:
                    assert heap.erase(value) is None
                    remaining.remove(value)
                    check(heap, remaining)


@pytest.mark.parametrize("maximize", [False, True])
def test_random_updates_against_list(maximize):
    rng = random.Random(350917)
    heap = ErasableHeap(maximize=maximize)
    values = []
    for step in range(10000):
        kind = rng.randrange(4) if values else 0
        if kind == 0:
            value = rng.randrange(-100, 101)
            assert heap.push(value) is None
            values.append(value)
        elif kind == 1:
            value = rng.choice(values)
            heap.erase(value)
            values.remove(value)
        elif kind == 2:
            value = max(values) if maximize else min(values)
            assert heap.pop() == value
            values.remove(value)
        else:
            assert heap.top() == (max(values) if maximize else min(values))
        assert len(heap) == len(values)
        if step % 37 == 0:
            check(heap, values)
    check(heap, values)


@pytest.mark.parametrize("maximize", [False, True])
def test_pending_deletions_reinsert_and_debug(maximize):
    sign = -1 if maximize else 1
    heap = ErasableHeap([sign * x for x in range(30)], maximize=maximize)
    for value in range(1, 30):
        heap.erase(sign * value)
    check(heap, [0])
    assert len(heap.heap) == 30
    before = heap.heap[:], heap.erased[:]
    heap.tolist()
    repr(heap)
    assert (heap.heap, heap.erased) == before
    heap.push(sign * 7)
    heap.erase(0)
    check(heap, [sign * 7])
    assert heap.pop() == sign * 7
    check(heap, [])
    heap.push(42)
    check(heap, [42])


def test_root_erase_avoids_deletion_queue(monkeypatch):
    import heapq

    heap = ErasableHeap([1, 1, 2])
    original = heapq.heappush

    def guard(target, value):
        assert target is not heap.erased
        return original(target, value)

    monkeypatch.setattr(heapq, "heappush", guard)
    heap.erase(1)
    heap.erase(1)
    heap.erase(2)
    check(heap, [])


def test_article_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/sequence_structure/ErasableHeap.md").read_text(encoding="utf-8")
    example = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    checks = "\nassert first == 1\nassert removed == 1\nassert remaining == [2, 4]\nassert largest == 4\nassert ascending == [1, 4]\n"
    exec(example + checks, {})
    source, _ = build_standalone_code(root / "sequence_structure/ErasableHeap.py", root)
    assert "from library_codex" not in source
    example = "\n".join(line for line in example.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "heap.py"
    script.write_text(source + "\n" + example + checks, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_growing_heap_against_list():
    rng = random.Random(350917)
    solver = ErasableHeap()
    values = []
    for _ in range(10000):
        if values and rng.randrange(3) == 0:
            value = rng.choice(values)
            values.remove(value)
            solver.erase(value)
        else:
            value = rng.randrange(100)
            values.append(value)
            solver.push(value)
        assert len(solver) == len(values)
        if values:
            assert solver.top() == min(values)


def test_duplicate_debug_output():
    heap = ErasableHeap([3, 1, 1, 2])
    heap.erase(1)
    assert heap.tolist() == [1, 2, 3]
    assert str(heap) == "[1, 2, 3]"


def test_catalog_contracts():
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(m for m in data["modules"] if m["modulePath"] == "library_codex.sequence_structure.ErasableHeap")
    cls = module["classes"][0]
    assert "sizeではない" in cls["constructorArguments"]
    methods = {m["name"]: m for m in cls["methods"]}
    assert methods["erase"]["returnFormat"] == "None"
    assert "存在する" in methods["erase"]["argumentDetails"][0]["description"]
    assert "O(1)" in methods["top"]["complexity"]
    assert methods["__repr__"]["returnFormat"] == "str"
    assert "自動再構築" in methods["erase"]["complexity"]


@pytest.mark.parametrize("maximize", [False, True])
def test_compaction_preserves_duplicates_and_bounds_storage(maximize):
    sign = -1 if maximize else 1
    heap = ErasableHeap([0], maximize=maximize)
    for i in range(1, 20000):
        value = sign * (i % 19 + 1)
        heap.push(value)
        heap.erase(value)
        assert heap.top() == 0
        assert len(heap.heap) <= 9 * len(heap) + 64
    check(heap, [0])
    heap = ErasableHeap([sign * i for i in range(1000)], maximize=maximize)
    for i in range(1, 900):
        heap.erase(sign * i)
    check(heap, [0] + [sign * i for i in range(900, 1000)])
    assert heap.pop() == 0
    assert [heap.pop() for _ in range(100)] == [sign * i for i in range(900, 1000)]
    check(heap, [])


def test_compaction_does_not_require_hashing():
    class Number:
        __hash__ = None

        def __init__(self, value):
            self.value = value

        def __rmul__(self, sign):
            return Number(sign * self.value)

        def __lt__(self, other):
            return self.value < other.value

        def __eq__(self, other):
            return self.value == other.value

    heap = ErasableHeap([Number(0)])
    for i in range(1, 500):
        heap.push(Number(i))
        heap.erase(Number(i))
    assert heap.top().value == 0
    assert len(heap.heap) <= 73
    assert heap.pop().value == 0


@pytest.mark.parametrize("variant", ["sorted", "hashed", "sorted8"])
@pytest.mark.parametrize("maximize", [False, True])
def test_compaction_candidates_against_list(variant, maximize):
    from library_codex.benchmarks.compare_heap_compaction import SOURCE, SORTED, load_source, source_for

    root = Path(__file__).resolve().parents[3]
    base = (root / SOURCE).read_text(encoding="utf-8").removesuffix(SORTED)
    base = re.sub(r"        if len\(self.erased\) > (?:8 \* )?self.size \+ 64:\n            self._compact\(\)\n", "", base)
    cls = load_source(source_for(base, variant))
    factor = 8 if variant == "sorted8" else 1
    sign = -1 if maximize else 1
    heap = cls([0], maximize=maximize)
    for i in range(1, 5000):
        value = sign * (i % 17 + 1)
        heap.push(value)
        heap.erase(value)
        assert heap.top() == 0
        assert len(heap.erased) <= factor * len(heap) + 64
    check(heap, [0])
    rng = random.Random(121511)
    values = [sign * x for x in range(400)]
    heap = cls(values, maximize=maximize)
    for step in range(6000):
        if values and rng.randrange(2):
            value = rng.choice(values)
            heap.erase(value)
            values.remove(value)
        else:
            value = rng.randrange(-100, 101)
            heap.push(value)
            values.append(value)
        assert len(heap.erased) <= factor * len(heap) + 64
        if step % 61 == 0:
            check(heap, values)
    check(heap, values)
    expected = sorted(values, reverse=maximize)
    assert [heap.pop() for _ in values] == expected
    check(heap, [])
