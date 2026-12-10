import json
import random
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_library_checker as lc


def test_cases_are_complete_and_ordered():
    problem = SimpleNamespace(config={"tests": [{"name": "example.in", "number": 2}, {"name": "random.cpp", "number": 3}]})
    assert lc.case_names(problem) == ["example_00", "example_01", "random_00", "random_01", "random_02"]
    problem.config["tests"] = []
    with pytest.raises(ValueError):
        lc.case_names(problem)


def test_source_or_official_change_invalidates_verification():
    original = ["problem", "source", "runtime", 2.0, "runner"]
    key = lc.verification_key(*original)
    for index in range(5):
        changed = original[:]
        changed[index] = 3.0 if index == 3 else "changed"
        assert lc.verification_key(*changed) != key


def test_incomplete_or_failed_reports_are_not_cached():
    report = {"status": "local_passed", "expectedCases": 2,
              "cases": [{"name": "a", "status": "AC"}, {"name": "b", "status": "AC"}]}
    assert lc.complete_pass(report, ["a", "b"])
    assert not lc.complete_pass(report, ["a", "b", "c"])
    assert not lc.complete_pass(report, ["b", "a"])
    report["cases"][1]["status"] = "TLE"
    assert not lc.complete_pass(report, ["a", "b"])
    report["cases"].pop()
    assert not lc.complete_pass(report, ["a", "b"])


def test_generation_tracks_dependencies_and_stale_exports(tmp_path, monkeypatch):
    monkeypatch.setattr(lc, "SUITE", tmp_path)
    (tmp_path / "drivers").mkdir()
    driver = tmp_path / "drivers" / "sample.py"
    driver.write_text("print(1)\n")
    path, _ = lc.build_solution("sample")
    assert path.read_text() == "print(1)\n"
    driver.write_text("print(2)\n")
    assert "stale standalone solution: sample" in lc.check_solutions()
    lc.build_solution("sample")
    assert path.read_text() == "print(2)\n"
    dependency = lc.ROOT / "union_find" / "UnionFind.py"
    source = dependency.read_text(encoding="utf-8")
    original = Path.read_text

    def changed(path, *args, **kwargs):
        if path == dependency:
            return source.replace("class UnionFind:", "TEST_VALUE = 7\n\nclass UnionFind:")
        return original(path, *args, **kwargs)

    before, _ = lc.solution("unionfind")
    monkeypatch.setattr(Path, "read_text", changed)
    after, _ = lc.solution("unionfind")
    assert before != after


def test_atomic_json_failure_preserves_previous_result(tmp_path, monkeypatch):
    import os

    target = tmp_path / "result.json"
    lc.save_json(target, {"status": "local_passed"})

    def fail(*args):
        raise OSError("replace failed")

    monkeypatch.setattr(os, "replace", fail)
    with pytest.raises(OSError):
        lc.save_json(target, {"status": "incomplete"})
    assert json.loads(target.read_text())["status"] == "local_passed"
    assert list(tmp_path.iterdir()) == [target]


def test_equivalent_export_preserves_verified_source_bytes(tmp_path, monkeypatch):
    monkeypatch.setattr(lc, "SUITE", tmp_path)
    monkeypatch.setattr(lc, "solution_source", lambda name: ("a, b = (1, 2)\nprint(a + b)\n", []))
    (tmp_path / "solutions").mkdir()
    path = tmp_path / "solutions" / "sample.py"
    previous = "(a, b) = (1, 2)\nprint(a + b)\n"
    path.write_text(previous)
    assert lc.solution("sample")[0] == previous
    lc.build_solution("sample")
    assert path.read_text() == previous
    path.write_text("(a, b) = (1, 3)\nprint(a + b)\n")
    assert lc.solution("sample")[0] != path.read_text()
    lc.build_solution("sample")
    assert "1, 2" in path.read_text()
    path.write_text("def broken(\n")
    lc.build_solution("sample")
    compile(path.read_text(), "sample", "exec")


def test_associative_array_integer_keys_and_overwrite(tmp_path):
    source, _ = lc.solution("associative_array")
    path = tmp_path / "main.py"
    path.write_text(source, encoding="utf-8")
    result = subprocess.run([sys.executable, str(path)], input="7\n0 001 7\n1 1\n0 1 0\n1 001\n1 2\n0 1000000000000000000 9\n1 1000000000000000000\n", text=True, capture_output=True, check=True)
    assert result.stdout.split() == ["7", "0", "0", "9"]


@pytest.mark.parametrize("exit_code,status", [(0, "AC"), (1, "WA"), (2, "WA"), (3, "CHECKER_ERROR")])
def test_checker_result_and_argument_order(tmp_path, monkeypatch, exit_code, status):
    stdin, expected, actual = [tmp_path / name for name in ("input", "expected", "actual")]
    stdin.write_text("1 2\n")
    expected.write_text("3\n")
    commands = []

    def run(command, **kwargs):
        commands.append(command)
        if len(commands) == 1:
            kwargs["stdout"].write(b"3\n")
            return subprocess.CompletedProcess(command, 0, stderr=b"")
        return subprocess.CompletedProcess(command, exit_code, stdout=b"", stderr=b"checker result")

    monkeypatch.setattr(subprocess, "run", run)
    result = lc.judge_case(["pypy3", "main.py"], tmp_path / "checker", stdin, expected, actual, 2)
    assert result["status"] == status
    assert commands[1][1:] == [str(stdin), str(actual), str(expected)]


def test_timeout_is_not_an_ac(tmp_path, monkeypatch):
    stdin = tmp_path / "input"
    stdin.write_text("1 2\n")

    def timeout(command, **kwargs):
        raise subprocess.TimeoutExpired(command, 1)

    monkeypatch.setattr(subprocess, "run", timeout)
    assert lc.judge_case(["pypy3"], tmp_path / "checker", stdin, tmp_path / "expected", tmp_path / "actual", 1)["status"] == "TLE"


def test_reuse_requires_official_hash_match(tmp_path):
    root, old = tmp_path / "new", tmp_path / "old"
    target = root / "sample" / "aplusb"
    source = old / "sample" / "aplusb"
    target.mkdir(parents=True)
    (source / "in").mkdir(parents=True)
    (source / "out").mkdir()
    (source / "in" / "example_00.in").write_bytes(b"1 2\n")
    (source / "out" / "example_00.out").write_bytes(b"wrong\n")
    (target / "hash.json").write_text(json.dumps({"example_00.in": lc.digest(b"1 2\n"), "example_00.out": lc.digest(b"3\n")}))
    problem = SimpleNamespace(rootdir=root, basedir=target, config={"tests": [{"name": "example.in", "number": 1}]})
    assert lc.reuse_tests(problem, old) == 1
    assert (target / "in" / "example_00.in").read_bytes() == b"1 2\n"
    assert not (target / "out" / "example_00.out").exists()
    assert lc.reuse_tests(problem, old) == 0


@pytest.mark.parametrize("name", ["aplusb", "scc", "unionfind", "convolution_mod"])
def test_solution_is_standalone(name):
    source, modules = lc.solution(name)
    compile(source, name, "exec")
    assert "from library_codex" not in source
    assert source == lc.solution(name)[0]
    if name == "aplusb":
        assert modules == []
    else:
        assert modules


@pytest.mark.parametrize("name,data,expected", [
    ("nim_product_64", "5\n0 17\n1 42\n2 2\n2 3\n3 3\n", "0 42 3 1 2"),
    ("majority_voting", "5 7\n1 2 1 2 1\n1 0 5\n1 0 4\n0 1 1\n1 0 4\n0 3 1\n1 1 5\n1 3 3\n", "1 -1 1 1 -1"),
    ("static_range_lis_query", "5 4\n3 0 2 1 4\n0 5\n1 4\n2 2\n3 5\n", "3 2 0 2"),
    ("range_linear_add_range_min", "3 4\n5 1 3\n1 0 3\n0 1 3 2 -4\n1 0 3\n1 2 3\n", "1 -1 3"),
    ("range_add_range_min", "3 4\n5 1 3\n1 0 3\n0 1 3 -4\n1 0 3\n1 0 1\n", "1 -3 5"),
    ("static_range_sum_with_upper_bound", "5 4\n5 2 5 1 3\n0 5 3\n1 4 5\n2 2 100\n0 5 0\n", "3 6 3 8 0 0 0 0"),
    ("common_interval_decomposition_tree", "1\n0\n", "1 -1 0 0 linear"),
    ("vertex_add_range_contour_sum_on_tree", "2 3\n1 2\n0 1\n1 0 1 2\n0 1 5\n1 0 0 2\n", "2 8"),
    ("vertex_get_range_contour_add_on_tree", "2 4\n1 2\n0 1\n0 0 1 2 5\n1 0\n1 1\n0 1 0 1 -2\n", "1 7"),
    ("range_chmin_chmax_add_range_sum", "3 4\n1 4 9\n0 0 3 5\n1 0 2 3\n2 1 3 -1\n3 0 3\n", "10"),
    ("static_range_mode_query", "5 2\n1 2 2 1 3\n0 4\n1 5\n", "1 2 2 2"),
    ("unionfind_with_potential", "3 5\n0 1 0 5\n0 2 1 4\n1 2 0\n0 2 0 8\n1 0 2\n", "1 1 9 0 998244344"),
    ("unionfind_with_potential_non_commutative_group", "2 3\n0 1 0 1 3 0 1\n1 1 0\n1 0 1\n", "1 1 3 0 1 1 998244350 0 1"),
    ("characteristic_polynomial", "2\n1 2\n3 4\n", "998244351 998244348 1"),
    ("matrix_det_arbitrary_mod", "2 6\n1 2\n3 4\n", "4"),
    ("hafnian_of_matrix", "4\n0 1 1 1\n1 0 1 1\n1 1 0 1\n1 1 1 0\n", "3"),
    ("pfaffian_of_matrix", "1\n0 7\n998244346 0\n", "7"),
    ("matrix_product", "2 3 1\n1 2 3\n4 5 6\n7\n8\n9\n", "50 122"),
    ("pow_of_matrix", "2 5\n1 1\n1 0\n", "8 5 5 3"),
    ("sparse_matrix_det", "2 3\n0 0 2\n0 1 3\n1 1 5\n", "10"),
    ("assignment", "2\n1 8\n5 2\n", "3 0 1"),
    ("biconnected_components", "1 0\n", "1 1 0"),
    ("three_edge_connected_components", "2 3\n0 1\n0 1\n0 1\n", "1 2 0 1"),
    ("incremental_scc", "2 2\n2 3\n0 1\n1 0\n", "0 6"),
    ("general_weighted_matching", "3 3\n0 1 1\n1 2 4\n0 2 9\n", "1 9 0 2"),
    ("counting_spanning_tree_directed", "3 4 0\n0 1\n0 1\n1 2\n0 2\n", "4"),
    ("counting_spanning_tree_undirected", "3 3\n0 1\n1 2\n2 0\n", "3"),
    ("rectangle_sum", "3 4\n0 0 2\n1 1 3\n1 1 5\n0 0 1 1\n1 1 2 2\n0 0 2 2\n2 2 3 3\n", "2 8 10 0"),
    ("point_add_rectangle_sum", "1 4\n0 0 2\n1 0 0 1 1\n0 0 0 5\n1 0 0 1 1\n1 1 0 2 1\n", "2 7 0"),
    ("rectangle_add_point_get", "1 4\n0 0 1 1 2\n1 0 0\n0 0 0 2 2 5\n1 0 0\n1 1 1\n", "2 7 5"),
    ("static_rectangle_add_rectangle_sum", "1 3\n0 0 2 3 998244352\n0 0 2 3\n0 0 1 1\n2 3 3 4\n", "998244347 998244352 0"),
    ("min_cost_b_flow", "0 0\n", "0"),
    ("min_cost_b_flow", "2 0\n1\n-1\n", "infeasible"),
    ("static_convex_hull", "3\n0\n3\n1 2\n1 2\n1 2\n3\n0 0\n1 0\n2 0\n", "0 1 1 2 2 0 0 2 0"),
    ("sort_points_by_argument", "5\n-1 0\n0 1\n1 0\n0 0\n0 -1\n", "0 -1 0 0 1 0 0 1 -1 0"),
    ("gcd_of_gaussian_integers", "2\n0 0 0 0\n3 4 0 0\n", "0 0 3 4"),
    ("closest_pair", "2\n3\n2 2\n2 2\n9 9\n3\n0 0\n10 0\n11 0\n", "0 1 1 2"),
    ("furthest_pair", "2\n3\n2 2\n2 2\n2 2\n3\n0 0\n10 0\n11 0\n", "0 1 0 2"),
    ("many_aplusb", "2\n0 0\n1000000000000000000 1000000000000000000\n", "0 2000000000000000000"),
    ("tree_decomposition_width_2", "p tw 1 0\n", "s td 1 2 1 b 1 1"),
    ("st_numbering", "2\n3 2 0 2\n0 1\n1 2\n3 2 0 1\n0 1\n1 2\n", "Yes 0 1 2 No"),
    ("manhattanmst", "1\n-100 200\n", "0"),
    ("k_shortest_walk", "2 2 0 1 4\n0 1 3\n1 1 2\n", "3 5 7 9"),
    ("min_plus_convolution_concave_arbitrary", "4 3\n5 7 7 4\n4 -2 9\n", "9 3 5 5 2 13"),
    ("many_aplusb_128bit", "2\n-10000000000000000000000000000000000000 1\n-7 7\n", "-9999999999999999999999999999999999999 0"),
    ("addition_of_big_integers", "4\n99999999999999999999 1\n-100000000000000000000 1\n-7 7\n-7 -8\n", "100000000000000000000 -99999999999999999999 0 -15"),
    ("addition_of_hex_big_integers", "4\nFFFFFFFFFFFFFFFFFFFF 1\n-100000000000000000000 1\n-A A\n-A -F\n", "100000000000000000000 -FFFFFFFFFFFFFFFFFFFF 0 -19"),
    ("counting_eulerian_circuits", "5 4\n0 1\n0 1\n1 0\n1 0\n", "2"),
    ("convolution_mod_1000000007", "2 3\n1 2\n3 4 5\n", "3 10 13 10"),
    ("convolution_mod_1000000007",
     "61 61\n" + (" ".join(["1000000006"] * 61) + "\n") * 2,
     " ".join(map(str, list(range(1, 62)) + list(range(60, 0, -1))))),
    ("factorial", "5\n0\n1\n10\n998244351\n998244352\n", "1 1 3628800 1 998244352"),
    ("sharp_p_subset_sum", "3 4\n1 1 2\n", "2 2 2 1"),
    ("minimum_enclosing_circle", "3\n0 0\n1 0\n2 0\n", "101"),
    ("conversion_from_monomial_basis_to_newton_basis", "3\n2 3 1\n1 2 99\n", "6 6 1"),
    ("conversion_from_monomial_basis_to_newton_basis", "0\n\n\n", ""),
    ("mul_modp_convolution", "2\n1 2\n3 4\n", "13 8"),
    ("frequency_table_of_tree_distance", "4\n0 1\n1 2\n2 3\n", "3 2 1"),
    ("frequency_table_of_tree_distance", "1\n", ""),
    ("directedmst", "3 4 0\n0 1 5\n0 2 9\n1 2 1\n2 1 1\n", "6 0 0 1"),
    ("directedmst", "1 0 0\n", "0 0"),
    ("enumerate_primes", "30 3 1\n", "10 3 3 11 19"),
    ("enumerate_primes", "1 1 0\n", "0 0"),
    ("sum_of_exponential_times_polynomial", "2 1 4\n", "34"),
    ("sum_of_exponential_times_polynomial", "0 0 1\n", "1"),
    ("sum_of_exponential_times_polynomial", "1 0 1000000000000000000\n", "716070898"),
    ("sum_of_exponential_times_polynomial_limit", "2 1\n", "2"),
    ("sum_of_exponential_times_polynomial_limit", "0 0\n", "1"),
    ("sum_of_totient_function", "1\n", "1"),
    ("sum_of_totient_function", "10\n", "32"),
    ("counting_primes", "100\n", "25"),
    ("counting_squarefrees", "100\n", "61"),
    ("static_range_inversions_query", "5 4\n3 1 2 2 0\n0 5\n1 4\n2 2\n2 5\n", "7 0 0 2"),
    ("bipartite_edge_coloring", "2 2 0\n", "0"),
    ("persistent_range_affine_range_sum", "4 6\n1 2 3 4\n0 -1 1 4 2 1\n1 0 -1 2 4\n2 1 1 4\n2 0 0 4\n2 -1 0 4\n2 1 0 4\n", "12 22 10 13"),
    ("consecutive_terms_of_linear_recurrent_sequence", "2 10 5\n0 1\n1 1\n", "55 89 144 233 377"),
    ("multiplication_of_big_integers", "3\n-123 456\n0 -9\n99 99\n", "-56088 0 9801"),
    ("count_points_in_triangle", "3\n0 0\n4 0\n0 4\n5\n1 1\n1 1\n2 2\n0 1\n5 5\n3\n0 1 2\n2 1 0\n0 0 2\n", "2 2 0"),
    ("mul_mod2n_convolution", "2\n0 1 1 0\n0 0 1 1\n", "1 0 2 1"),
    ("discrete_logarithm_fixed_mod", "17 3 4\n13\n1\n16\n3\n", "4 0 8 1"),
    ("chromatic_polynomial", "3 3\n0 1\n1 2\n2 0\n", "0 2 998244350 1"),
    ("incremental_minimum_spanning_forest", "3 4\n0 1 5\n1 2 8\n0 2 3\n0 1 9\n", "-1 -1 1 3"),
    ("multiplication_of_hex_big_integers", "3\n-AB 10\n0 -F\nFF FF\n", "-AB0 0 FE01"),
    ("bipartite_edge_coloring", "1 1 3\n0 0\n0 0\n0 0\n", "3 0 1 2"),
    ("counting_primes", "1\n", "0"),
    ("minimum_diameter_spanning_tree", "3 3\n0 1 7\n2 1 5\n2 0 4\n", "9 1 2"),
    ("minimum_diameter_spanning_tree", "1 0\n", "0"),
    ("multivariate_convolution", "0\n\n998244352\n998244352\n", "1"),
    ("multivariate_convolution", "2\n2 3\n1 2 3 4 5 6\n0 1 0 0 0 0\n", "0 1 0 3 0 5"),
    ("multivariate_convolution_cyclic", "7 0\n\n3\n5\n", "1"),
    ("multivariate_convolution_cyclic", "7 2\n2 3\n1 2 3 4 5 6\n0 1 0 0 0 0\n", "2 1 4 3 6 5"),
])
def test_driver_input_output_contracts(tmp_path, name, data, expected):
    source, _ = lc.solution(name)
    assert "from library_codex" not in source
    path = tmp_path / "main.py"
    path.write_text(source, encoding="utf-8")
    result = subprocess.run([sys.executable, str(path)], input=data, text=True,
                            capture_output=True, check=True, cwd=tmp_path, timeout=10)
    assert result.stdout.split() == expected.split()


@pytest.mark.parametrize("name", ["dirichlet_convolution_and_prefix_sums", "dirichlet_inverse_and_prefix_sums"])
def test_dirichlet_driver_chunk_boundaries(tmp_path, name):
    from math import isqrt

    source, _ = lc.solution(name)
    assert "from library_codex" not in source
    path = tmp_path / "main.py"
    path.write_text(source, encoding="utf-8")
    mod = 998244353
    coefficient = 123456789
    rng = random.Random(605329)
    sizes = (1, 4, 4095**2, 4096**2, 4097**2, 16)
    lines = [str(len(sizes))]
    expected = []
    for n in sizes:
        square = isqrt(n)
        count = square + n // (square + 1)
        values = [i if i <= square else n // (count + 1 - i) for i in range(1, count + 1)]
        lines.append(str(n))
        if "convolution" in name:
            lines.append(" ".join("1" for _ in values))
            answer = [rng.randrange(mod) for _ in values]
            lines.append("\t".join("+" + str(v) for v in answer))
        else:
            lines.append(" ".join(str(1 if v == 1 else coefficient + 1) for v in values))
            sums = []
            term = 1
            total = 0
            for _ in range(n.bit_length()):
                total = (total + term) % mod
                sums.append(total)
                term = term * (-coefficient) % mod
            answer = [sums[v.bit_length() - 1] for v in values]
        expected.append(" ".join(map(str, answer)))
    data = "\r\n".join(lines)
    result = subprocess.run([sys.executable, str(path)], input=data, text=True,
                            capture_output=True, check=True, cwd=tmp_path, timeout=30)
    assert result.stdout == "\n".join(expected) + "\n"


@pytest.mark.parametrize("name", [
    "point_set_range_composite_large_array",
    "range_affine_range_sum_large_array",
    "range_set_range_composite",
])
def test_affine_drivers_against_direct_simulation(tmp_path, name):
    source, _ = lc.solution(name)
    assert "from library_codex" not in source
    path = tmp_path / "main.py"
    path.write_text(source, encoding="utf-8")
    rng = random.Random(109731)
    mod = 998244353
    for n in (1, 7, 16, 31):
        coordinates = list(range(n + 1))
        if name.endswith("large_array"):
            coordinates = [i * (10**9 // n) for i in range(n + 1)]
        values = [(1, 0)] * n
        if name == "range_set_range_composite":
            values = [(rng.randrange(mod), rng.randrange(mod)) for _ in range(n)]
        totals = [0] * n
        lines = [f"{coordinates[-1]} 200"]
        if name == "range_set_range_composite":
            lines.extend(f"{a} {b}" for a, b in values)
        expected = []
        for step in range(200):
            left = rng.randrange(n)
            right = rng.randrange(left + 1, n + 1)
            if step < 10 or step % 3 == 0:
                x = rng.randrange(mod)
                if name == "range_affine_range_sum_large_array":
                    lines.append(f"1 {coordinates[left]} {coordinates[right]}")
                    expected.append(sum(totals[left:right]) % mod)
                else:
                    lines.append(f"1 {coordinates[left]} {coordinates[right]} {x}")
                    for a, b in values[left:right]:
                        x = (a * x + b) % mod
                    expected.append(x)
            else:
                a = rng.choice((0, 1, mod - 1, rng.randrange(mod)))
                b = rng.randrange(mod)
                if name == "point_set_range_composite_large_array":
                    lines.append(f"0 {coordinates[left]} {a} {b}")
                    values[left] = a, b
                elif name == "range_affine_range_sum_large_array":
                    lines.append(f"0 {coordinates[left]} {coordinates[right]} {a} {b}")
                    for i in range(left, right):
                        totals[i] = (a * totals[i] + b * (coordinates[i + 1] - coordinates[i])) % mod
                else:
                    lines.append(f"0 {left} {right} {a} {b}")
                    values[left:right] = [(a, b)] * (right - left)
        result = subprocess.run([sys.executable, str(path)], input="\n".join(lines) + "\n",
                                text=True, capture_output=True, check=True, cwd=tmp_path, timeout=10)
        assert list(map(int, result.stdout.split())) == expected
