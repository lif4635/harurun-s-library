from itertools import combinations
from random import Random

import pytest

from library_codex.graph.DAGAntichain import maximum_antichain


def _closure(graph):
    result = []
    for source in range(len(graph)):
        seen = bytearray(len(graph))
        stack = [source]
        while stack:
            vertex = stack.pop()
            for to in graph[vertex]:
                if not seen[to]:
                    seen[to] = 1
                    stack.append(to)
        result.append(seen)
    return result


def _brute_antichain_size(graph):
    closure = _closure(graph)
    answer = 0
    for mask in range(1 << len(graph)):
        selected = [v for v in range(len(graph)) if mask >> v & 1]
        if all(
            not closure[first][second] and not closure[second][first]
            for first, second in combinations(selected, 2)
        ):
            answer = max(answer, len(selected))
    return answer


def test_maximum_antichain_matches_subset_enumeration():
    rng = Random(4109)
    for n in range(9):
        for _ in range(80):
            order = list(range(n))
            rng.shuffle(order)
            graph = [[] for _ in range(n)]
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.randrange(4) == 0:
                        graph[order[i]].append(order[j])
            answer = maximum_antichain(graph)
            closure = _closure(graph)
            assert len(answer) == _brute_antichain_size(graph)
            assert all(
                not closure[first][second] and not closure[second][first]
                for first, second in combinations(answer, 2)
            )


def test_maximum_antichain_rejects_cycles():
    with pytest.raises(ValueError):
        maximum_antichain([[1], [0]])
