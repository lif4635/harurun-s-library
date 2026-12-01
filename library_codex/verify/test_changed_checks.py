import importlib.util
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "check_changed.py"
SPEC = importlib.util.spec_from_file_location("check_changed", SCRIPT)
CHECK_CHANGED = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK_CHANGED)


def test_same_named_modules_collect_together():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q",
         str(ROOT / "verify/convolution/test_linear_recurrence.py"),
         str(ROOT / "verify/fps998/test_linear_recurrence.py"),
         str(ROOT / "verify/math/test_chinese_remainder.py"),
         str(ROOT / "verify/random/test_random_graph.py"),
         str(ROOT / "verify/tree/test_tree_wavelet_matrix.py")],
        cwd=ROOT.parent, capture_output=True, text=True, timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "convolution/test_linear_recurrence.py" in result.stdout
    assert "fps998/test_linear_recurrence.py" in result.stdout


def relative_tests(plan):
    return {
        path.relative_to(ROOT).as_posix()
        for path in plan["tests"]
    }


def test_source_module_key_accepts_only_public_modules():
    assert CHECK_CHANGED.source_module_key(
        "library_codex/segment_tree/SegTree.py"
    ) == "segment_tree/SegTree"
    assert CHECK_CHANGED.source_module_key(
        "library_codex/verify/data_structure/test_debug_output.py"
    ) is None
    assert CHECK_CHANGED.source_module_key("README.md") is None


def test_codon_changes_select_native_regression():
    for path in ("library_codex/templates/codon_header.codon", "library_codex/convolution/NTT998.py",
                 "library_codex/tools/check_codon_library_checker.py", "library_codon/generated/graph/TwoSAT.codon"):
        assert "verify/test_codon.py" in relative_tests(CHECK_CHANGED.plan_for([path]))


def test_official_benchmark_changes_select_own_tests():
    for name in ("official_benchmark", "official_comparison", "library_checker"):
        selected = relative_tests(CHECK_CHANGED.plan_for(["library_codex/benchmarks/" + name + ".py"]))
        assert "verify/test_official_benchmark.py" in selected
        assert "verify/test_official_comparison.py" in selected


def test_library_checker_changes_select_runner_tests():
    for path in ("verify/library_checker/drivers/aplusb.py", "library_codex/tools/check_library_checker.py"):
        assert "verify/test_official_library_checker.py" in relative_tests(CHECK_CHANGED.plan_for([path]))


def test_selected_case_probe_changes_select_own_tests():
    for path in ("library_codex/benchmarks/official_probe.py",
                 "library_codex/benchmarks/official_comparison.py",
                 "library_codex/tools/check_library_checker.py"):
        assert "verify/test_official_probe.py" in relative_tests(CHECK_CHANGED.plan_for([path]))
    selected = relative_tests(CHECK_CHANGED.plan_for(["library_codex/benchmarks/large_convolution_profile.py"]))
    assert "verify/convolution/test_large_convolution.py" in selected


def test_multiplicative_benchmarks_select_loader_tests():
    for name in ("multiplicative_sum_comparison", "multiplicative_sum_large_comparison"):
        selected = relative_tests(CHECK_CHANGED.plan_for(["library_codex/benchmarks/" + name + ".py"]))
        assert "verify/test_multiplicative_sum_large_comparison.py" in selected


def test_segment_tree_change_selects_dependents_and_relevant_tests():
    plan = CHECK_CHANGED.plan_for(
        ["library_codex/segment_tree/SegTree.py"]
    )
    tests = relative_tests(plan)
    assert "segment_tree/SegTree" in plan["direct"]
    assert plan["direct"] <= plan["affected"]
    assert "verify/segment_tree/test_segtree.py" in tests
    assert "verify/data_structure/test_debug_output.py" in tests
    assert "verify/test_api_reference.py" in tests
    assert "verify/test_library_catalog.py" in tests
    assert plan["recursion_paths"]


def test_string_dp_changes_select_dedicated_tests():
    for module, test in (
        ("PalindromePartition", "test_palindrome_partition.py"),
        ("LongestCommonSubsequence", "test_longest_common_subsequence.py"),
    ):
        plan = CHECK_CHANGED.plan_for(["library_codex/string/" + module + ".py"])
        assert "verify/string/" + test in relative_tests(plan)


def test_catalog_metadata_change_selects_catalog_contract_test():
    plan = CHECK_CHANGED.plan_for(["library_codex/tools/api_metadata.py"])
    tests = relative_tests(plan)
    assert plan["catalog_changed"]
    assert "verify/test_library_catalog.py" in tests


def test_article_change_selects_catalog_contract_test():
    plan = CHECK_CHANGED.plan_for([
        "library_codex/docs/articles/tree/AuxiliaryTree.md"
    ])
    tests = relative_tests(plan)
    assert plan["catalog_changed"]
    assert "verify/test_library_catalog.py" in tests


def test_policy_change_does_not_select_the_full_suite():
    plan = CHECK_CHANGED.plan_for(["AGENTS.md"])
    tests = relative_tests(plan)
    assert tests == {
        "verify/test_changed_checks.py",
        "verify/test_contribution_guide.py",
    }
    assert not plan["affected"]
    assert not plan["api_changed"]


def test_pytest_config_selects_collection_regression():
    assert "verify/test_changed_checks.py" in relative_tests(
        CHECK_CHANGED.plan_for(["pytest.ini"])
    )


def test_changed_paths_ignores_line_ending_only_differences(monkeypatch, tmp_path):
    def git(*arguments):
        subprocess.run(["git", "-C", str(tmp_path), *arguments], check=True, capture_output=True)

    git("init")
    git("config", "core.autocrlf", "false")
    git("config", "core.safecrlf", "false")
    for name in ("same.py", "staged.py", "変更 file.py", "deleted.py"):
        (tmp_path / name).write_bytes(b"value = 1\n")
    git("add", ".")
    git("-c", "user.name=test", "-c", "user.email=test@example.com", "commit", "-m", "initial")
    (tmp_path / "same.py").write_bytes(b"value = 1\r\n")
    (tmp_path / "staged.py").write_bytes(b"value = 1\r\n")
    git("add", "staged.py")
    (tmp_path / "変更 file.py").write_bytes(b"value = 2\r\n")
    (tmp_path / "new file.py").write_bytes(b"")
    (tmp_path / "empty.py").write_bytes(b"")
    git("add", "empty.py")
    (tmp_path / "deleted.py").unlink()
    monkeypatch.setattr(CHECK_CHANGED, "REPOSITORY", tmp_path)
    expected = sorted(["変更 file.py", "new file.py", "empty.py", "deleted.py"])
    assert CHECK_CHANGED.changed_paths() == expected
    assert CHECK_CHANGED.changed_paths(base="HEAD") == expected
