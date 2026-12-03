import copy
import json
import random
from pathlib import Path

import pytest

from library_codex.benchmarks.compare_catalog_incremental import (
    mutate, normalized, prepare_fixture, remove_module, write_module,
)


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def catalog(tmp_path):
    root = tmp_path / "library_codex"
    builder = prepare_fixture(root, (ROOT / "tools/build_library_catalog.py").read_text(encoding="utf-8"))
    output = root / "library-catalog.json"
    data, _ = builder.build_catalog(root, output)
    builder.write_catalog_atomic(output, data, root)
    return root, builder, output, data


@pytest.mark.parametrize("case, expected", [("add", 1), ("remove", 1), ("rename", 2), ("dependency", 2), ("unchanged", 0)])
def test_incremental_matches_full(catalog, case, expected, monkeypatch):
    root, builder, output, before = catalog
    mutate(root, case)
    calls = []
    parse = builder.parse_module

    def counted(*args, **kwargs):
        calls.append(args[0].stem)
        return parse(*args, **kwargs)

    monkeypatch.setattr(builder, "parse_module", counted)
    result, reparsed = builder.build_catalog(root, output)
    assert reparsed == len(calls) == expected
    assert all(name.startswith("Catalog") for name in calls)
    full, _ = builder.build_catalog(root, root / "absent.json", force_full=True)
    assert normalized(result) == normalized(full)
    for module in result["modules"]:
        if module["name"] == "CatalogConsumer":
            namespace = {}
            exec(module["standaloneCode"], namespace)
            assert namespace["probe"]() == (4 if case == "dependency" else 2)
    if case in ("add", "remove", "rename"):
        with pytest.raises(ValueError, match="module mismatch"):
            builder.check_catalog(root, output)
        with pytest.raises(ValueError, match="module mismatch"):
            builder.write_catalog_atomic(root / "invalid.json", before, root)
        assert not (root / "invalid.json").exists()
    builder.write_catalog_atomic(output, result, root)
    builder.check_catalog(root, output)
    assert builder.build_catalog(root, output)[1] == 0


def test_independent_removal_does_not_reparse(catalog):
    root, builder, output, _ = catalog
    remove_module(root, "Example0")
    result, reparsed = builder.build_catalog(root, output)
    assert reparsed == 0
    full, _ = builder.build_catalog(root, root / "absent.json", force_full=True)
    assert normalized(result) == normalized(full)


def test_transitive_dependents_are_updated(catalog):
    root, builder, output, _ = catalog
    write_module(root, "CatalogGrandchild", "CatalogConsumer")
    before, _ = builder.build_catalog(root, output)
    builder.write_catalog_atomic(output, before, root)
    write_module(root, "CatalogProbe", value=5)
    data, count = builder.build_catalog(root, output)
    assert count == 3
    module = next(item for item in data["modules"] if item["name"] == "CatalogGrandchild")
    namespace = {}
    exec(module["standaloneCode"], namespace)
    assert namespace["probe"]() == 7
    full, _ = builder.build_catalog(root, root / "absent.json", force_full=True)
    assert normalized(data) == normalized(full)


def test_remove_all_modules(catalog):
    root, builder, output, before = catalog
    for module in before["modules"]:
        remove_module(root, module["name"])
    data, reparsed = builder.build_catalog(root, output)
    assert data["modules"] == []
    assert data["stats"]["modules"] == reparsed == 0
    full, _ = builder.build_catalog(root, root / "absent.json", force_full=True)
    assert normalized(data) == normalized(full)


def test_random_inventory_changes_match_full(catalog):
    root, builder, output, _ = catalog
    rng = random.Random(83019)
    names = [f"Example{i}" for i in range(4)]
    for step in range(30):
        operation = rng.randrange(3) if names else 0
        if operation == 0:
            name = f"Random{step}"
            names.append(name)
            write_module(root, name, value=step + 10)
        elif operation == 1:
            name = names.pop(rng.randrange(len(names)))
            remove_module(root, name)
        else:
            write_module(root, rng.choice(names), value=step + 10)
        data, count = builder.build_catalog(root, output)
        assert count == (0 if operation == 1 else 1)
        full, _ = builder.build_catalog(root, root / "absent.json", force_full=True)
        assert normalized(data) == normalized(full)
        builder.write_catalog_atomic(output, data, root)


@pytest.mark.parametrize("kind", ["duplicate", "identity", "missing", "schema", "not_object", "json"])
def test_invalid_cache_is_rebuilt(catalog, kind):
    root, builder, output, data = catalog
    bad = copy.deepcopy(data)
    if kind == "duplicate":
        bad["modules"].append(bad["modules"][0])
    elif kind == "identity":
        bad["modules"][0]["name"] = "WrongName"
    elif kind == "missing":
        del bad["modules"][0]["standaloneCode"]
    elif kind == "schema":
        bad["schemaVersion"] = -1
    else:
        bad = []
    output.write_text("{" if kind == "json" else json.dumps(bad), encoding="utf-8")
    result, reparsed = builder.build_catalog(root, output)
    assert reparsed == len(result["modules"])
    assert normalized(result) == normalized(data)


def test_generator_change_invalidates_cache(catalog):
    root, builder, output, data = catalog
    source = root / "tools/build_library_catalog.py"
    source.write_text(source.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    assert builder.build_catalog(root, output)[1] == len(data["modules"])


def test_failure_preserves_old_catalog(catalog, monkeypatch):
    root, builder, output, data = catalog
    write_module(root, "CatalogAdded")
    before = output.read_bytes()

    def fail(*args, **kwargs):
        raise ValueError("injected parse failure")

    monkeypatch.setattr(builder, "parse_module", fail)
    with pytest.raises(ValueError, match="injected parse failure"):
        builder.build_catalog(root, output)
    assert output.read_bytes() == before
    assert not list(root.glob("*.tmp"))


def test_unchanged_stamp_does_not_hide_changed_inventory(catalog, monkeypatch):
    root, builder, output, before = catalog
    write_module(root, "CatalogAdded")
    monkeypatch.setattr(builder, "catalog_input_stamp", lambda *args: before["inputStamp"])
    data, reparsed = builder.build_catalog(root, output)
    assert reparsed == 1
    assert len(data["modules"]) == len(before["modules"]) + 1
