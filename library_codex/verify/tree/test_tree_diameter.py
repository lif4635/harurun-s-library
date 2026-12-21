import random

import pytest

from library_codex.tree.TreeDiameter import (
    diameter,
    tree_center,
    tree_diameter,
    tree_farthest,
    tree_metric_center,
)


def naive_farthest(tree):
    dist, to = [], []
    for start in range(len(tree)):
        values = [None] * len(tree)
        values[start] = 0
        stack = [start]
        while stack:
            v = stack.pop()
            for edge in tree[v]:
                u, w = (edge, 1) if isinstance(edge, int) else edge
                if values[u] is None:
                    values[u] = values[v] + w
                    stack.append(u)
        dist.append(max(values))
        to.append(values.index(dist[-1]))
    return dist, to


def test_empty_and_singleton():
    assert tree_farthest([]) == ([], [])
    assert tree_farthest([[]]) == ([0], [0])
    assert tree_diameter([]) == (0, [])
    assert tree_diameter([[]]) == (0, [0])
    assert tree_center([]) == []
    assert tree_center([[]]) == [0]
    assert tree_metric_center([]) == (0, (-1, -1, 0))
    assert tree_metric_center([[]]) == (0, (0, 0, 0))


def test_weighted_tree_diameter_against_all_pairs():
    rng = random.Random(290174)
    for size in range(1, 100):
        tree = [[] for _ in range(size)]
        for node in range(1, size):
            parent = rng.randrange(node)
            weight = rng.randrange(1, 21)
            tree[node].append((parent, weight))
            tree[parent].append((node, weight))
        expected = naive_farthest(tree)
        assert tree_farthest(tree) == expected
        distance, path = tree_diameter(tree)
        assert distance == diameter(tree) == max(expected[0])
        assert len(path) == len(set(path))
        actual = 0
        for first, second in zip(path, path[1:]):
            actual += next(weight for other, weight in tree[first] if other == second)
        assert actual == distance


def test_weighted_tree_metric_center_vertex_and_edge():
    tree = [[(1, 2)], [(0, 2), (2, 4)], [(1, 4)]]
    assert tree_center(tree) == [1]
    assert tree_metric_center(tree) == (3, (1, 2, 1))
    unweighted = [[1], [0, 2], [1, 3], [2]]
    assert tree_center(unweighted) == [1, 2]
    assert tree_metric_center(unweighted) == (1.5, (1, 2, 0.5))
    assert tree_metric_center([[1], [0, 2], [1]]) == (1, (1, 1, 0))


def test_farthest_signed_and_tied():
    assert tree_farthest([[1], [0, 2], [1, 3], [2]]) == ([3, 2, 2, 3], [3, 3, 0, 0])
    tree = [[(1, 4)], [(0, 4), (2, -10)], [(1, -10), (3, 3)], [(2, 3)]]
    assert tree_farthest(tree) == ([4, 4, 3, 3], [1, 0, 3, 2])
    assert tree_farthest([[(1, -1)], [(0, -1)]]) == ([0, 0], [0, 1])
    zeros = [[(2, 0)], [(2, 0)], [(1, 0), (0, 0)]]
    assert tree_farthest(zeros) == ([0, 0, 0], [0, 0, 0])
    star = [[3, 2, 1], [0], [0], [0]]
    assert tree_farthest(star) == ([1, 2, 2, 2], [1, 2, 1, 1])


def test_farthest_random_against_all_pairs():
    rng = random.Random(20261221)
    for size in range(2, 36):
        for weighted in (False, True):
            for _ in range(6):
                tree = [[] for _ in range(size)]
                order = rng.sample(range(size), size)
                for i in range(1, size):
                    u, v = order[rng.randrange(i)], order[i]
                    w = rng.randrange(-3, 4)
                    tree[u].append((v, w) if weighted else v)
                    tree[v].append((u, w) if weighted else u)
                expected = naive_farthest(tree)
                assert tree_farthest(tree) == expected
                for row in tree:
                    rng.shuffle(row)
                assert tree_farthest(tree) == expected


@pytest.mark.parametrize("tree", [
    [[], []],
    [[0]],
    [[1, 1], [0, 0]],
    [[1, 2], [0, 2], [0, 1]],
    [[1, 2], [0, 2], [0, 1], []],
    [[], [2, 3], [1, 3], [1, 2]],
    [[-1]],
    [[-1], [0]],
    [[(2, -1)], [(0, -1)]],
    [[1], []],
    [[1], [0, 0]],
    [[(1, 3)], [(0, 4)]],
])
def test_farthest_rejects_invalid_tree(tree):
    with pytest.raises(ValueError):
        tree_farthest(tree)


def test_farthest_deep_path():
    n = 30001
    tree = [[] for _ in range(n)]
    for i in range(1, n):
        tree[i - 1].append(i)
        tree[i].append(i - 1)
    dist, to = tree_farthest(tree)
    assert dist == [max(i, n - 1 - i) for i in range(n)]
    assert to == [n - 1 if i < n // 2 else 0 for i in range(n)]
