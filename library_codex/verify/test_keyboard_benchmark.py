import hashlib
import json
from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]
BASE = "51306ba7144dc5f56ca31f1fdba0efd871b9f171"


def baseline(path):
    result = subprocess.run(["git", "show", BASE + ":" + path], cwd=ROOT, capture_output=True)
    if result.returncode:
        pytest.skip("benchmark baseline requires repository history")
    return result.stdout


@pytest.mark.skipif(sys.platform != "linux", reason="GNU time and procfs required")
def test_keyboard_revision_comparison(tmp_path):
    source = baseline("verify/atcoder/abc434_g_standalone.py")
    output = tmp_path / "comparison.json"
    subprocess.run([sys.executable, "-m", "verify.atcoder.benchmark_keyboard", "--base", BASE,
                    "--n", "16", "--q", "24", "--case", "deletion_runs", "--repeat", "2",
                    "--output", str(output)], cwd=ROOT, check=True, capture_output=True, timeout=60)
    report = json.loads(output.read_text())
    assert report["baselineRevision"] == BASE
    assert report["baselineSourceSha256"] == hashlib.sha256(source).hexdigest()
    assert [r["variant"] for r in report["records"]] == ["baseline", "class", "class", "baseline"]
    assert len({r["outputSha256"] for r in report["records"]}) == 1
    assert all(r["seconds"] > 0 and r["peakRssKiB"] > 0 for r in report["records"])


@pytest.mark.parametrize("name", ["empty_prefix", "lazy_powers", "digit_powers"])
def test_keyboard_rejected_patch_reproduces_probe(tmp_path, name):
    original = baseline("verify/atcoder/abc434_g.py")
    path = tmp_path / "verify/atcoder/abc434_g.py"
    path.parent.mkdir(parents=True)
    path.write_bytes(original)
    patch = ROOT / "library_codex/benchmarks/experiments" / ("keyboard_" + name + ".patch")
    subprocess.run(["git", "apply", str(patch)], cwd=tmp_path, check=True, capture_output=True)
    report = json.loads((ROOT / "verify/library_checker/benchmarks/comparisons" /
                         ("keyboard-" + name.replace("_", "-") + "-probe.json")).read_text())
    assert hashlib.sha256(path.read_bytes()).hexdigest() == report["sourceHashes"]["verify/atcoder/abc434_g.py"]
    dependency = "library_codex/segment_tree/SegTreeTraversal.py"
    assert hashlib.sha256(baseline(dependency)).hexdigest() == report["sourceHashes"][dependency]
