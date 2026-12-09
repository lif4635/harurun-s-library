import json
import runpy
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("casefold", [False, True])
def test_generated_inventory_ignores_platform_path_order(tmp_path, monkeypatch, casefold):
    monkeypatch.syspath_prepend(str(ROOT / "tools"))
    category = tmp_path / "fps"
    category.mkdir()
    names = ["FormalPowerSeries", "FPSFraction", "__init__", "_private", "Alias"]
    for name in names:
        (category / (name + ".py")).write_text("value = 1\n", encoding="utf-8")
    monkeypatch.setattr(type(tmp_path), "__lt__", lambda a, b: (
        a.as_posix().casefold() < b.as_posix().casefold()
        if casefold else a.as_posix() < b.as_posix()
    ))
    api = runpy.run_path(str(ROOT / "tools" / "build_api_reference.py"))["source_modules"]
    codon = runpy.run_path(str(ROOT / "tools" / "build_codon.py"))["library_files"]
    for function in (api, codon):
        monkeypatch.setitem(function.__globals__, "ROOT", tmp_path)
        monkeypatch.setitem(function.__globals__, "SOURCE_CATEGORIES", ["fps"])
        monkeypatch.setitem(function.__globals__, "COMPATIBILITY_MODULES", {"fps/Alias.py"})
    monkeypatch.setitem(codon.__globals__, "SUPPORTED", {})
    assert [path.stem for path in api()] == ["FPSFraction", "FormalPowerSeries"]
    manifest = json.loads(codon()["manifest.json"])
    assert [row["modulePath"] for row in manifest["modules"]] == ["fps/FPSFraction", "fps/FormalPowerSeries"]
    assert manifest["moduleCount"] == 2
    assert manifest["supportedCount"] == 0
