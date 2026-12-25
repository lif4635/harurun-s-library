import json
from pathlib import Path
import random
import re
import subprocess
import sys

import pytest

from library_codex.algorithm.Doubling import Doubling


def test_random_successors_against_direct_walk():
    rng = random.Random(92)
    successor = [rng.randrange(100) for _ in range(100)]
    values = [rng.randrange(-10, 11) for _ in range(100)]
    moves = Doubling(successor, 10000, values)
    for _ in range(3000):
        start = rng.randrange(100)
        steps = rng.randrange(10001)
        vertex, total = start, 0
        for _ in range(steps):
            total += values[vertex]
            vertex = successor[vertex]
        assert moves.jump(start, steps) == vertex
        assert moves.jump_with_sum(start, steps) == (vertex, total)


def test_departures_zero_steps_and_revisited_vertices():
    moves = Doubling([1, 2, 3, 1], 16, [5, 10, 20, 30])
    assert moves.jump_with_sum(0, 0) == (0, 0)
    assert moves.jump_with_sum(0, 1) == (1, 5)
    assert moves.jump_with_sum(0, 3) == (3, 35)
    assert moves.jump_with_sum(0, 4) == (1, 65)
    assert moves.jump_with_sum(0, 5) == (2, 75)
    assert moves.jump_with_sum(0, 3) == (3, 35)


@pytest.mark.parametrize("limit", [0, 1, 2, 3, 7, 8, 9, 15, 16, 10**18])
def test_table_height_boundaries_and_self_loop(limit):
    moves = Doubling([0], limit, [-7])
    assert moves.jump(0, limit) == 0
    assert moves.jump_with_sum(0, limit) == (0, -7 * limit)
    cycle = Doubling([1, 2, 0], limit, [2, 2, 2])
    assert cycle.jump_with_sum(0, limit) == (limit % 3, 2 * limit)


def test_missing_values_empty_input_and_copied_inputs():
    empty = Doubling([], 0, [])
    assert empty.table == [[]] and empty.sums == [[]]
    for steps in (0, 1, 10):
        with pytest.raises(ValueError, match="values"):
            Doubling([0], 10).jump_with_sum(0, steps)
    successor, values = [1, 0], [3, -2]
    moves = Doubling(successor, 8, values)
    successor[:] = [0, 1]
    values[:] = [100, 100]
    assert moves.jump_with_sum(0, 3) == (1, 4)
    moves = Doubling(iter([1, 0]), 8, iter([3, -2]))
    assert moves.jump_with_sum(0, 3) == (1, 4)
    assert Doubling([1, 0], 8).sums is None


def test_invalid_construction():
    with pytest.raises(ValueError):
        Doubling([0], -1)
    for values in ([], [7], [7, 8, 9]):
        with pytest.raises(ValueError):
            Doubling(iter([1, 0]), 0, iter(values))
    for successor in ([-1], [1], [0, -1], [0, 2]):
        with pytest.raises(IndexError):
            Doubling(iter(successor), 0)


@pytest.mark.parametrize("limit", [0, 1, 8, 10, (1 << 119) + 1])
def test_steps_must_be_within_declared_limit(limit):
    moves = Doubling([0], limit, [3])
    for query in (moves.jump, moves.jump_with_sum):
        for steps in (-1, limit + 1, 1 << 120):
            with pytest.raises(ValueError):
                query(0, steps)


@pytest.mark.parametrize("n", [0, 1, 3])
def test_invalid_vertices_even_before_first_step(n):
    moves = Doubling(range(n), 3, range(n))
    for query in (moves.jump, moves.jump_with_sum):
        for vertex in (-1, n):
            for steps in (0, 1, 3):
                with pytest.raises(IndexError):
                    query(vertex, steps)


def test_120_bit_steps_against_cycle_decomposition():
    limit = (1 << 120) - 1
    cycle = [-7, 9, 16, -5, 3]
    moves = Doubling(successor=[1, 2, 3, 4, 5, 1], max_steps=limit, values=[8] + cycle)
    for steps in (1, 2, 1 << 119, (1 << 119) + (1 << 63) + 3, limit):
        loops, tail = divmod(steps - 1, len(cycle))
        total = 8 + loops * sum(cycle) + sum(cycle[:tail])
        assert moves.jump(vertex=0, steps=steps) == 1 + tail
        assert moves.jump_with_sum(vertex=0, steps=steps) == (1 + tail, total)


def test_float_sum_consumes_shorter_blocks_first():
    moves = Doubling([1, 2, 2], 3, [1e16, -1e16, 1.0])
    assert moves.jump_with_sum(0, 3) == (2, 1e16 + (-1e16 + 1.0))


def test_article_example_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/algorithm/Doubling.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    namespace = {}
    exec(examples, namespace)
    moves = namespace["moves"]
    assert moves.jump(0, 3) == 3
    assert moves.jump_with_sum(0, 3) == (3, 35)
    assert moves.jump_with_sum(0, 4) == (1, 65)
    assert moves.jump_with_sum(0, 0) == (0, 0)
    source, dependencies = build_standalone_code(root / "algorithm/Doubling.py", root)
    assert not dependencies and "from library_codex" not in source
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + examples, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_catalog_describes_departure_sum_and_input_contract():
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in data["modules"] if item["modulePath"] == "library_codex.algorithm.Doubling")
    cls = module["classes"][0]
    assert "values[v]" in cls["constructorArguments"]
    assert "log(K+2)" in cls["constructorComplexity"]
    assert "再構築" in cls["constructorCreates"]
    methods = {item["name"]: item for item in cls["methods"]}
    for name in ("jump", "jump_with_sum"):
        assert "IndexError" in methods[name]["arguments"]
        assert "ValueError" in methods[name]["arguments"]
    assert "停止しない" not in module["article"]["markdown"]
    assert "steps+2" in methods["jump"]["complexity"]
    summed = methods["jump_with_sum"]
    assert [part["name"] for part in summed["returnParts"]] == ["vertex_after", "total"]
    assert "最後の到着時点" in summed["returnDescription"]
    assert "ValueError" in summed["returnDescription"]
    assert "$$" in module["article"]["markdown"]
