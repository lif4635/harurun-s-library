import hashlib
import json
from pathlib import Path
import subprocess
import sys

import pytest

from library_codex.benchmarks.compare_traversal_queries import CASES, SOURCE, fixture


ROOT = Path(__file__).resolve().parents[2]
BASE = "3ef3902ce106b772b8b5baf2dd1d4c9ca1d5b438"


@pytest.mark.parametrize("case", CASES)
@pytest.mark.parametrize("n", [1, 3, 16, 17])
def test_query_fixture(case, n):
    values, ranges = fixture(n, 100, case)
    assert (values, ranges) == fixture(n, 100, case)
    assert len(values) == n and len(ranges) == 100
    for left, right in ranges:
        assert 0 <= left <= right <= n
        if case == "aligned":
            width = right - left
            assert width > 0 and width & (width - 1) == 0
            assert left % width == 0
        elif case == "singleton":
            assert right == left + 1
        elif case == "whole":
            assert (left, right) == (0, n)
        elif case == "empty":
            assert left == right


@pytest.mark.skipif(sys.platform != "linux", reason="Linux resource and procfs required")
def test_query_comparison_revision_and_oracle(tmp_path):
    previous = subprocess.run(["git", "show", BASE + ":" + SOURCE], cwd=ROOT, capture_output=True)
    if previous.returncode:
        pytest.skip("comparison baseline requires repository history")
    output = tmp_path / "queries.json"
    subprocess.run([sys.executable, "-m", "library_codex.benchmarks.compare_traversal_queries",
                    "--base", BASE, "--n", "17", "--q", "23", "--repeat", "2", "--output", str(output)],
                   cwd=ROOT, check=True, capture_output=True, timeout=60)
    report = json.loads(output.read_text())
    assert report["baselineRevision"] == BASE
    assert report["sourceHashes"]["baseline"] == hashlib.sha256(previous.stdout).hexdigest()
    assert report["sourceHashes"]["current"] == hashlib.sha256((ROOT / SOURCE).read_bytes()).hexdigest()
    assert len(report["records"]) == 4 * len(CASES)
    for case in CASES:
        records = [row for row in report["records"] if row["case"] == case]
        assert [row["variant"] for row in records] == ["baseline", "current", "current", "baseline"]
        values, ranges = fixture(17, 23, case)
        expected = [sum(values[left:right]) for left, right in ranges]
        assert {row["outputSha256"] for row in records} == {hashlib.sha256(repr(expected).encode()).hexdigest()}
        assert len({row["inputSha256"] for row in records}) == 1
        assert all(row["querySeconds"] >= 0 and row["peakRssKiB"] > 0 for row in records)
