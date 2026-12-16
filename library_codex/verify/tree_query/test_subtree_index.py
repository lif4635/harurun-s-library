import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

from library_codex.tools.build_library_catalog import build_standalone_code
from library_codex.tree_query.SubtreeIndex import SubtreeIndex


def test_subtree_index_parent_paths():
    rng = random.Random(782)
    for n in range(1, 36):
        for _ in range(8):
            vertices = list(range(n))
            rng.shuffle(vertices)
            parents = [-1] * n
            for i in range(1, n):
                if rng.randrange(5):
                    parents[vertices[i]] = vertices[rng.randrange(i)]
            paths = []
            for v in range(n):
                path = []
                while v != -1:
                    path.append(v)
                    v = parents[v]
                paths.append(path[::-1])
            order = sorted(range(n), key=paths.__getitem__)
            tree = SubtreeIndex(tuple(parents))
            assert tree.order == order
            assert len(tree) == n
            for u in range(n):
                left = order.index(u)
                descendants = [v for v in order if u in paths[v]]
                right = left + len(descendants)
                assert tree.tin[u] == left
                assert tree.tout[u] == right
                assert tree.subtree(u) == (left, right)
                assert tree.subtree(u, edge=True) == (left + 1, right)
                assert tree.order[left:right] == descendants
                for v in range(n):
                    assert tree.is_ancestor(u, v) is (u in paths[v])


def test_subtree_index_boundaries_and_debug():
    empty = SubtreeIndex([])
    assert len(empty) == 0
    assert empty.order == empty.tin == empty.tout == []
    with pytest.raises(IndexError):
        empty.subtree(0)
    leaf = SubtreeIndex([-1])
    assert leaf.subtree(0) == (0, 1)
    assert leaf.subtree(0, True) == (1, 1)
    assert leaf.is_ancestor(0, 0)

    parents = [3, -1, 3, -1, 0]
    tree = SubtreeIndex(parents)
    assert parents == [3, -1, 3, -1, 0]
    parents.clear()
    order = tree.tolist()
    assert order == [1, 3, 0, 4, 2]
    assert str(tree) == str(order)
    assert repr(tree) == f"SubtreeIndex(order={order})"
    order.clear()
    assert tree.order == [1, 3, 0, 4, 2]
    assert tree.subtree(3) == (1, 5)
    assert tree.is_ancestor(3, 4)
    assert not tree.is_ancestor(1, 4)


def test_subtree_index_invalid():
    for parents in ([-2], [1], [0], [1, 0], [-1, 2, 3, 1]):
        with pytest.raises(ValueError):
            SubtreeIndex(parents)
    tree = SubtreeIndex([-1])
    for v in (-1, 1):
        with pytest.raises(IndexError):
            tree.subtree(v)
        with pytest.raises(IndexError):
            tree.is_ancestor(0, v)
        with pytest.raises(IndexError):
            tree.is_ancestor(v, 0)


def test_subtree_index_deep_chain():
    n = 100_000
    tree = SubtreeIndex(list(range(1, n)) + [-1])
    assert tree.order == list(range(n - 1, -1, -1))
    assert tree.subtree(n - 1) == (0, n)
    assert tree.subtree(0, True) == (n, n)
    assert tree.is_ancestor(n - 1, 0)


def test_subtree_index_article_and_standalone(tmp_path):
    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/tree_query/SubtreeIndex.md").read_text(encoding="utf-8")
    example, = re.findall(r"```python\n(.*?)```", article, re.S)
    exec(example, {})
    source, dependencies = build_standalone_code(root / "tree_query/SubtreeIndex.py", root)
    assert dependencies == []
    script = tmp_path / "main.py"
    example = example.replace("from library_codex.tree_query.SubtreeIndex import SubtreeIndex", "")
    script.write_text(source + "\n" + example, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(script)], cwd=tmp_path, check=True, timeout=30)
