import json
from pathlib import Path

import pytest

from library_codex.tools import build_reference_inventory as inventory


def source_tree(tmp_path, monkeypatch):
    source = tmp_path / "upstream"
    source.mkdir()
    (source / "graph.hpp").write_text("", encoding="utf-8")
    monkeypatch.setattr(inventory, "SOURCES", (("example/library", source, ".hpp"),))
    monkeypatch.setattr(inventory, "COVERED", {("example/library", "graph.hpp"): "graph/Old.py"})
    return source


def test_missing_sources_preserve_inventory(tmp_path, monkeypatch):
    output = tmp_path / "inventory.md"
    output.write_text("saved inventory\n", encoding="utf-8")
    monkeypatch.setattr(inventory, "SOURCES", (("example/library", tmp_path / "missing", ".hpp"),))
    with pytest.raises(SystemExit) as error:
        inventory.main(["--output", str(output)])
    assert error.value.code == 1
    assert output.read_text(encoding="utf-8") == "saved inventory\n"


def test_empty_sources_and_directories_are_rejected(tmp_path):
    (tmp_path / "not-a-file.hpp").mkdir()
    with pytest.raises(ValueError, match="no reference source"):
        inventory.source_files(tmp_path, ".hpp")
    hidden = tmp_path / "verify"
    hidden.mkdir()
    (hidden / "test.hpp").write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="no reference source"):
        inventory.source_files(tmp_path, ".hpp")


def test_partly_missing_sources_preserve_inventory(tmp_path, monkeypatch):
    source = source_tree(tmp_path, monkeypatch)
    monkeypatch.setattr(inventory, "SOURCES", inventory.SOURCES + (("missing/library", source / "absent", ".nim"),))
    output = tmp_path / "inventory.md"
    output.write_bytes(b"saved")
    with pytest.raises(SystemExit):
        inventory.main(["--output", str(output)])
    assert output.read_bytes() == b"saved"


def test_generation_and_readonly_check(tmp_path, monkeypatch):
    source_tree(tmp_path, monkeypatch)
    output = tmp_path / "inventory.md"
    inventory.main(["--output", str(output)])
    text = output.read_text(encoding="utf-8")
    assert "旧対応記録あり" in text
    assert "検証を確認済み" not in text
    before = output.stat().st_mtime_ns
    inventory.main(["--check", "--output", str(output)])
    assert output.stat().st_mtime_ns == before
    output.write_text("stale", encoding="utf-8")
    with pytest.raises(SystemExit):
        inventory.main(["--check", "--output", str(output)])
    assert output.read_text(encoding="utf-8") == "stale"


def test_replace_failure_preserves_previous_and_removes_temporary(tmp_path, monkeypatch):
    output = tmp_path / "inventory.md"
    output.write_bytes(b"saved")

    def fail(*args):
        raise OSError("replace failed")

    monkeypatch.setattr(inventory.os, "replace", fail)
    with pytest.raises(OSError, match="replace failed"):
        inventory.write_inventory(output, "new\n")
    assert output.read_bytes() == b"saved"
    assert list(tmp_path.iterdir()) == [output]


def test_local_audit_separates_existence_from_coverage(tmp_path, monkeypatch):
    target = tmp_path / "geometry"
    target.mkdir()
    (target / "Example.py").write_text("", encoding="utf-8")
    monkeypatch.setattr(inventory, "COVERED", {
        ("one/library", "a.hpp"): "geometry/Example.py",
        ("one/library", "b.hpp"): "missing.py",
        ("two/library", "c.nim"): "missing.py",
    })
    report = inventory.audit_local(tmp_path)
    assert report["mappingCount"] == 3
    assert report["missingMappingCount"] == 2
    assert report["missingTargetCount"] == 1
    assert report["geometryModules"] == ["geometry/Example.py"]
    assert report["missingTargets"]["missing.py"] == [
        {"repository": "one/library", "source": "b.hpp"},
        {"repository": "two/library", "source": "c.nim"},
    ]


def test_repository_target_audit():
    root = Path(__file__).resolve().parents[1]
    report = inventory.audit_local(root)
    assert report["mappingCount"] == len(inventory.COVERED)
    for target in report["missingTargets"]:
        assert not (root / target).is_file()
    assert report["geometryModules"]


def test_local_audit_does_not_require_upstream_or_write_output(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(inventory, "SOURCES", (("missing/library", tmp_path / "missing", ".hpp"),))
    output = tmp_path / "inventory.md"
    output.write_bytes(b"saved")
    inventory.main(["--audit-local", "--output", str(output)])
    report = json.loads(capsys.readouterr().out)
    assert report["mappingCount"] == len(inventory.COVERED)
    assert output.read_bytes() == b"saved"


def test_geometry_deferral_is_historical(tmp_path, monkeypatch):
    source = source_tree(tmp_path, monkeypatch)
    (source / "geometry").mkdir()
    (source / "geometry/shape.hpp").write_text("", encoding="utf-8")
    text = inventory.build_inventory()
    assert "[~] `geometry/shape.hpp` — 旧Geometry保留記録" in text
    assert "ユーザー指定で保留" not in text
