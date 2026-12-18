import itertools
import json
import random
import re
import subprocess
import sys
from collections import Counter
from heapq import heappop, heappush
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[3]))

from library_codex.tools.build_library_catalog import build_standalone_code
from library_codex.tree.PruferCode import (
    prufer_decode,
    prufer_decode_edges,
    prufer_decode_extended,
    prufer_encode,
    prufer_encode_extended,
)


def _heap_decode(code, n):
    remaining = Counter(code)
    leaves = [v for v in range(n) if not remaining[v]]
    edges = []
    for v in code:
        edges.append((heappop(leaves), v))
        remaining[v] -= 1
        if not remaining[v]:
            heappush(leaves, v)
    if n >= 2:
        edges.append((heappop(leaves), heappop(leaves)))
    tree = [[] for _ in range(n)]
    for u, v in edges:
        tree[u].append(v)
        tree[v].append(u)
    return edges, tree


def edge_set(tree):
    return {
        (u, v) if u < v else (v, u)
        for u, edges in enumerate(tree)
        for v in edges
        if u != v
    }


def test_all_codes_up_to_seven_vertices():
    for n in range(1, 8):
        seen = set()
        codes = [()] if n <= 2 else itertools.product(range(n), repeat=n - 2)
        for code in codes:
            expected_edges, expected_tree = _heap_decode(code, n)
            tree = prufer_decode(code, n)
            assert tree == expected_tree
            assert prufer_decode_edges(code, n) == expected_edges
            assert prufer_encode(tree) == list(code)
            assert len(edge_set(tree)) == max(0, n - 1)
            seen.add(tuple(sorted(edge_set(tree))))
            extended = prufer_encode_extended(tree)
            assert prufer_decode_extended(extended) == expected_tree
        assert len(seen) == (1 if n <= 2 else n ** (n - 2))


def test_random_roundtrip():
    rng = random.Random(0)
    for _ in range(10000):
        n = rng.randrange(1, 100)
        code = [rng.randrange(n) for _ in range(max(0, n - 2))]
        tree = prufer_decode(code, n)
        for row in tree:
            rng.shuffle(row)
        saved = [row.copy() for row in tree]
        assert prufer_encode(tree) == code
        assert tree == saved
        assert prufer_encode_extended(tree) == code + [n - 1]
        assert tree == saved


def test_default_and_edge_cases():
    assert prufer_decode([]) == [[1], [0]]
    assert prufer_decode([], 0) == []
    assert prufer_decode([], 1) == [[]]
    tree = prufer_decode([1, 1])
    assert edge_set(tree) == {(0, 1), (1, 2), (1, 3)}
    for n, code in enumerate(([], [0], [1])):
        tree = prufer_decode([], n)
        assert prufer_encode(tree) == []
        assert prufer_encode_extended(tree) == code
        assert prufer_decode_extended(iter(code)) == tree
        assert prufer_decode_edges([], n) == ([(0, 1)] if n == 2 else [])


def _assert_invalid_tree(tree):
    saved = [row.copy() for row in tree]
    for encode in (prufer_encode, prufer_encode_extended):
        with pytest.raises(ValueError):
            encode(tree)
        assert tree == saved


def test_invalid_encoder_inputs():
    for tree in (
        [[0]],
        [[0], [0]],
        [[1, 1], [0]],
        [[1, 1], [0], [1]],
        [[1], [0, -1]],
        [[], [0, -1]],
        [[2], [0]],
        [[1], [0, 2]],
    ):
        _assert_invalid_tree(tree)


def _is_undirected_tree(graph):
    n = len(graph)
    if sum(map(len, graph)) != 2 * (n - 1):
        return False
    if any(u not in graph[v] for u, row in enumerate(graph) for v in row):
        return False
    reached = {0}
    for _ in range(n - 1):
        reached |= {v for u in reached for v in graph[u]}
    return len(reached) == n


def test_all_loopless_digraphs_up_to_four_vertices():
    for n in range(1, 5):
        arcs = list(itertools.permutations(range(n), 2))
        for mask in range(1 << len(arcs)):
            graph = [[] for _ in range(n)]
            for i, (u, v) in enumerate(arcs):
                if mask >> i & 1:
                    graph[u].append(v)
            if _is_undirected_tree(graph):
                code = prufer_encode(graph)
                assert edge_set(_heap_decode(code, n)[1]) == edge_set(graph)
                assert prufer_encode_extended(graph) == code + [n - 1]
            else:
                _assert_invalid_tree(graph)


def test_decoder_inputs():
    code = [0, 0, 2, 1, 6]
    saved = code.copy()
    edges, tree = _heap_decode(code, 7)
    for decode, expected in ((prufer_decode, tree), (prufer_decode_edges, edges)):
        assert decode(code) == expected
        assert code == saved
        assert decode(iter(code)) == expected
        assert decode(code=iter(code), n=7) == expected
        for bad, n in (([], -1), ([], 3), ([0], 2), ([-1], 3), ([3], 3)):
            with pytest.raises(AssertionError):
                decode(iter(bad), n)
    with pytest.raises(AssertionError):
        prufer_decode_extended([0, 1])


def test_large_without_recursion():
    n = 200000
    code = [(v * 1000003 + 97) % n for v in range(n - 2)]
    tree = prufer_decode(code)
    assert prufer_encode(tree) == code


def test_article_catalog_and_standalone(tmp_path):
    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/tree/PruferCode.md").read_text(encoding="utf-8")
    example = "\n".join(re.findall(r"```python\n(.*?)```", article, re.S))
    assert "prufer_decode(" in example and "prufer_encode(" in example
    exec(example, {})
    source, dependencies = build_standalone_code(root / "tree/PruferCode.py", root)
    assert dependencies == []
    catalog = json.loads((root / "library-catalog.json").read_text(encoding="utf-8"))
    item = next(m for m in catalog["modules"] if m["modulePath"] == "library_codex.tree.PruferCode")
    assert item["standaloneCode"] == source
    script = tmp_path / "main.py"
    example = re.sub(r"^from library_codex\..*$", "", example, flags=re.M)
    script.write_text(source + "\n" + example, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)


if __name__ == "__main__":
    test_all_codes_up_to_seven_vertices()
    test_random_roundtrip()
    test_default_and_edge_cases()
    test_invalid_encoder_inputs()
    test_all_loopless_digraphs_up_to_four_vertices()
    test_decoder_inputs()
    test_large_without_recursion()
