import json
from pathlib import Path
import re

import pytest

from library_codex.ordered_set.FastSet import FastSet


def test_inclusive_search_and_missing_values():
    for size in (0, 1, 64, 65, 4097):
        free = FastSet(size)
        assert free.next(-1) == free.prev(size) == -1
        with pytest.raises(ValueError):
            free.min()
        with pytest.raises(ValueError):
            free.max()
        for outside in (-1, size):
            assert outside not in free and not free.discard(outside)
            with pytest.raises(IndexError):
                free.add(outside)
        if size:
            last = size - 1
            assert free.add(last) and not free.add(last)
            assert free.next(last) == free.prev(last) == last
            assert free.next(size) == free.prev(last - 1) == -1
            assert free.discard(last) and not free.discard(last)


def test_published_seat_example():
    root = Path(__file__).resolve().parents[2]
    catalog = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    module = next(item for item in catalog["modules"] if item["modulePath"] == "library_codex.ordered_set.FastSet")
    code = re.findall(r"```python\n(.*?)```", module["article"]["markdown"], re.S)
    namespace = {}
    exec(module["standaloneCode"], namespace)
    exec("\n".join(line for line in code[0].splitlines() if not line.startswith("from library_codex")), namespace)
    assert [namespace[key] for key in ("seat", "right", "left", "missing")] == [5, 8, 2, -1]
    methods = {item["name"]: item for item in module["classes"][0]["methods"]}
    for name in ("next", "prev"):
        assert methods[name]["returnFormat"] == "int"
        assert "-1" in methods[name]["returnDescription"]
    for name in ("min", "max"):
        assert "ValueError" in methods[name]["returnDescription"]
