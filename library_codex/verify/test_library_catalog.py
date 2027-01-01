import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "build_library_catalog.py"
CATALOG_PATH = ROOT / "library-catalog.json"
SPEC = importlib.util.spec_from_file_location("build_library_catalog", SCRIPT)
CATALOG = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CATALOG)


def load_catalog():
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def test_algorithm_examples_and_bundles(tmp_path):
    modules = [m for m in load_catalog()["modules"] if m["category"] == "algorithm"]
    assert modules
    for module in modules:
        name = module["name"]
        assert module["article"], name
        article = module["article"]["markdown"]
        examples = re.findall(r"```python\n(.*?)```", article, re.S)
        assert examples and "## 使い方" in article, name
        example = "\n".join(examples)
        exec(compile(example, name + ".md", "exec"), {})
        code = re.sub(r"^from library_codex\.[^\n]+", "", example, flags=re.M)
        path = tmp_path / (name + ".py")
        path.write_text(module["standaloneCode"] + "\n" + code, encoding="utf-8")
        subprocess.run([sys.executable, "-I", str(path)], cwd=tmp_path, check=True, timeout=30)


@pytest.mark.parametrize("name", [
    "string_sequence.EditDistance",
    "fps.SparseFormalPowerSeries",
    "number_theory.LinearDiophantine",
    "optimization.MoWithUpdates",
    "shortest_path.DifferenceConstraints",
    "shortest_path.ImplicitDijkstra",
    "convolution.OrderedConvolution",
    "convolution.MaxMinConvolution",
    "optimization.FixedSizeSubsetSum",
    "optimization.BoundedKnapsack",
    "optimization.KnapsackMeetInMiddle",
    "string.PalindromePartition",
    "string.AhoCorasickLinks",
    "string.Manacher",
    "string_sequence.ConcatenationOrder",
    "graph_matching.Hungarian",
    "graph_flow.MinCostBFlow",
    "number_theory.BigIntegerDivision",
    "number_theory.BigIntegerMultiplication",
    "geometry.ConvexHull",
    "segment_tree.RangeLinearAddRangeMin",
    "graph_enumeration.ChromaticNumber",
    "spatial_structure.UnionRectangle",
    "graph_matching.BipartiteMatching",
    "combinatorics.BinomialQueries",
    "combinatorics.PermutationConstruction",
    "string.LongestCommonSubsequence",
    "ordered_set.IntervalMap",
    "spatial_structure.PrioritySearchTree",
    "range_query.OfflineRangeKth",
    "range_query.OfflineRangeDistinct",
    "range_query.StaticRangeDistinct",
    "range_query.StaticRangeMode",
    "sequence_structure.PersistentDeque",
    "tree.PersistentLinkCutTree",
    "ordered_set.RetroactivePriorityQueue",
    "polynomial.PolynomialMatrixRecurrence",
    "fps.SparseCoefficient",
    "linear_algebra.Frobenius",
    "algorithm.IntegerInput",
])
def test_reference_expansion_article_and_bundle(name, tmp_path):
    module = module_by_path(load_catalog(), "library_codex." + name)
    article = module["article"]["markdown"]
    examples = re.findall(r"```python\n(.*?)```", article, re.S)
    assert examples
    for index, example in enumerate(examples):
        code = "\n".join(line for line in example.splitlines() if not line.startswith("from library_codex."))
        path = tmp_path / (str(index) + ".py")
        path.write_text(module["standaloneCode"] + "\n" + code, encoding="utf-8")
        result = subprocess.run([sys.executable, "-I", str(path)], cwd=tmp_path, capture_output=True, text=True)
        assert result.returncode == 0, result.stderr
    for symbol in module["functions"]:
        assert symbol["name"] and symbol["returnDescription"] and "O(" in symbol["complexity"]
    symbols = module["functions"] + [method for cls in module["classes"] for method in cls["methods"]]
    assert all(symbol["returnFormat"] not in {"list", "dict", "tuple", "set", "iterator"} for symbol in symbols)


@pytest.mark.parametrize("force", [False, True])
def test_full_regeneration_writes_even_with_unchanged_fingerprints(tmp_path, monkeypatch, force):
    output = tmp_path / "catalog.json"
    data = {"sourceFingerprint": "source", "generatorFingerprint": "generator", "modules": []}
    output.write_text(json.dumps(data), encoding="utf-8")
    written = []
    monkeypatch.setattr(CATALOG, "build_catalog", lambda *args, **kwargs: (data, 0))
    monkeypatch.setattr(CATALOG, "write_catalog_atomic", lambda path, value, root: written.append(value))
    monkeypatch.setattr(sys, "argv", [str(SCRIPT), "--output", str(output)] + (["--full"] if force else []))
    CATALOG.main()
    assert written == ([data] if force else [])


def test_input_hash_ignores_platform_line_endings(tmp_path):
    path = tmp_path / "source.py"
    path.write_bytes(b"value = 1\nother = 2\n")
    expected = CATALOG.hash_paths([path], tmp_path)
    path.write_bytes(b"value = 1\r\nother = 2\r\n")
    assert CATALOG.hash_paths([path], tmp_path) == expected
    path.write_bytes(b"value = 3\r\nother = 2\r\n")
    assert CATALOG.hash_paths([path], tmp_path) != expected


def module_by_path(data, module_path):
    return next(module for module in data["modules"] if module["modulePath"] == module_path)


def test_constructor_uses_class_complexity_metadata():
    key = "sample/Tree.py"
    overrides = {key: {"Tree": "O(N)", "Other": "O(N log N)"}}
    infer = CATALOG.infer_complexity
    assert infer("__init__", "Tree", "", {}, {}, key, overrides) == "O(N)"
    assert infer("__init__", "Other", "", {}, {}, key, overrides) == "O(N log N)"
    assert infer("query", "Tree", "O(log N)", {}, {}, key, overrides) == "O(log N)"
    overrides[key]["Tree.__init__"] = "O(N + M)"
    assert infer("__init__", "Tree", "", {}, {}, key, overrides) == "O(N + M)"


@pytest.mark.parametrize("module_name, function_name, offset", [
    ("Langford", "langford", 1),
    ("Skolem", "skolem", 0),
])
def test_pairing_catalog_and_standalone(module_name, function_name, offset, tmp_path):
    module = module_by_path(load_catalog(), "library_codex.combinatorics." + module_name)
    assert [item["name"] for item in module["functions"]] == [function_name]
    symbol = module["functions"][0]
    assert symbol["signature"] == function_name + "(n, hooked=False)"
    assert symbol["returnFormat"] == "list[int] | None"
    assert "穴も距離に数える" in symbol["returnDescription"]
    assert symbol["complexity"].startswith("O(n)")
    assert "## 構築方法" in module["article"]["markdown"]
    assert module["bundledDependencies"] == (
        ["library_codex.combinatorics.Langford"] if offset == 0 else []
    )
    code = module["standaloneCode"] + f"""
for n in range(1, 100):
    for hooked in (False, True):
        result = {function_name}(n, hooked)
        expected = n % 4 in ((1, 2) if hooked else (0, 3)) if {offset} else n % 4 in ((2, 3) if hooked else (0, 1))
        assert (result is not None) == expected
        if result is None:
            continue
        assert len(result) == 2*n + hooked
        positions = [[] for _ in range(n+1)]
        for i, value in enumerate(result):
            positions[value].append(i)
        assert positions[0] == ([2*n-1] if hooked else [])
        for k in range(1, n+1):
            assert len(positions[k]) == 2
            assert positions[k][1] - positions[k][0] == k + {offset}
"""
    result = subprocess.run(
        [sys.executable, "-I", "-c", code], cwd=tmp_path,
        text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    assert result.returncode == 0, result.stdout


def test_library_catalog_is_current():
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--check"],
        cwd=ROOT.parent,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    assert result.returncode == 0, result.stdout


def test_big_integer_division_catalog_and_standalone(tmp_path):
    module = module_by_path(load_catalog(), "library_codex.number_theory.BigIntegerDivision")
    assert [item["name"] for item in module["functions"]] == ["divide_decimal", "divide_hex"]
    assert module["bundledDependencies"] == []
    for symbol in module["functions"]:
        assert "整数除算時間" in symbol["complexity"]
        assert "多項式" not in symbol["complexity"]
        assert [part["name"] for part in symbol["returnParts"]] == ["商", "余り"]
    code = module["standaloneCode"] + """
import sys
sys.set_int_max_str_digits(640)
assert divide_decimal('-17', '5') == ('-4', '3')
assert divide_decimal('-17', '5', trunc=True) == ('-3', '-2')
assert divide_hex('-ff', '10', trunc=True) == ('-F', '-F')
assert divide_hex('ff', '10') == ('F', 'F')
assert divide_decimal('1' + '0' * 10000, '1' + '0' * 5000) == ('1' + '0' * 5000, '0')
assert sys.get_int_max_str_digits() == 640
"""
    result = subprocess.run([sys.executable, "-I", "-c", code], cwd=tmp_path,
                            text=True, capture_output=True, timeout=20)
    assert result.returncode == 0, result.stderr


def test_sortable_array_catalog_and_standalone(tmp_path):
    module = module_by_path(load_catalog(), "library_codex.sequence_structure.SortableArray")
    cls = module["classes"][0]
    assert cls["name"] == "SortableArray"
    methods = {item["name"]: item for item in cls["methods"]}
    assert {"get", "set", "sort", "prod", "all_prod", "tolist"} <= methods.keys()
    assert methods["get"]["returnFormat"] == "tuple[int, object]"
    assert methods["__repr__"]["returnFormat"] == "str"
    assert methods["__len__"]["returnFormat"] == "int"
    assert "半開区間" in methods["sort"]["description"]
    assert "期待" in methods["sort"]["complexity"]
    assert "再帰は使わない" in module["article"]["markdown"]
    code = module["standaloneCode"] + """
data = SortableArray(lambda a,b:a+b, '', [(3,'C'), (1,'A'), (2,'B')])
data.sort(0,3)
assert data.prod(0,3) == 'ABC'
data.sort(0,2,True)
assert data.tolist() == [(2,'B'), (1,'A'), (3,'C')]
data.set(1,4,'D')
assert data.get(1) == (4,'D')
assert data.all_prod() == 'BDC'
"""
    result = subprocess.run([sys.executable, "-I", "-c", code], cwd=tmp_path,
                            text=True, capture_output=True, timeout=20)
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize("module_path,class_name,code", [
    ("tree.TreePathCompositeSum", "TreePathCompositeSum", """
tree = TreePathCompositeSum([1,2,3], [(0,1,2,1),(1,2,3,4)])
assert tree.query(0) == 33
assert tree.query(1) == 18
tree.set(2,5)
assert tree.query(0) == 45
tree.set_edge(0,1,0)
assert tree.query(0) == 22
"""),
    ("spatial_structure.RectangleAffineSum", "RectangleAffineSum", """
tree = RectangleAffineSum([(0,0,2),(1,0,3),(0,1,None)])
tree.apply(0,2,0,2,2,1)
assert tree.sum(0,2,0,2) == 12
tree.set(2,4)
assert tree.sum(0,1,0,2) == 9
tree.set(0,None)
assert tree.tolist() == [None,7,4]
"""),
])
def test_tree_sum_and_rectangle_affine_catalog_bundles(tmp_path, module_path, class_name, code):
    module = module_by_path(load_catalog(), "library_codex." + module_path)
    cls = next(item for item in module["classes"] if item["name"] == class_name)
    methods = {item["name"]: item for item in cls["methods"]}
    assert methods["set"]["returnFormat"] == "None"
    assert methods["tolist"]["returnFormat"].startswith("list[")
    assert methods["__repr__"]["returnFormat"] == "str"
    assert "## 使い方" in module["article"]["markdown"]
    assert "from library_codex" not in module["standaloneCode"]
    result = subprocess.run([sys.executable, "-I", "-c", module["standaloneCode"] + code],
                            cwd=tmp_path, text=True, capture_output=True, timeout=20)
    assert result.returncode == 0, result.stderr


def test_catalog_schema_has_explicit_symbol_names_and_live_counts():
    data = load_catalog()
    assert data["schemaVersion"] == 2
    assert data["textFormat"] == "markdown+tex"
    assert data["sourceRevision"]
    assert len(data["sourceFingerprint"]) == 64
    assert data["stats"]["modules"] == len(data["modules"])
    assert data["stats"]["articles"] == sum(
        module["article"] is not None for module in data["modules"]
    )
    assert data["stats"]["functions"] == sum(
        len(module["functions"]) for module in data["modules"]
    )
    assert data["stats"]["classes"] == sum(
        len(module["classes"]) for module in data["modules"]
    )
    assert data["stats"]["methods"] == sum(
        len(class_item["methods"])
        for module in data["modules"]
        for class_item in module["classes"]
    )
    for module in data["modules"]:
        assert module["name"]
        assert module["modulePath"]
        assert module["sourceCode"]
        assert module["standaloneCode"]
        if module["article"] is not None:
            assert module["article"]["title"]
            assert "## 主な機能" in module["article"]["markdown"]
            assert module["article"]["sourcePath"].startswith(
                "library_codex/docs/articles/"
            )
        for symbol in module["functions"]:
            assert symbol["name"]
            assert symbol["signature"].split("(", 1)[0] == symbol["name"]
        for class_item in module["classes"]:
            assert class_item["name"]
            assert class_item["constructor"]
            assert class_item["constructorCreates"]
            assert not class_item["constructorCreates"].startswith("初期化した ")
            for method in class_item["methods"]:
                assert method["name"]
                assert method["signature"].split("(", 1)[0] == method["name"]


def test_range_query_extensions_catalog_and_standalone(tmp_path):
    data = load_catalog()
    weighted = module_by_path(data, "library_codex.range_query.WeightedWaveletMatrix")
    cls = weighted["classes"][0]
    method = next(item for item in cls["methods"] if item["name"] == "count_sum_lt")
    assert method["returnFormat"] == "tuple[int, number]"
    assert "count" in method["returnDescription"] and "weights" in method["returnDescription"]
    assert method["complexity"].startswith("O(log S)")
    linear = module_by_path(data, "library_codex.segment_tree.RangeLinearAddRangeMin")
    assert "## 仕組み" in linear["article"]["markdown"]
    assert "infinity" not in linear["classes"][0]["constructor"]
    code = weighted["standaloneCode"] + "\n" + linear["standaloneCode"] + """
wm = WeightedWaveletMatrix([5, 2, 2], [7, -1, 4])
assert wm.count_sum_lt(0, 3, 3) == (2, 3)
tree = RangeLinearAddRangeMin([5, 1, 3, 8])
tree.add(1, 4, 2, -4)
assert tree.tolist() == [5, -1, 3, 10]
assert tree.query(0, 3) == -1
assert tree.argmin(0, 3) == 1
"""
    result = subprocess.run([sys.executable, "-I", "-c", code], cwd=tmp_path,
                            text=True, capture_output=True, timeout=10)
    assert result.returncode == 0, result.stderr


def test_authored_articles_cover_new_modules_and_reference_examples():
    CATALOG.load_configuration(ROOT)
    documents = CATALOG.validate_article_coverage(ROOT)
    assert ("range_query", "WeightedWaveletMatrix") in documents
    assert ("range_query", "StaticRangeDistinct") in documents
    assert ("graph_connectivity", "BridgeForest") in documents
    assert ("tree", "AuxiliaryTree") in documents
    assert ("tree", "CentroidDecomposition") in documents

    data = load_catalog()
    articles = {
        module["name"]: module["article"]
        for module in data["modules"] if module["article"] is not None
    }
    assert "original_vertices[i]" in articles["AuxiliaryTree"]["markdown"]
    assert "tree = [[1, 2], [0, 3, 4], [0], [1], [1]]" in articles["AuxiliaryTree"]["markdown"]
    assert "## 返り値\n\n- `original_vertices[i]`" in articles["AuxiliaryTree"]["markdown"]
    assert "## 注意点\n\n- " in articles["AuxiliaryTree"]["markdown"]
    assert "CentroidDistanceFenwick" in articles["CentroidDecomposition"]["markdown"]
    centroid_article = articles["CentroidDecomposition"]["markdown"]
    assert "`tree_centroid(tree)` —" in centroid_article
    assert "`CentroidDecomposition(tree)` —" in centroid_article
    assert "`CentroidDistanceFenwick(tree, values)` —" in centroid_article
    assert "同じclassのmethod" not in centroid_article
    assert "subclassではありません" not in centroid_article
    assert "目的の異なる三つの入口" not in articles["CentroidDecomposition"]["markdown"]
    assert "range_sum" in articles["WeightedWaveletMatrix"]["markdown"]


def test_article_returns_and_notes_use_bullets(tmp_path):
    article = tmp_path / "Example.md"
    article.write_text(
        "# Example\n\n## 主な機能\n\n説明。\n\n## 返り値\n\n文章で連結する。\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="must use bullets"):
        CATALOG.parse_article(article)

    article.write_text(
        "# Example\n\n## 主な機能\n\nこのmoduleには目的の異なる三つの入口があります。\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="ambiguous API entry phrase"):
        CATALOG.parse_article(article)

    article.write_text(
        "# Example\n\n## 主な機能\n\n- function `solve(values)` — 値を求める。\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="must start with the signature"):
        CATALOG.parse_article(article)

    article.write_text(
        "# Example\n\n## 主な機能\n\n"
        "`solve(values)`は同じclassのmethodではありません。\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="negative structural explanation"):
        CATALOG.parse_article(article)

    article.write_text(
        "# Example\n\n## 主な機能\n\n区間の包含関係はAPI表を参照。\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="state the needed behavior locally"):
        CATALOG.parse_article(article)


def test_centroid_decomposition_classes_have_distinct_roles():
    data = load_catalog()
    module = module_by_path(data, "library_codex.tree.CentroidDecomposition")
    classes = {item["name"]: item for item in module["classes"]}

    decomposition = classes["CentroidDecomposition"]
    distance_query = classes["CentroidDistanceFenwick"]
    assert "頂点値の更新や総和は扱わない" in decomposition["description"]
    assert "内部隣接list" in next(
        method for method in decomposition["methods"] if method["name"] == "add_edge"
    )["returnDescription"]
    assert "点更新" in distance_query["description"]
    debug = next(method for method in distance_query["methods"] if method["name"] == "tolist")
    assert debug["returnFormat"] == "list[number]"
    assert "result[v]" in debug["returnDescription"]


def test_catalog_range_assignment_and_compressed_coordinate_articles():
    data = load_catalog()
    module = module_by_path(data, "library_codex.segment_tree.RangeAssignSegTree")
    methods = {method["name"]: method for method in module["classes"][0]["methods"]}
    assert methods["assign"]["returnFormat"] == "None"
    assert "[left, right)" in methods["assign"]["description"]
    assert "op(value, current)" in methods["add"]["description"]
    assert "T" in methods["assign"]["complexity"]
    assert "O(N)" in methods["tolist"]["complexity"]
    namespace = {}
    exec(module["standaloneCode"], namespace)
    tree = namespace["RangeAssignSegTree"](lambda a, b: a + b, 0, [1, 2, 3])
    tree.assign(0, 2, 7)
    assert tree.tolist() == [7, 7, 3]
    assert tree.prod(0, 3) == 17
    lazy = module_by_path(data, "library_codex.segment_tree.LazySegTree")
    assert "元の座標幅ではなく葉の個数" in lazy["article"]["markdown"]
    assert module_by_path(data, "library_codex.segment_tree.SegTree")["article"]
    for name in ("SegTree", "LazySegTree", "RangeAssignSegTree"):
        item = module_by_path(data, "library_codex.segment_tree." + name)
        article = item["article"]["markdown"]
        examples = re.findall(r"```python\n(.*?)\n```", article, re.S)
        assert examples
        for example in examples:
            namespace = {}
            exec(item["standaloneCode"], namespace)
            exec(compile(example, name + ".md", "exec"), namespace)


def test_catalog_graph_enumeration_and_steiner_articles():
    data = load_catalog()
    paths = ("graph_enumeration.ChromaticNumber", "graph_enumeration.EnumerateCliques",
             "graph_enumeration.MaximumIndependentSet", "graph_enumeration.CountC4PerEdge",
             "graph_enumeration.GraphProperties", "graph_spanning.MinimumSteinerTree")
    for path in paths:
        module = module_by_path(data, "library_codex." + path)
        examples = re.findall(r"```python\n(.*?)\n```", module["article"]["markdown"], re.S)
        assert examples
        namespace = {}
        exec(module["standaloneCode"], namespace)
        for example in examples:
            exec(compile(example, path + ".md", "exec"), {})
            body = "\n".join(line for line in example.splitlines() if not line.startswith("from library_codex."))
            exec(compile(body, path + "-standalone.md", "exec"), namespace)
        for symbol in module["functions"]:
            assert symbol["name"] and symbol["complexity"]
    module = module_by_path(data, "library_codex.graph_enumeration.ChromaticNumber")
    assert {s["name"]: s["returnFormat"] for s in module["functions"]} == {
        "chromatic_number": "int", "chromatic_number_from_edges": "int",
        "minimum_vertex_coloring": "list[int]",
    }
    module = module_by_path(data, "library_codex.graph_spanning.MinimumSteinerTree")
    symbol = next(s for s in module["functions"] if s["name"] == "minimum_steiner_tree")
    assert [part["name"] for part in symbol["returnParts"]] == ["cost", "edge_ids"]


def test_catalog_decomposition_spanning_and_walk_articles():
    data = load_catalog()
    paths = ("graph_connectivity.TreeDecompositionWidth2", "graph_connectivity.STNumbering",
             "graph_spanning.MinimumSpanningTree", "shortest_path.KShortestWalks")
    for path in paths:
        module = module_by_path(data, "library_codex." + path)
        examples = re.findall(r"```python\n(.*?)\n```", module["article"]["markdown"], re.S)
        assert examples
        namespace = {}
        exec(module["standaloneCode"], namespace)
        for example in examples:
            exec(compile(example, path + ".md", "exec"), {})
            body = "\n".join(line for line in example.splitlines() if not line.startswith("from library_codex."))
            exec(compile(body, path + "-standalone.md", "exec"), namespace)
        assert all(symbol["name"] and symbol["complexity"] for symbol in module["functions"])
    module = module_by_path(data, "library_codex.graph_connectivity.TreeDecompositionWidth2")
    assert [part["name"] for part in module["functions"][0]["returnParts"]] == ["bags", "parent"]
    module = module_by_path(data, "library_codex.graph_spanning.MinimumSpanningTree")
    symbols = {symbol["name"]: symbol for symbol in module["functions"]}
    assert [part["name"] for part in symbols["manhattan_mst"]["returnParts"]] == ["cost", "pairs"]
    assert len(symbols["second_spanning_tree"]["returnParts"]) == 6


def test_catalog_deque_and_tree_order_articles():
    data = load_catalog()
    for path in ("sequence_structure.Deque", "tree.ZeroOneTree"):
        module = module_by_path(data, "library_codex." + path)
        examples = re.findall(r"```python\n(.*?)\n```", module["article"]["markdown"], re.S)
        assert examples
        for example in examples:
            exec(compile(example, path + ".md", "exec"), {})
        namespace = {}
        exec(module["standaloneCode"], namespace)
        if path.endswith("Deque"):
            queue = namespace["Deque"]([3, 4])
            queue.appendleft(2)
            queue[-1] = 5
            assert queue.tolist() == [2, 3, 5]
            methods = {item["name"]: item for item in module["classes"][0]["methods"]}
            assert methods["__getitem__"]["complexity"] == "O(1)"
        else:
            function = next(item for item in module["functions"] if item["name"] == "min_block_inversions")
            assert [part["name"] for part in function["returnParts"]] == ["cost", "order"]
            assert namespace["min_block_inversions"]([0], [0], [0], return_order=True) == (0, [0])


def test_catalog_f2_solutions_xor_intersection_and_rectangles():
    data = load_catalog()
    matrix = module_by_path(data, "library_codex.linear_algebra.F2Matrix")
    solve = next(method for method in matrix["classes"][0]["methods"] if method["name"] == "solve")
    assert solve["returnFormat"] == "tuple[int, list[int]] | None"
    assert [part["name"] for part in solve["returnParts"]] == ["particular", "kernel"]
    assert "全解" in solve["returnParts"][1]["description"]
    basis = module_by_path(data, "library_codex.linear_algebra.XorBasis")
    methods = {method["name"]: method for method in basis["classes"][0]["methods"]}
    assert methods["intersection"]["returnFormat"] == "XorBasis"
    assert "空間の次元ではない" in methods["rank"]["returnDescription"]
    assert methods["rank"]["complexity"] != "O(1)"
    rectangles = module_by_path(data, "library_codex.spatial_structure.UnionRectangle")
    assert "left, right, bottom, top" in rectangles["article"]["markdown"]
    assert rectangles["functions"][0]["returnFormat"] == "int"
    assert all(module["article"] for module in (matrix, basis, rectangles))


def test_catalog_polynomial_sampling_descriptions():
    data = load_catalog()
    for module_name in ("GeometricMultipointEvaluation", "PolynomialPrefixSum", "PolynomialExponentialSum", "MultipointEvaluation"):
        module = module_by_path(data, "library_codex.polynomial." + module_name)
        for function in module["functions"]:
            assert function["returnFormat"] in ("list[int]", "int")
            assert function["complexity"].startswith("O(")
            assert "を求める。" != function["description"]
    geometric = module_by_path(data, "library_codex.polynomial.GeometricMultipointEvaluation")
    interpolation = next(row for row in geometric["functions"] if row["name"] == "interpolate_geometric")
    assert "末尾の0" in interpolation["returnDescription"]
    assert "ValueError" in interpolation["returnDescription"]
    sums = module_by_path(data, "library_codex.polynomial.PolynomialExponentialSum")
    infinite = next(row for row in sums["functions"] if row["name"] == "limit_sum_polynomial_exponential")
    assert "数値的な収束" in infinite["returnDescription"]


def test_catalog_minplus_distinguishes_concave_from_convex():
    module = module_by_path(load_catalog(), "library_codex.convolution.MinPlusConvolution")
    assert "凹列" in module["summary"]
    functions = {entry["name"]: entry for entry in module["functions"]}
    concave = functions["minplus_conv_concave"]
    assert "広義単調減少" in str(concave["arguments"])
    assert "広義単調増加" in str(functions["minplus_conv"]["arguments"])
    assert "O(A log(C+1)+C)" in concave["complexity"]
    assert [part["name"] for part in concave["returnParts"]] == ["values", "indices"]
    assert "len(arbitrary)+len(concave)-1" in concave["returnDescription"]
    assert "凹列の場合の仕組み" in module["article"]["markdown"]


def test_catalog_has_precise_group_middle_product_and_half_open_range_details():
    data = load_catalog()

    group = module_by_path(data, "library_codex.algorithm.PermutationGroup")
    order = next(item for item in group["functions"] if item["name"] == "permutation_group_order")
    assert order["returnFormat"] == "int"
    assert "剰余を取らず" in order["returnDescription"]
    assert "置換群の位数" in order["searchTerms"]
    assert "O(K N^2 + N^6)" in order["complexity"]
    simplify = next(
        item for item in group["functions"]
        if item["name"] == "simplify_permutation_subgroup"
    )
    assert simplify["returnFormat"] == "list[list[list[int]]]"
    assert "p[i]" in simplify["returnDescription"]
    assert "levels[0]" in simplify["returnDescription"] and "空" in simplify["returnDescription"]
    assert "O(K N^2 + N^6)" in simplify["complexity"]
    assert "保守的上界" in simplify["complexity"]
    assert "## 返り値の読み方" in group["article"]["markdown"]
    assert "force_size_n=False" in group["article"]["markdown"]
    assert "prod(sizes[1:])" in group["article"]["markdown"]
    assert "1回だけ走査" in str(simplify["arguments"])

    middle = module_by_path(data, "library_codex.convolution.MiddleProduct")
    assert middle["functions"][0]["signature"] == (
        "middle_product(first, second, mod=DEFAULT_MOD)"
    )
    assert r"c[i]=\sum_{j=0}^{m-1}" in middle["functions"][0]["returnDescription"]

    interval = module_by_path(data, "library_codex.segment_tree.MaxInterval")
    assert "集約値の読み方" in interval["article"]["markdown"]
    assert "tree.set(i, MaxInterval.single(x))" in interval["article"]["markdown"]
    state = interval["classes"][0]
    assert state["constructorComplexity"].startswith("O(1)")
    assert "配列を作らず" in state["constructorCreates"]
    assert state["methods"][0]["complexity"].startswith("O(1)")
    functions = {item["name"]: item for item in interval["functions"]}
    assert functions["merge_max_interval"]["complexity"].startswith("O(1)")
    assert "そのまま返す" in functions["merge_max_interval"]["returnDescription"]
    assert functions["max_interval_segment_tree"]["complexity"].startswith("O(N)")
    assert "端点ではない" in functions["max_interval_segment_tree"]["returnDescription"]

    ranges = module_by_path(data, "library_codex.ordered_set.RangeSet")
    assert "区間の本数" in ranges["article"]["markdown"]
    assert "次の追加で再利用" in ranges["article"]["markdown"]
    assert "配列を縮めない" in ranges["article"]["markdown"]
    methods = {
        method["name"]: method
        for class_item in ranges["classes"]
        for method in class_item["methods"]
    }
    assert "半開区間" in methods["add"]["description"]
    assert "数学的な開区間を意味しない" in methods["intervals"]["returnDescription"]
    assert "整数の個数ではない" in methods["__len__"]["returnDescription"]

    all_symbols = [
        symbol
        for module in data["modules"]
        for symbol in module["functions"] + [
            method
            for class_item in module["classes"]
            for method in class_item["methods"]
        ]
    ]
    assert all(
        symbol["complexity"] != "各操作の計算量はAPI表を参照"
        for symbol in all_symbols
    )
    assert all(symbol["complexity"] != "実装依存" for symbol in all_symbols)
    assert all(
        "数値または入力要素型" not in symbol["returnDescription"]
        for symbol in all_symbols
    )
    assert all(
        symbol["returnDescription"] not in {
            "上記の処理結果。",
            "このAPIの結果を呼び出し順・添字順に格納したリスト。",
        }
        for symbol in all_symbols
    )


def test_integer_utilities_and_bit_use_the_new_public_api_only():
    data = load_catalog()
    integers = module_by_path(data, "library_codex.algorithm.IntegerUtilities")
    assert [item["name"] for item in integers["functions"]] == ["integer_nth_root"]

    bit = module_by_path(data, "library_codex.fenwick_tree.BIT")
    bit_class = next(item for item in bit["classes"] if item["name"] == "BIT")
    method_names = {item["name"] for item in bit_class["methods"]}
    assert {"add", "build", "sum0", "sum", "get", "set", "bisect_left", "bisect_right"} <= method_names
    assert {"prefix_sum", "prod", "lower_bound"}.isdisjoint(method_names)
    assert not any(
        module["modulePath"] == "library_codex.fenwick_tree.FenwickTree"
        for module in data["modules"]
    )


@pytest.mark.parametrize("path,code", [
    ("library_codex.fenwick_tree.BIT", "b = BIT(n=3)\nb.build(arr=[2, 0, 3])\nassert b.sum0(r=3) == 5\nassert b.bisect_left(w=3) == 3\nassert b.bisect_right(w=2) == 2\nassert b.bisect_left(w=6) == 4"),
    ("library_codex.combinatorics.Combination", "c = Comb(lim=20)\nassert c(a=5, b=2) == 10\nassert c.M(2, 1, 3) == 60\nassert c.F(a=5) == c.fac[5] == 120\nassert c.Fi(a=5) == c.finv[5]"),
    ("library_codex.tree.LCA", "t = LCA(edge=[[1], [0, 2], [1]])\nassert t(u=1, v=2) == 1\nassert t.dis(u=0, v=2) == 2"),
    ("library_codex.segment_tree.SegTree", "t = SegTree(op=lambda a,b:a+b, e='', lst=['a','b'])\nt.add(i=1,x='X')\nassert t.prod(l=0,r=2) == 'aXb'\nassert t.min_left(r=-1,g=lambda s:'a' not in s) == 1\nassert not hasattr(t,'query')"),
])
def test_original_interface_in_standalone(path, code, tmp_path):
    module = module_by_path(load_catalog(), path)
    assert module["article"]
    standalone = module["standaloneCode"]
    assert "from library_codex" not in standalone
    script = tmp_path / "main.py"
    script.write_text(standalone + "\n" + code + "\n", encoding="utf-8")
    result = subprocess.run([sys.executable, "-I", str(script)], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def test_accelerated_modules_publish_the_new_api_and_complexities():
    data = load_catalog()

    polynomial = module_by_path(data, "library_codex.polynomial.PolynomialGCD")
    polynomial_functions = {
        item["name"]: item for item in polynomial["functions"]
    }
    assert "Half-GCD" in polynomial_functions["polynomial_gcd"]["complexity"]
    extended = polynomial_functions["polynomial_extended_gcd"]
    assert extended["returnFormat"] == "tuple[list[int], list[int], list[int]]"
    assert [part["name"] for part in extended["returnParts"]] == ["g", "s", "t"]

    resultant = module_by_path(
        data, "library_codex.polynomial.PolynomialResultant"
    )
    assert "Half-GCD" in resultant["functions"][0]["complexity"]

    sortable = module_by_path(
        data, "library_codex.segment_tree.SortableSegmentTree"
    )
    sortable_class = next(
        item for item in sortable["classes"]
        if item["name"] == "SortableSegmentTree"
    )
    assert "block_size" not in sortable_class["constructor"]
    sortable_methods = {
        item["name"]: item for item in sortable_class["methods"]
    }
    assert "set" not in sortable_methods
    assert sortable_methods["query"]["complexity"].startswith("O(log N)")
    assert sortable_methods["update"]["complexity"].startswith("O(log N)")

    kd_tree = module_by_path(data, "library_codex.spatial_structure.LazyKDTree")
    kd_class = next(
        item for item in kd_tree["classes"] if item["name"] == "LazyKDTree"
    )
    assert kd_class["constructorComplexity"].startswith("O(N log N)")


def test_catalog_contains_required_search_terms_and_lazy_boundaries():
    data = load_catalog()
    lazy = module_by_path(data, "library_codex.segment_tree.LazySegTree")
    fenwick = module_by_path(data, "library_codex.fenwick_tree.BIT")
    assert "遅延セグ木" in lazy["searchTerms"]
    assert "BIT" in fenwick["searchTerms"]
    lazy_class = next(item for item in lazy["classes"] if item["name"] == "LazySegTree")
    methods = {method["name"]: method for method in lazy_class["methods"]}
    assert {"max_right", "min_left"} <= set(methods)
    assert "右端二分探索" in methods["max_right"]["searchTerms"]
    assert "左端二分探索" in methods["min_left"]["searchTerms"]


def test_standalone_code_executes_without_library_imports():
    data = load_catalog()
    lazy = module_by_path(data, "library_codex.segment_tree.LazySegTree")
    namespace = {"__name__": "__catalog_standalone_test__"}
    exec(compile(lazy["standaloneCode"], "<LazySegTree standalone>", "exec"), namespace)
    assert "LazySegTree" in namespace


def test_fps998_family_is_complete_and_isolated_from_generic_ntt():
    data = load_catalog()
    required = {
        "library_codex.convolution.NTT998": {
            "ntt", "intt", "multiply", "square",
        },
        "library_codex.fps998.FPS": {
            "shrink", "fps_add", "fps_sub", "fps_neg", "fps_diff",
            "fps_integral", "fps_eval", "fps_inv", "fps_log",
            "fps_exp", "fps_pow", "fps_sqrt", "fps_div",
            "taylor_shift", "fps_product",
        },
        "library_codex.polynomial.PolynomialDivision998": {
            "poly_div", "poly_mod", "poly_divmod",
        },
        "library_codex.fps998.Composition": {
            "fps_compose", "fps_compositional_inv",
        },
        "library_codex.fps998.PowerProjection": {
            "power_projection", "power_coefficient",
        },
        "library_codex.fps998.LinearRecurrence": {
            "berlekamp_massey", "bostan_mori",
            "linear_recurrence_nth", "linear_recurrence_slice", "nth_term",
        },
        "library_codex.fps998.SubsetSum": {
            "subset_sum", "multiset_sum",
        },
        "library_codex.fps998.NTT2D": {
            "ntt2d", "intt2d", "multiply2d",
        },
    }
    forbidden = (
        "def primitive_root",
        "def convolution_any_mod",
        "class NumberTheoreticTransform",
        "library_codex.convolution.NTT import",
    )
    for module_path, names in required.items():
        module = module_by_path(data, module_path)
        assert {item["name"] for item in module["functions"]} == names
        assert module["categoryLabel"] in {
            "畳み込み", "FPS (998244353)", "多項式",
        }
        assert not any(token in module["standaloneCode"] for token in forbidden)

    fps = module_by_path(data, "library_codex.fps998.FPS")
    namespace = {"__name__": "__fps998_standalone_test__"}
    exec(compile(fps["standaloneCode"], "<FPS998 standalone>", "exec"), namespace)
    inverse = namespace["fps_inv"]([1, 2, 3], 16)
    product = namespace["multiply"]([1, 2, 3], inverse)[:16]
    assert product == [1] + [0] * 15


def test_search_metadata_rejects_removed_module_and_symbol(monkeypatch):
    CATALOG.load_configuration(ROOT)
    monkeypatch.setattr(
        CATALOG,
        "SEARCH_TERMS_BY_MODULE",
        {"segment_tree/Removed.py": ("removed",)},
    )
    with pytest.raises(ValueError, match="unknown module"):
        CATALOG.validate_search_metadata(ROOT)

    monkeypatch.setattr(CATALOG, "SEARCH_TERMS_BY_MODULE", {})
    monkeypatch.setattr(
        CATALOG,
        "SEARCH_TERMS_BY_SYMBOL",
        {("segment_tree/LazySegTree.py", "removed_method"): ("removed",)},
    )
    with pytest.raises(ValueError, match="unknown symbol"):
        CATALOG.validate_search_metadata(ROOT)


def test_search_metadata_rejects_empty_and_duplicate_terms():
    with pytest.raises(ValueError, match="empty search term"):
        CATALOG.validate_term_sequence("example", ("",))
    with pytest.raises(ValueError, match="duplicate search terms"):
        CATALOG.validate_term_sequence("example", ("BIT", "bit"))


def test_api_detail_metadata_rejects_removed_symbol(monkeypatch):
    CATALOG.load_configuration(ROOT)
    monkeypatch.setattr(
        CATALOG,
        "API_DETAILS_BY_SYMBOL",
        {
            ("tree/AuxiliaryTree.py", "AuxiliaryTree", "removed"): {
                "description": "removed",
            }
        },
    )
    with pytest.raises(ValueError, match="unknown symbol"):
        CATALOG.validate_api_details_metadata(ROOT)


def test_protocol_metadata_matches_api_reference(monkeypatch):
    import runpy

    metadata = runpy.run_path(str(ROOT / "tools/api_metadata.py"))
    CATALOG.load_configuration(ROOT)
    source = ROOT / "fps/MultivariateFPS.py"
    _, classes = CATALOG.public_api_structure(source)
    names = CATALOG.public_symbol_names(source)
    for name in ("__add__", "__mul__", "__truediv__", "__neg__"):
        assert name in metadata["PROTOCOL_METHODS"]
        assert name in classes["MultivariateFormalPowerSeries"]
        assert name in names
    assert "_series" not in classes["MultivariateFormalPowerSeries"]
    monkeypatch.setattr(CATALOG, "API_DETAILS_BY_SYMBOL", {
        ("fps/MultivariateFPS.py", "MultivariateFormalPowerSeries", "__mul__"): {
            "description": "各変数で打ち切った積を求める。",
            "argumentDescriptions": {"other": "冪級数または整数。"},
        },
    })
    CATALOG.validate_api_details_metadata(ROOT)
    monkeypatch.setattr(CATALOG, "API_DETAILS_BY_SYMBOL", {
        ("fps/MultivariateFPS.py", "MultivariateFormalPowerSeries", "__removed__"): {
            "description": "存在しない演算子。",
        },
    })
    with pytest.raises(ValueError, match="unknown symbol"):
        CATALOG.validate_api_details_metadata(ROOT)


def test_api_detail_metadata_rejects_removed_argument(monkeypatch):
    CATALOG.load_configuration(ROOT)
    monkeypatch.setattr(
        CATALOG,
        "API_DETAILS_BY_SYMBOL",
        {
            ("fps/IncreasingSequences.py", None, "count_increasing_sequences"): {
                "argumentDescriptions": {"removed": "存在しない引数"},
            }
        },
    )
    with pytest.raises(ValueError, match="unknown argument"):
        CATALOG.validate_api_details_metadata(ROOT)


def test_class_detail_metadata_rejects_removed_constructor_argument(monkeypatch):
    CATALOG.load_configuration(ROOT)
    monkeypatch.setattr(
        CATALOG,
        "CLASS_DETAILS_BY_SYMBOL",
        {
            ("optimization/LARSCH.py", "LARSCH"): {
                "argumentDescriptions": {"removed": "存在しない引数"},
            }
        },
    )
    with pytest.raises(ValueError, match="unknown constructor argument"):
        CATALOG.validate_api_details_metadata(ROOT)


def test_catalog_preserves_markdown_math_and_exact_bounds():
    data = load_catalog()
    increasing = module_by_path(
        data, "library_codex.fps.IncreasingSequences"
    )
    count = increasing["functions"][0]
    assert "$\\mathrm{lower}_i \\le x_i" in count["description"]
    arguments = {
        item["name"]: item["description"] for item in count["argumentDetails"]
    }
    assert "含む" in arguments["lower"]
    assert "含まない" in arguments["upper"]
    assert "APIの説明を参照" not in count["arguments"]

    stirling = module_by_path(
        data, "library_codex.combinatorial_series.StirlingNumbers"
    )
    first_column = next(
        item for item in stirling["functions"]
        if item["name"] == "stirling_first_column"
    )
    assert "この値を含む" in first_column["arguments"]
    assert "$\\mathrm{result}[n]=c(n,\\mathrm{column})$" in (
        first_column["returnDescription"]
    )

    assert CATALOG.localize_prose(
        r"shiftした結果 $f(x+\mathrm{shift})$"
    ) == r"シフトした結果 $f(x+\mathrm{shift})$"


def test_structured_returns_and_constructor_capabilities_are_explicit():
    data = load_catalog()
    auxiliary = module_by_path(data, "library_codex.tree.AuxiliaryTree")
    auxiliary_class = next(
        item for item in auxiliary["classes"] if item["name"] == "AuxiliaryTree"
    )
    get = next(item for item in auxiliary_class["methods"] if item["name"] == "get")
    assert get["returnFormat"] == "(auxiliary, original_vertices)"
    assert [part["name"] for part in get["returnParts"]] == [
        "auxiliary",
        "original_vertices",
    ]
    assert "元の木の頂点番号" in get["returnParts"][1]["description"]

    centroid = module_by_path(data, "library_codex.tree.CentroidDecomposition")
    distance_fenwick = next(
        item
        for item in centroid["classes"]
        if item["name"] == "CentroidDistanceFenwick"
    )
    assert "add・set" in distance_fenwick["constructorCreates"]

    larsch = module_by_path(data, "library_codex.optimization.LARSCH")
    larsch_class = next(
        item for item in larsch["classes"] if item["name"] == "LARSCH"
    )
    constructor_arguments = {
        item["name"]: item["description"]
        for item in larsch_class["constructorArgumentDetails"]
    }
    assert "下三角行列" in constructor_arguments["value"]
    query = next(
        item for item in distance_fenwick["methods"] if item["name"] == "query"
    )
    assert query["returnFormat"] == "number"
    assert "\\operatorname{dist}(\\mathrm{vertex},u)" in query["returnDescription"]

    audited_paths = {
        issue["path"] for issue in CATALOG.description_quality_issues(data)
    }
    assert not any("AuxiliaryTree" in path for path in audited_paths)
    assert not any("CentroidDistanceFenwick" in path for path in audited_paths)


def test_math_descriptions_cover_common_library_families():
    data = load_catalog()

    combination = module_by_path(data, "library_codex.combinatorics.Combination")
    comb = next(item for item in combination["classes"] if item["name"] == "Comb")
    choose = next(item for item in comb["methods"] if item["name"] == "C")
    assert "$\\binom{a}{b}" in choose["description"]

    min_plus = module_by_path(data, "library_codex.convolution.MinPlusConvolution")
    min_plus_functions = {item["name"]: item for item in min_plus["functions"]}
    assert set(min_plus_functions) == {"minplus_conv", "minplus_conv_convex", "minplus_conv_concave"}
    assert "$c_k=\\min_{i+j=k}" in min_plus_functions["minplus_conv"]["description"]
    assert min_plus_functions["minplus_conv"]["complexity"].startswith("O(A log(")
    assert min_plus_functions["minplus_conv_convex"]["complexity"] == "O(N+M)"
    assert "高速minplus" in min_plus["searchTerms"]
    assert "離散凸" in min_plus_functions["minplus_conv"]["argumentDetails"][1]["description"]

    fps = module_by_path(data, "library_codex.fps.FormalPowerSeries")
    inverse = next(item for item in fps["functions"] if item["name"] == "fps_inverse")
    assert "\\pmod{x^{\\mathrm{degree}}}" in inverse["returnDescription"]

    fenwick = module_by_path(data, "library_codex.fenwick_tree.BIT")
    fenwick_class = next(item for item in fenwick["classes"] if item["name"] == "BIT")
    range_sum = next(item for item in fenwick_class["methods"] if item["name"] == "sum")
    assert "\\sum_{i=l}^{r-1}a_i" in range_sum["returnDescription"]

    segtree = module_by_path(data, "library_codex.segment_tree.SegTree")
    segtree_class = next(item for item in segtree["classes"] if item["name"] == "SegTree")
    prod = next(item for item in segtree_class["methods"] if item["name"] == "prod")
    assert "$\\operatorname{op}(a_l" in prod["returnDescription"]

    assert all(
        not class_item["description"].endswith("を扱う。")
        for module in data["modules"]
        for class_item in module["classes"]
    )


def test_hld_documents_direction_subtree_and_per_call_complexity():
    module = module_by_path(load_catalog(), "library_codex.tree.HeavyLightDecomposition")
    cls = next(item for item in module["classes"] if item["name"] == "HeavyLightDecomposition")
    methods = {item["name"]: item for item in cls["methods"]}
    expected = {
        "lca": "O(log N)", "dist": "O(log N)",
        "kth_ancestor": "O(log N)", "jump": "O(log N)",
        "next_on_path": "O(log N)",
        "vertices_on_path": "O(K log N)。Kは返す頂点数",
        "subtree": "O(1)", "path": "O(log N)",
        "path_ordered": "O(log N)", "index": "O(1)", "vertex": "O(1)",
    }
    assert cls["constructorComplexity"].startswith("O(N)")
    assert {name: item["complexity"] for name, item in methods.items()} == expected
    assert methods["path_ordered"]["returnFormat"] == "list[tuple[int, int, bool]]"
    assert "r-1からl" in methods["path_ordered"]["returnDescription"]
    assert methods["subtree"]["returnFormat"] == "tuple[int, int]"
    assert "[tin[v]+1, tout[v])" in methods["subtree"]["returnDescription"]
    assert "seg.apply(l, r, delta)" in module["article"]["markdown"]


def test_same_named_apis_keep_module_specific_meanings():
    data = load_catalog()

    composition = module_by_path(data, "library_codex.fps.PolynomialComposition")
    compose = next(item for item in composition["functions"] if item["name"] == "composition")
    assert compose["returnFormat"] == "list[int]"
    assert "$f(g(x))" in compose["description"]
    assert "total" not in compose["returnDescription"]

    hld = module_by_path(data, "library_codex.tree.HeavyLightDecomposition")
    hld_class = next(item for item in hld["classes"] if item["name"] == "HeavyLightDecomposition")
    hld_path = next(item for item in hld_class["methods"] if item["name"] == "path")
    assert hld_path["returnFormat"] == "list[tuple[int, int]]"
    assert "半開区間" in hld_path["returnDescription"]

    random_graph = module_by_path(data, "library_codex.random.RandomGraph")
    generator = next(
        item for item in random_graph["classes"]
        if item["name"] == "UndirectedGraphGenerator"
    )
    random_path = next(item for item in generator["methods"] if item["name"] == "path")
    assert random_path["returnFormat"] == "Graph"

    factorization = module_by_path(data, "library_codex.prime.Factorization")
    factor_count = next(
        item for item in factorization["functions"] if item["name"] == "factor_count"
    )
    sieve = module_by_path(data, "library_codex.prime.Sieve")
    linear_sieve = next(item for item in sieve["classes"] if item["name"] == "LinearSieve")
    sieve_factor_count = next(
        item for item in linear_sieve["methods"] if item["name"] == "factor_count"
    )
    assert factor_count["returnFormat"] == "dict[int, int]"
    assert sieve_factor_count["returnFormat"] == "list[tuple[int, int]]"


def test_stale_fingerprint_is_detected(monkeypatch, tmp_path):
    data = load_catalog()
    copied = tmp_path / "library-catalog.json"
    copied.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(
        CATALOG,
        "catalog_input_stamp",
        lambda paths, base: "1" * 64,
    )
    monkeypatch.setattr(
        CATALOG,
        "catalog_fingerprints",
        lambda library_root, documents: (
            "0" * 64,
            data["generatorFingerprint"],
        ),
    )
    with pytest.raises(ValueError, match="catalog is stale"):
        CATALOG.check_catalog(ROOT, copied)


def test_incremental_build_reparses_only_changed_module_and_dependents(
    monkeypatch, tmp_path
):
    data = load_catalog()
    copied = tmp_path / "library-catalog.json"
    copied.write_bytes(CATALOG_PATH.read_bytes())
    original_module_fingerprint = CATALOG.module_input_fingerprint

    def changed_combination(source_path, document_path, library_root):
        value = original_module_fingerprint(source_path, document_path, library_root)
        return "f" * 64 if source_path.name == "Combination.py" else value

    monkeypatch.setattr(CATALOG, "module_input_fingerprint", changed_combination)
    monkeypatch.setattr(
        CATALOG,
        "catalog_input_stamp",
        lambda paths, base: "d" * 64,
    )
    monkeypatch.setattr(
        CATALOG,
        "catalog_fingerprints",
        lambda library_root, documents: (
            "e" * 64,
            data["generatorFingerprint"],
        ),
    )
    rebuilt, reparsed = CATALOG.build_catalog(ROOT, copied)
    assert 0 < reparsed < len(rebuilt["modules"])
    changed = {
        (module["category"], module["name"])
        for module in rebuilt["modules"]
        if module["inputFingerprint"] == "f" * 64
    }
    assert changed == {("combinatorics", "Combination")}


def test_internal_bundle_dependencies_are_catalog_inputs(monkeypatch):
    CATALOG.load_configuration(ROOT)
    gcd_source = ROOT / "polynomial" / "PolynomialGCD.py"
    gcd_doc = ROOT / "docs" / "api" / "polynomial" / "PolynomialGCD.md"
    half_gcd = ROOT / "polynomial" / "_HalfGCD.py"
    assert half_gcd in CATALOG.catalog_input_paths(ROOT)

    before = CATALOG.module_input_fingerprint(gcd_source, gcd_doc, ROOT)
    original_dependencies = CATALOG.internal_dependencies

    def replace_half_gcd(source_path, library_root):
        dependencies = original_dependencies(source_path, library_root)
        if source_path == gcd_source:
            dependencies.append(ROOT / "random" / "RandomGraph.py")
        return dependencies

    monkeypatch.setattr(CATALOG, "internal_dependencies", replace_half_gcd)
    after = CATALOG.module_input_fingerprint(gcd_source, gcd_doc, ROOT)
    assert after != before


def test_module_scoped_metadata_changes_only_its_fingerprint(monkeypatch):
    CATALOG.load_configuration(ROOT)
    auxiliary_source = ROOT / "tree" / "AuxiliaryTree.py"
    auxiliary_doc = ROOT / "docs" / "api" / "tree" / "AuxiliaryTree.md"
    combination_source = ROOT / "combinatorics" / "Combination.py"
    combination_doc = ROOT / "docs" / "api" / "combinatorics" / "Combination.md"
    before_auxiliary = CATALOG.module_input_fingerprint(
        auxiliary_source, auxiliary_doc, ROOT
    )
    before_combination = CATALOG.module_input_fingerprint(
        combination_source, combination_doc, ROOT
    )
    changed = dict(CATALOG.API_DETAILS_BY_SYMBOL)
    key = ("tree/AuxiliaryTree.py", "AuxiliaryTree", "get")
    changed[key] = dict(changed[key], description="changed for test")
    monkeypatch.setattr(CATALOG, "API_DETAILS_BY_SYMBOL", changed)
    assert CATALOG.module_input_fingerprint(
        auxiliary_source, auxiliary_doc, ROOT
    ) != before_auxiliary
    assert CATALOG.module_input_fingerprint(
        combination_source, combination_doc, ROOT
    ) == before_combination


def test_dynamic_sequence_article_and_standalone():
    module = module_by_path(load_catalog(), "library_codex.sequence_structure.ImplicitTreap")
    assert "## 主な機能" in module["article"]["markdown"]
    item = module["classes"][0]
    assert "commutative=False" in item["constructor"]
    assert "可換" in item["constructorArguments"]
    assert item["constructorComplexity"] != "—"
    methods = {method["name"]: method for method in item["methods"]}
    assert "空区間" in methods["prod"]["returnDescription"]
    assert methods["__repr__"]["returnFormat"] == "str"
    assert "sliceは扱わない" in methods["__getitem__"]["returnDescription"]
    assert all(method["complexity"] != "—" for method in item["methods"])
    namespace = {}
    exec(module["standaloneCode"], namespace)
    tree = namespace["ImplicitTreap"]([1, 2, 3, 4], commutative=True)
    tree.insert(2, 10)
    tree.reverse_range(1, 4)
    assert tree.prod(1, 4) == 15
    assert tree.pop(2) == 10
    assert tree.tolist() == [1, 3, 2, 4]


def test_point_frequency_article_and_standalone():
    module = module_by_path(load_catalog(), "library_codex.ordered_set.PointSetRangeFrequency")
    assert "半開区間" in module["article"]["markdown"]
    item = module["classes"][0]
    assert item["constructorComplexity"] == "O(N)"
    methods = {method["name"]: method for method in item["methods"]}
    assert methods["query"]["complexity"] == "O(sqrt(N+1))"
    assert methods["set"]["returnFormat"] == "None"
    assert methods["tolist"]["returnFormat"] == "list[object]"
    assert methods["__repr__"]["returnFormat"] == "str"
    namespace = {}
    exec(module["standaloneCode"], namespace)
    tree = namespace["PointSetRangeFrequency"]([2, 1, 2, 3])
    assert tree.query(0, 3, 2) == 2
    tree.set(1, 2)
    assert tree.query(1, 4, 2) == 2
    assert tree.tolist() == [2, 2, 2, 3]


def test_connectivity_article_and_merge_event_contract():
    module = module_by_path(load_catalog(), "library_codex.graph_connectivity.AdvancedConnectivity")
    assert "## 主な機能" in module["article"]["markdown"]
    function = next(item for item in module["functions"] if item["name"] == "incremental_scc_offline")
    assert function["returnFormat"] == "list[list[int]]"
    assert "辺番号" in function["returnDescription"]
    assert "log(M+2)" in function["complexity"]
    namespace = {}
    exec(module["standaloneCode"], namespace)
    events = namespace["incremental_scc_offline"](2, [(0, 1), (1, 0)])
    assert events[0] == [] and len(events[1]) == 1
    tree = namespace["ThreeEdgeConnectedComponents"](2, [(0, 1)] * 3)
    assert tree[0] == tree[1]


def test_weighted_matching_article_and_mate_contract():
    module = module_by_path(load_catalog(), "library_codex.graph_matching.GeneralWeightedMatching")
    assert "## 主な機能" in module["article"]["markdown"]
    item = module["classes"][0]
    methods = {method["name"]: method for method in item["methods"]}
    assert methods["run"]["returnFormat"] == "list[int]"
    assert "-1" in methods["run"]["returnDescription"]
    assert "N³" in methods["run"]["complexity"]
    namespace = {}
    exec(module["standaloneCode"], namespace)
    matching = namespace["GeneralWeightedMatching"](4)
    for u, v, w in [(0, 1, 9), (0, 2, 8), (1, 2, 10), (2, 3, 7)]:
        matching.add_edge(u, v, w)
    assert matching.run() == [1, 0, 3, 2]


def test_convolution64_article_and_standalone():
    module = module_by_path(load_catalog(), "library_codex.convolution.Convolution64")
    assert "## 主な機能" in module["article"]["markdown"]
    assert "## 使い方" in module["article"]["markdown"]
    assert "$$" in module["article"]["markdown"]
    function = next(item for item in module["functions"] if item["name"] == "convolution_u64")
    assert function["returnFormat"] == "list[int]"
    assert "末尾の0" in function["returnDescription"]
    assert "log" in function["complexity"]
    namespace = {}
    exec(module["standaloneCode"], namespace)
    assert namespace["convolution_u64"]([-1, 1], [1, 1]) == [(1 << 64) - 1, 0, 1]
    assert namespace["convolution_u64"]([-1] * 33, [-1] * 33) == list(range(1, 34)) + list(range(32, 0, -1))


def test_factorial_queries_article_and_standalone():
    module = module_by_path(load_catalog(), "library_codex.combinatorics.FactorialQueries")
    assert "## 主な機能" in module["article"]["markdown"]
    assert "## 使い方" in module["article"]["markdown"]
    assert "$$" in module["article"]["markdown"]
    function = next(item for item in module["functions"] if item["name"] == "factorials")
    assert function["returnFormat"] == "list[int]"
    assert "同じ長さ・順番" in function["returnDescription"]
    assert "Q B" in function["complexity"]
    assert "階乗" in module["searchTerms"]
    namespace = {}
    exec(module["standaloneCode"], namespace)
    assert namespace["factorials"]([5, 0, 5, 998244352, 998244353]) == [120, 1, 120, 998244352, 0]


def test_increasing_sequences_article_and_standalone():
    import math

    module = module_by_path(load_catalog(), "library_codex.fps.IncreasingSequences")
    assert "上下限" in module["summary"]
    assert "## 主な機能" in module["article"]["markdown"]
    assert "## 使い方" in module["article"]["markdown"]
    assert "$$" in module["article"]["markdown"]
    function = next(item for item in module["functions"] if item["name"] == "count_increasing_sequences")
    assert function["returnFormat"] == "int"
    assert "同じ値" in function["returnDescription"]
    assert "log²" in function["complexity"]
    assert "それ以外" in function["complexity"]
    assert "FormalPowerSeries" not in module["standaloneCode"]
    namespace = {}
    exec(module["standaloneCode"], namespace)
    count = namespace["count_increasing_sequences"]
    assert count([0, 1], [2, 3]) == 4
    assert count([0] * 65, [67] * 65) == math.comb(131, 65) % 998244353


def test_dynamic_star_cut_articles_and_standalone():
    catalog = load_catalog()
    module = module_by_path(catalog, "library_codex.graph_flow.DynamicStarMinCut")
    assert "## 主な機能" in module["article"]["markdown"]
    assert "## 使い方" in module["article"]["markdown"]
    cls = next(item for item in module["classes"] if item["name"] == "DynamicStarMinCut")
    methods = {method["name"]: method for method in cls["methods"]}
    assert methods["set"]["returnFormat"] == "int"
    assert "中心" in methods["cut"]["returnDescription"]
    assert methods["min_cut"]["complexity"] == "O(1)時間"
    namespace = {}
    exec(module["standaloneCode"], namespace)
    graph = namespace["DynamicStarMinCut"](2, [(0, 1, 5)], [2, 3])
    assert graph.min_cut() == 5
    assert graph.cut() == [0, 1]
    assert graph.set(0, 10) == 8
    assert graph.cut() == [1]
    assert graph.tolist() == [10, 3]
    extreme = module_by_path(catalog, "library_codex.graph_flow.ExtremeVertexSet")
    function = next(item for item in extreme["functions"] if item["name"] == "extreme_vertex_tree")
    assert len(function["returnParts"]) == 2
    namespace = {}
    exec(extreme["standaloneCode"], namespace)
    assert namespace["extreme_vertex_tree"](2, [(0, 1, 5)]) == ([(), (), (0, 1)], [5, 5, 0])


def test_multiplicative_sum_article_and_standalone():
    module = module_by_path(load_catalog(), "library_codex.number_theory.MultiplicativeFunctions")
    assert "## 主な機能" in module["article"]["markdown"]
    assert "0番は未使用" in module["article"]["markdown"]
    cls = next(item for item in module["classes"] if item["name"] == "MultiplicativePrefixSum")
    methods = {method["name"]: method for method in cls["methods"]}
    assert "最大素因数" in methods["run"]["complexity"]
    assert "1個の値" in methods["run"]["returnDescription"]
    assert "そのまま" in methods["prime_count_table"]["returnDescription"]
    namespace = {}
    exec(module["standaloneCode"], namespace)
    engine = namespace["MultiplicativePrefixSum"](10)
    assert engine.run([2 * x for x in engine.prime_count_table()], lambda p, e: e + 1) == 27
    functions = {item["name"]: item for item in module["functions"]}
    for name in ("dirichlet_multiply", "dirichlet_divide"):
        assert "O(N^(2/3))" in functions[name]["complexity"]
        assert "商の昇順" in functions[name]["returnDescription"]
    assert "## Dirichlet積と逆算" in module["article"]["markdown"]
    ones = namespace["DirichletQuotientSeries"](10, [0, 1, 2, 3, 5, 10], 998244353)
    product = namespace["dirichlet_multiply"](ones, ones)
    assert product.data == [0, 1, 3, 5, 10, 27]
    assert namespace["dirichlet_divide"](product, ones).data == ones.data


def test_convex_layers_article_and_standalone():
    module = module_by_path(load_catalog(), "library_codex.geometry.ConvexLayers")
    for field in ("sourceCode", "standaloneCode"):
        assert "Apache License, Version 2.0" in module[field]
        assert "geo/convex_layers/sol/correct.cpp" in module[field]
    assert "## 主な機能" in module["article"]["markdown"]
    assert "## 辺の途中の点を残す場合" in module["article"]["markdown"]
    assert module["classes"] == []
    functions = {item["name"]: item for item in module["functions"]}
    assert set(functions) == {"convex_layers", "onion_depth"}
    for function in functions.values():
        assert "O(N log² N)" in function["complexity"]
        assert "keep_collinear=False" in function["complexity"]
    assert "反時計回り" in functions["convex_layers"]["returnDescription"]
    assert "最外層が 0" in functions["onion_depth"]["returnDescription"]
    namespace = {}
    exec(module["standaloneCode"], namespace)
    points = [(0, 0), (4, 0), (4, 4), (0, 4), (2, 2), (2, 0)]
    assert namespace["onion_depth"](points) == [0, 0, 0, 0, 1, 0]
    assert namespace["onion_depth"](points, False) == [0, 0, 0, 0, 1, 1]
    assert namespace["convex_layers"](points) == [
        [(0, 0), (2, 0), (4, 0), (4, 4), (0, 4)], [(2, 2)]]


def test_euclidean_mst_and_delaunay_article_and_standalone():
    data = load_catalog()
    for name, symbol in (("Delaunay", "delaunay_edges"), ("EuclideanMST", "euclidean_mst")):
        module = module_by_path(data, "library_codex.geometry." + name)
        assert module["classes"] == []
        assert [item["name"] for item in module["functions"]] == [symbol]
        function = module["functions"][0]
        assert function["returnFormat"] == "list[tuple[int, int]]"
        assert "points[u]" in function["returnDescription"]
        assert "O(N log N)" in function["complexity"]
        assert "## 使い方" in module["article"]["markdown"]
        assert "Apache License, Version 2.0" in module["standaloneCode"]
        assert "geo/euclidean_mst/sol/correct.cpp" in module["standaloneCode"]
        assert "from library_codex" not in module["standaloneCode"]
        namespace = {}
        exec(module["standaloneCode"], namespace)
        result = {tuple(sorted(edge)) for edge in namespace[symbol]([(0, 0), (3, 0), (0, 4)])}
        assert result == ({(0, 1), (0, 2), (1, 2)} if name == "Delaunay" else {(0, 1), (0, 2)})


def test_atomic_write_preserves_previous_catalog_on_validation_failure(tmp_path):
    output = tmp_path / "library-catalog.json"
    output.write_text('{"known": "good"}\n', encoding="utf-8")
    before = output.read_bytes()
    with pytest.raises(ValueError, match="schemaVersion"):
        CATALOG.write_catalog_atomic(output, {"schemaVersion": -1}, ROOT)
    assert output.read_bytes() == before
    assert not list(tmp_path.glob("*.tmp"))


def test_catalog_has_no_vague_public_api_descriptions():
    data = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    assert CATALOG.description_quality_issues(data) == []


def test_description_audit_detects_generic_return_and_tuple_parts():
    data = {
        "modules": [{
            "modulePath": "library_codex.example.Sample",
            "functions": [{
                "name": "query",
                "description": "指定した対象への問い合わせ結果を返す。",
                "returnFormat": "tuple[int, int]",
                "returnDescription": "指定した範囲の集計結果。",
            }],
            "classes": [],
        }],
    }
    reasons = {
        issue["reason"] for issue in CATALOG.description_quality_issues(data)
    }
    assert reasons == {"generic-purpose", "generic-return", "tuple-parts-missing"}

@pytest.mark.parametrize("path,name", [
    ("union_find.PotentialUnionFind", "PotentialUnionFind"),
    ("tree.CentroidDistanceAdd", "CentroidDistanceAdd"),
    ("range_query.StaticRangeMode", "StaticRangeMode"),
])
def test_tree_range_articles_and_standalone_contracts(path, name):
    module = module_by_path(load_catalog(), "library_codex." + path)
    assert "## 主な機能" in module["article"]["markdown"]
    assert "## 使い方" in module["article"]["markdown"]
    item = next(item for item in module["classes"] if item["name"] == name)
    methods = {method["name"]: method for method in item["methods"]}
    assert "tolist" in methods
    assert "順" in methods["tolist"]["returnDescription"]
    assert methods["tolist"]["returnFormat"].startswith("list[")
    namespace = {}
    exec(module["standaloneCode"], namespace)
    if name == "PotentialUnionFind":
        tree = namespace[name](3, lambda a, b: (a + b) % 7, lambda a: -a % 7, 0)
        assert tree.merge(0, 1, 5)
        assert tree.merge(1, 2, 4)
        assert tree.diff(0, 2) == 2
        assert not tree.merge(0, 2, 3)
        assert "op(inv(x_first),x_second)" in methods["diff"]["returnDescription"]
        assert "T" in methods["merge"]["complexity"]
    elif name == "CentroidDistanceAdd":
        tree = namespace[name]([[1], [0, 2], [1]], [1, 2, 3])
        tree.add(1, 1, 2, 5)
        assert tree.tolist() == [6, 2, 8]
        assert methods["add"]["returnFormat"] == "None"
        assert "[lower, upper)" in methods["add"]["description"]
    else:
        table = namespace[name]([5, 2, 2, 5])
        assert table.mode(0, 4) == (5, 2)
        assert table.mode_index(0, 4) == (0, 2)
        assert table.mode_index(1, 4) == (1, 2)
        assert table.mode_index(3, 3) == (None, 0)
        assert table.modes[0][1] == 5
        assert methods["mode_index"]["returnFormat"] == "tuple[int | None, int]"
        assert "O(1)" in methods["modes"]["complexity"]
        assert methods["mode"]["complexity"].startswith("O(B)")


@pytest.mark.parametrize("name,expected", [
    ("SegTree", "assert (total, right, left) == (7, 2, 2)"),
    ("DualSegTree", "assert x == 3 and values == [3, 7, 7, 9]"),
])
def test_segtree_article_examples(name, expected, tmp_path):
    module = module_by_path(load_catalog(), "library_codex.segment_tree." + name)
    examples = re.findall(r"```python\n(.*?)```", module["article"]["markdown"], re.S)
    assert examples
    code = module["standaloneCode"] + "\n" + examples[0] + "\n" + expected
    script = tmp_path / "example.py"
    script.write_text(code, encoding="utf-8")
    result = subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    cls = next(item for item in module["classes"] if item["name"] == name)
    for method in cls["methods"]:
        assert method["complexity"]
        assert method["returnDescription"]
