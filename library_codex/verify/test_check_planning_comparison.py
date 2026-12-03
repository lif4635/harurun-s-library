import pytest


pytest.importorskip("resource")

from library_codex.benchmarks.compare_check_planning import ROOT, normalize


def test_normalize_nested_plan_without_mutation():
    source = {
        "tests": {ROOT / "a.py", ROOT / "z.py"},
        "modules": {"z", "a"},
        "nested": [ROOT / "b.py", {"paths": [ROOT / "c.py"], "empty": set()}],
        "mixed": {ROOT / "a.py", "0", "z"},
        "flag": True,
        "missing": None,
    }
    assert normalize(source) == {
        "tests": ["a.py", "z.py"],
        "modules": ["a", "z"],
        "nested": ["b.py", {"paths": ["c.py"], "empty": []}],
        "mixed": ["0", "a.py", "z"],
        "flag": True,
        "missing": None,
    }
    assert source["tests"] == {ROOT / "a.py", ROOT / "z.py"}
    assert source["nested"][0] == ROOT / "b.py"
    assert source["nested"][1]["empty"] == set()


def test_normalize_deep_plan():
    source = ROOT / "leaf.py"
    for _ in range(2000):
        source = [source]
    result = normalize(source)
    for _ in range(2000):
        assert len(result) == 1
        result = result[0]
    assert result == "leaf.py"
