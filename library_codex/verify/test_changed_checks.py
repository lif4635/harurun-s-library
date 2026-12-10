import importlib.util
import random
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


def test_catalog_benchmark_selects_incremental_tests():
    plan = CHECK_CHANGED.plan_for(["library_codex/benchmarks/compare_catalog_incremental.py"])
    assert "verify/test_catalog_incremental.py" in relative_tests(plan)


def test_planning_benchmark_selects_own_tests():
    plan = CHECK_CHANGED.plan_for(["library_codex/benchmarks/compare_check_planning.py"])
    assert "verify/test_check_planning_comparison.py" in relative_tests(plan)


def test_reference_inventory_changes_select_own_tests():
    plan = CHECK_CHANGED.plan_for(["library_codex/tools/build_reference_inventory.py"])
    assert relative_tests(plan) == {"verify/test_reference_inventory.py"}
    assert not plan["direct"]


def test_keyboard_changes_select_example_and_benchmark_tests():
    for path in ("verify/atcoder/abc434_g.py", "verify/atcoder/abc434_g_standalone.py",
                 "verify/atcoder/build_keyboard.py", "verify/atcoder/benchmark_keyboard.py",
                 "library_codex/benchmarks/seg_tree_traversal.py",
                 "library_codex/benchmarks/compare_traversal_queries.py",
                 "library_codex/benchmarks/experiments/keyboard_functions.py",
                 "library_codex/benchmarks/experiments/keyboard_empty_prefix.patch",
                 "library_codex/benchmarks/experiments/keyboard_lazy_powers.patch",
                 "library_codex/benchmarks/experiments/keyboard_digit_powers.patch"):
        assert relative_tests(CHECK_CHANGED.plan_for([path])) == {
            "verify/segment_tree/test_seg_tree_traversal.py", "verify/test_keyboard_benchmark.py",
            "verify/test_traversal_query_benchmark.py"}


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
    for path in ("verify/library_checker/drivers/aplusb.py", "library_codex/tools/check_library_checker.py",
                 "library_codex/benchmarks/library_checker_cases.py"):
        selected = relative_tests(CHECK_CHANGED.plan_for([path]))
        assert "verify/test_official_library_checker.py" in selected
        assert "verify/test_library_checker_encoding.py" in selected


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
    assert "verify/test_catalog_incremental.py" in tests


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


def test_non_source_change_does_not_scan_sources(monkeypatch):
    def unexpected():
        raise AssertionError("source scan was not needed")

    monkeypatch.setattr(CHECK_CHANGED, "source_files", unexpected)
    for paths in ([], ["AGENTS.md"], ["library_codex/tools/api_metadata.py"]):
        plan = CHECK_CHANGED.plan_for(paths)
        assert not plan["direct"]
        assert not plan["recursion_paths"]


def test_dependency_closure_matches_simple_graph_search(monkeypatch):
    rng = random.Random(72901)
    keys = ["string/M" + str(i) for i in range(20)]
    for _ in range(100):
        edges = {key: {other for other in keys if rng.randrange(10) == 0} for key in keys}
        direct = set(rng.sample(keys, rng.randrange(21)))
        expected = set(direct)
        stack = list(direct)
        while stack:
            current = stack.pop()
            for key in keys:
                if key not in expected and current in edges[key]:
                    expected.add(key)
                    stack.append(key)
        monkeypatch.setattr(CHECK_CHANGED, "imported_module_keys", edges.__getitem__)
        assert CHECK_CHANGED.affected_modules(direct, dict(zip(keys, keys))) == expected


def test_plan_reuses_reads_but_observes_later_edits(monkeypatch, tmp_path):
    root = tmp_path / "library_codex"
    source = root / "string"
    tests = root / "verify" / "string"
    source.mkdir(parents=True)
    tests.mkdir(parents=True)
    a, b, c = [source / (name + ".py") for name in ("A", "B", "C")]
    a.write_text("from library_codex.string.B import value\n", encoding="utf-8")
    b.write_text("from library_codex.string.C import value\n", encoding="utf-8")
    c.write_text("value = 1\n", encoding="utf-8")
    test_a = tests / "test_a.py"
    test_c = tests / "test_c.py"
    test_a.write_text("from library_codex.string.A import value\n", encoding="utf-8")
    test_c.write_text("from library_codex.string.C import value\n", encoding="utf-8")
    monkeypatch.setattr(CHECK_CHANGED, "ROOT", root)
    monkeypatch.setattr(CHECK_CHANGED, "REPOSITORY", tmp_path)
    monkeypatch.setattr(CHECK_CHANGED, "SOURCE_CATEGORIES", {"string"})
    scan = CHECK_CHANGED.source_files
    read = CHECK_CHANGED.imported_module_keys
    scans, reads = [], []

    def counted_scan():
        scans.append(1)
        return scan()

    def counted_read(path):
        reads.append(path)
        return read(path)

    monkeypatch.setattr(CHECK_CHANGED, "source_files", counted_scan)
    monkeypatch.setattr(CHECK_CHANGED, "imported_module_keys", counted_read)

    def plan():
        scans.clear()
        reads.clear()
        result = CHECK_CHANGED.plan_for([str(c)])
        assert len(scans) == 1
        assert len(reads) == len(set(reads))
        return result

    result = plan()
    assert result["affected"] == {"string/A", "string/B", "string/C"}
    assert {test_a, test_c} <= result["tests"]
    assert result["recursion_paths"] == [c]
    a.write_text("value = 2\n", encoding="utf-8")
    test_c.write_text("from library_codex.string.A import value\n", encoding="utf-8")
    result = plan()
    assert result["affected"] == {"string/B", "string/C"}
    assert not {test_a, test_c} & result["tests"]
    assert tests in result["tests"]
    c.unlink()
    result = plan()
    assert result["affected"] == {"string/B", "string/C"}
    assert not result["recursion_paths"]
