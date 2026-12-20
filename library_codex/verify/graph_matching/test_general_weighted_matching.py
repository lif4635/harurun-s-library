import random

from library_codex.graph_matching.GeneralWeightedMatching import GeneralWeightedMatching


def _brute(weights):
    n = len(weights)
    dp = [0] * (1 << n)
    for mask in range(1, 1 << n):
        first_bit = mask & -mask
        first = first_bit.bit_length() - 1
        without = mask ^ first_bit
        best = dp[without]
        rest = without
        while rest:
            bit = rest & -rest
            second = bit.bit_length() - 1
            best = max(best, weights[first][second] + dp[without ^ bit])
            rest ^= bit
        dp[mask] = best
    return dp[-1]


def _check(n, edges):
    weights = [[0] * n for _ in range(n)]
    matching = GeneralWeightedMatching(n)
    for u, v, w in edges:
        matching.add_edge(u, v, w)
        if u != v:
            weights[u][v] = weights[v][u] = max(weights[u][v], w)
    expected = _brute(weights)
    for _ in range(2):
        mate = matching.run()
        assert len(mate) == n
        score = 0
        for u, v in enumerate(mate):
            if v == -1:
                continue
            assert 0 <= v < n and mate[v] == u and weights[u][v] > 0
            if u < v:
                score += weights[u][v]
        assert score == expected


def test_general_weighted_matching_against_subset_dp():
    rng = random.Random(333)
    for n in range(1, 12):
        for _ in range(100):
            _check(n, [(u, v, rng.randrange(1, 1000))
                       for u in range(n) for v in range(u + 1, n) if rng.randrange(4)])


def test_sparse_and_dense_multigraphs():
    rng = random.Random(26455)
    for n in range(2, 11):
        for m in (n, n * n):
            for _ in range(12):
                _check(n, [(rng.randrange(n), rng.randrange(n), rng.randrange(-2, 6))
                           for _ in range(m)])


def test_nested_odd_cycles_and_disconnected_vertices():
    edges = [(0, 1, 12), (1, 2, 12), (2, 0, 12), (3, 4, 12),
             (1, 3, 10), (2, 4, 10), (0, 5, 8),
             (6, 7, 7), (7, 8, 7), (8, 6, 7)]
    _check(10, edges)
    _check(10, [(9 - v, 9 - u, w) for u, v, w in reversed(edges)])


def test_large_weights_and_weight_before_cardinality():
    w = 10 ** 18
    _check(4, [(0, 1, w), (1, 2, w + 1), (2, 3, w), (3, 0, w)])
    _check(4, [(0, 1, w), (1, 2, 2 * w + 1), (2, 3, w)])


def test_repeat_after_odd_cycle_with_unmatched_vertex():
    matching = GeneralWeightedMatching(3)
    for edge in [(0, 1, 3), (0, 2, 739), (1, 2, 610)]:
        matching.add_edge(*edge)
    result = matching.run()
    assert result == [2, -1, 0]
    result[0] = -1
    assert matching.run() == [2, -1, 0]


def test_empty_parallel_and_nonpositive_edges():
    assert GeneralWeightedMatching(0).run() == []
    assert GeneralWeightedMatching(5).run() == [-1] * 5
    matching = GeneralWeightedMatching(5)
    for u, v, w in [(0, 0, 100), (0, 1, 3), (1, 0, 8), (0, 1, 2),
                    (1, 2, -9), (2, 3, 0), (3, 4, 7)]:
        matching.add_edge(u, v, w)
    assert matching.run() == [1, 0, -1, 4, 3]
    assert matching.run() == [1, 0, -1, 4, 3]

