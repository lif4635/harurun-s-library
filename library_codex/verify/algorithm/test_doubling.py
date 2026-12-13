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


def test_article_example_and_isolated_bundle(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/algorithm/Doubling.md").read_text(encoding="utf-8")
    examples = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    namespace = {}
    exec(examples, namespace)
    for key, value in {"destination": 3, "vertex_after": 3, "total": 35, "after_cycle": (1, 65), "no_move": (0, 0)}.items():
        assert namespace[key] == value
    source, dependencies = build_standalone_code(root / "algorithm/Doubling.py", root)
    assert not dependencies and "from library_codex" not in source
    examples = "\n".join(line for line in examples.splitlines() if not line.startswith("from library_codex"))
    script = tmp_path / "example.py"
    script.write_text(source + "\n" + examples + "\nassert (vertex_after, total) == (3, 35)\nassert after_cycle == (1, 65)\nassert no_move == (0, 0)\n", encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


def test_catalog_describes_departure_sum_and_input_contract():
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in data["modules"] if item["modulePath"] == "library_codex.algorithm.Doubling")
    cls = module["classes"][0]
    assert "整数sizeではない" in cls["constructorArguments"]
    assert "log(K+2)" in cls["constructorComplexity"]
    assert "再構築" in cls["constructorCreates"]
    methods = {item["name"]: item for item in cls["methods"]}
    assert "steps+2" in methods["jump"]["complexity"]
    summed = methods["jump_with_sum"]
    assert [part["name"] for part in summed["returnParts"]] == ["vertex_after", "total"]
    assert "最後の到着時点" in summed["returnDescription"]
    assert "ValueError" in summed["returnDescription"]
    assert "$$" in module["article"]["markdown"]
