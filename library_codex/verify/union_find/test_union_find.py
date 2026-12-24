import random

import pytest

from library_codex.union_find.UnionFind import UnionFind


def test_invalid_size_and_indices():
    with pytest.raises(ValueError):
        UnionFind(-1)
    for n in (0, 1, 2, 9):
        uf = UnionFind(size=n)
        for bad in (-n - 1, -1, n, n + 1):
            for lookup in (uf.find, uf.root, uf.leader, uf.size):
                with pytest.raises(IndexError):
                    lookup(node=bad)
            for pair in (uf.same, uf.merge, uf.union, uf.unite):
                for a, b in ((bad, 0), (0, bad)):
                    with pytest.raises(IndexError):
                        pair(first=a, second=b)
            assert uf.parent == [-1] * n
            assert uf.component_count == n


def test_deep_paths_and_ties_before_enumeration():
    n = 1 << 14
    uf = UnionFind(n)
    step = 1
    while step < n:
        for i in range(0, n, 2 * step):
            assert uf.merge(i + step, i) == i + 2 * step - 1
        step *= 2
    assert uf.find(0) == n - 1
    assert uf.parent[0] > 1
    for i in range(n):
        assert uf.leader(i) == uf.root(i) == n - 1
        assert uf.size(i) == n
    assert uf.parent[-1] == -n
    assert uf.groups() == [list(range(n))]
    assert uf.component_count == 1


def test_empty_singletons_and_independent_results():
    assert UnionFind(0).groups() == []
    tree = UnionFind(5)
    assert tree.groups() == [[0], [1], [2], [3], [4]]
    tree.merge(4, 0)
    tree.merge(3, 1)
    expected = [[2], [1, 3], [0, 4]]
    groups = tree.groups()
    assert groups == expected
    assert len({id(group) for group in groups}) == 3
    groups[0].append(99)
    groups[1].clear()
    groups.clear()
    assert tree.groups() == expected
    assert str(tree) == str(expected)
    assert repr(tree) == "UnionFind(%r)" % expected
    tree.merge(0, 2)
    assert tree.groups() == [[1, 3], [0, 2, 4]]


def test_mixed_operations_against_component_labels():
    rng = random.Random(122419)
    for n in (1, 2, 7, 31, 128):
        uf = UnionFind(n)
        ids = list(range(n))
        for i in range(6 * n):
            u, v = rng.randrange(n), rng.randrange(n)
            a, b = ids[u], ids[v]
            if i % 2:
                assert uf.same(u, v) == (a == b)
            else:
                if ids.count(a) < ids.count(b):
                    a, b = b, a
                assert uf.merge(first=u, second=v) == a
                ids = [a if x == b else x for x in ids]
            assert uf.find(u) == ids[u]
            assert uf.size(v) == ids.count(ids[v])
            assert uf.component_count == len(set(ids))
        expected = [[i for i, x in enumerate(ids) if x == root] for root in sorted(set(ids))]
        assert uf.groups() == expected


def test_random_merges_and_group_order():
    rng = random.Random(121019)
    for n in range(1, 70):
        tree = UnionFind(n)
        labels = list(range(n))
        for _ in range(4 * n):
            a = rng.randrange(n)
            b = rng.randrange(n)
            first, second = labels[a], labels[b]
            root = tree.merge(a, b)
            labels = [first if label == second else label for label in labels]
            expected = {}
            for v, label in enumerate(labels):
                expected.setdefault(label, []).append(v)
            groups = tree.groups()
            assert sorted(groups) == sorted(expected.values())
            assert len(groups) == tree.component_count
            roots = [tree.find(group[0]) for group in groups]
            assert roots == sorted(roots)
            assert root == tree.find(a) == tree.find(b)
            for group in groups:
                assert tree.size(group[0]) == len(group)
            assert tree.groups() == groups


def test_balanced_forest_and_path_compression():
    tree = UnionFind(1024)
    step = 1
    while step < 128:
        for i in range(0, tree.n, 2 * step):
            tree.merge(i + step, i)
        step *= 2
    expected = [list(range(i, i + 128)) for i in range(0, tree.n, 128)]
    assert tree.groups() == expected
    for v in range(tree.n):
        root = tree.find(v)
        assert tree.parent[v] < 0 or tree.parent[v] == root
    tree.merge(0, 1023)
    assert sorted(map(len, tree.groups())) == [128] * 6 + [256]
