import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from library_codex.graph.CSRGraph import (
    CSRGraph,
    CSRLowLink,
    CSRSCC,
    bfs_csr,
    bipartite_coloring_csr,
    connected_components_csr,
    dijkstra_csr,
    scc_ids_csr,
    topological_sort_csr,
    zero_one_bfs_csr,
)
from library_codex.graph_connectivity.LowLink import LowLink
from library_codex.shortest_path.BFS import bfs
from library_codex.graph_connectivity.BipartiteColoring import bipartite_coloring
from library_codex.graph_connectivity.ConnectedComponents import connected_components
from library_codex.shortest_path.Dijkstra import dijkstra
from library_codex.graph.TopologicalSort import topological_sort
from library_codex.shortest_path.ZeroOneBFS import zero_one_bfs
from library_codex.graph_connectivity.StronglyConnectedComponents import SCC


def adjacency(n, edges, directed=True):
    graph = [[] for _ in range(n)]
    for source, target, weight in edges:
        graph[source].append((target, weight))
        if not directed:
            graph[target].append((source, weight))
    return graph


def test_csr_layout_transpose_and_edge_ids():
    edges = [(0, 1, 4), (2, 0, 7), (0, 1, 9), (1, 1, 3)]
    graph = CSRGraph(3, edges)
    assert [list(graph.neighbors(v)) for v in range(3)] == [
        [(1, 4, 0), (1, 9, 2)],
        [(1, 3, 3)],
        [(0, 7, 1)],
    ]
    reverse = graph.transpose()
    assert [list(reverse.neighbors(v)) for v in range(3)] == [
        [(2, 7, 1)],
        [(0, 4, 0), (0, 9, 2), (1, 3, 3)],
        [],
    ]
    undirected = CSRGraph(3, edges, directed=False)
    assert undirected.arc_count == 2 * len(edges)
    assert sum(1 for row in range(3) for _ in undirected.neighbors(row)) == 8


def test_csr_from_symmetric_undirected_adjacency():
    adjacency = [
        [(1, 4), (1, 9)],
        [(0, 4), (0, 9), (1, 3), (1, 3), (2, 5)],
        [(1, 5)],
    ]
    graph = CSRGraph.from_adjacency(adjacency, directed=False)
    assert not graph.directed
    assert graph.m == 4
    assert graph.arc_count == sum(map(len, adjacency))
    assert sorted(graph.weight) == [3, 3, 4, 4, 5, 5, 9, 9]
    assert all(graph.edge_id.count(edge) == 2 for edge in range(graph.m))

    broken = [[1], []]
    try:
        CSRGraph.from_adjacency(broken, directed=False)
    except ValueError:
        pass
    else:
        raise AssertionError("asymmetric undirected adjacency must fail")


def test_csr_algorithms_accept_adjacency_lists_directly():
    weighted = [[(1, 4), (2, 1)], [(3, 2)], [(1, 1), (3, 8)], []]
    assert dijkstra_csr(weighted, 0)[0] == [0, 2, 1, 4]
    assert zero_one_bfs_csr([[(1, 0), (2, 1)], [(2, 0)], []], 0)[0] == [0, 0, 0]
    assert bfs_csr([[1, 2], [3], [3], []], 0)[0] == [0, 1, 1, 2]

    dag = [[1, 2], [3], [3], []]
    order = topological_sort_csr(dag)
    assert order is not None
    assert all(order.index(source) < order.index(target)
               for source, row in enumerate(dag) for target in row)

    undirected = [[1], [0, 2], [1], []]
    component, groups = connected_components_csr(undirected)
    assert component[0] == component[1] == component[2]
    assert component[3] != component[0]
    assert sorted(map(sorted, groups)) == [[0, 1, 2], [3]]
    assert bipartite_coloring_csr(undirected) is not None

    directed = [[1], [0, 2], [3], [2]]
    count, component = scc_ids_csr(directed)
    assert count == 2
    assert component[0] == component[1]
    assert component[2] == component[3]
    assert component[0] != component[2]
    assert CSRSCC(directed).component == component

    lowlink = CSRLowLink(undirected)
    assert set(lowlink.bridges) == {(0, 1), (1, 2)}
    assert lowlink.articulation == [1]


def test_csr_shortest_paths_with_partial_search_and_unreachable_vertices():
    graph = CSRGraph(4, [(0, 1, 1), (0, 2, 9), (1, 2, 1), (2, 3, 1)])
    inf = float("inf")
    assert dijkstra_csr(graph, goal=1) == ([0, 1, 9, inf], [-1, 0, 0, -1])
    assert dijkstra_csr(graph) == ([0, 1, 2, 3], [-1, 0, 1, 2])
    assert bfs_csr(graph, goal=1) == ([0, 1, 1, -1], [-1, 0, 0, -1])
    assert bfs_csr(graph) == ([0, 1, 1, 2], [-1, 0, 0, 2])
    binary = CSRGraph(4, [(0, 1, 0), (1, 2, 1)])
    assert zero_one_bfs_csr(binary) == ([0, 0, 1, inf], [-1, 0, 1, -1])


@pytest.mark.parametrize("w", [3, (1 << 110) + 1, 0.5])
def test_csr_dijkstra_ties_and_sink_goal(w):
    graph = CSRGraph(8, [
        (0, 3, w), (0, 2, w + 1), (0, 2, w), (0, 1, w),
        (3, 4, 0), (1, 4, 0), (3, 7, w), (7, 5, 1),
    ])
    inf = float("inf")
    partial = [0, w, w, w, w, inf, inf, inf], [-1, 0, 0, 0, 1, -1, -1, -1]
    full = [0, w, w, w, w, 2 * w + 1, inf, 2 * w], [-1, 0, 0, 0, 1, 7, -1, 3]
    for check in (True, False):
        assert dijkstra_csr(graph, goal=2, check_nonnegative=check) == partial
        assert dijkstra_csr(graph, goal=6, check_nonnegative=check) == full


def test_csr_dijkstra_checks_unreachable_negative_edges_before_stopping():
    graph = CSRGraph(3, [(0, 1, 1), (2, 2, -1)])
    with pytest.raises(ValueError):
        dijkstra_csr(graph, goal=0)
    assert dijkstra_csr(graph, check_nonnegative=False)[0] == [0, 1, float("inf")]


def test_csr_dijkstra_mixed_queue_keeps_pending_vertices():
    edges = [
        (0, 1, 1), (0, 2, 7), (0, 3, 4), (0, 4, 10),
        (1, 2, 0.5), (2, 5, 2.5), (3, 5, 0), (4, 5, 1), (5, 6, 1),
    ]
    graph = CSRGraph(7, edges)
    assert dijkstra_csr(graph) == ([0, 1, 1.5, 4, 10, 4, 5], [-1, 0, 1, 0, 0, 2, 5])
    assert dijkstra_csr(graph, goal=3)[0][-1] == float("inf")


def test_csr_dijkstra_mixed_weights_against_relaxation():
    rng = random.Random(8205)
    for n in range(2, 20):
        edges = [(0, 1, 2)] + [
            (rng.randrange(n), rng.randrange(n), rng.choice([0, 1, 0.25, 3.5]))
            for _ in range(4 * n)
        ]
        expected = [0] + [float("inf")] * (n - 1)
        for _ in range(n - 1):
            for u, v, w in edges:
                expected[v] = min(expected[v], expected[u] + w)
        graph = CSRGraph(n, edges)
        assert dijkstra_csr(graph)[0] == expected
        assert dijkstra_csr(graph, check_nonnegative=False)[0] == expected


def test_csr_shortest_paths_random_against_existing():
    rng = random.Random(8201)
    for n in range(1, 100):
        edges = [
            (rng.randrange(n), rng.randrange(n), rng.randrange(30))
            for _ in range(rng.randrange(4 * n + 1))
        ]
        plain = adjacency(n, edges)
        graph = CSRGraph(n, edges)
        for start in rng.sample(range(n), min(n, 4)):
            assert dijkstra_csr(graph, start) == dijkstra(plain, start)
            goal = (start + n // 2) % n
            assert dijkstra_csr(graph, start, goal, False) == dijkstra(plain, start, goal)

        binary_edges = [(u, v, w & 1) for u, v, w in edges]
        binary_plain = adjacency(n, binary_edges)
        binary_graph = CSRGraph(n, binary_edges)
        start = rng.randrange(n)
        assert zero_one_bfs_csr(binary_graph, start)[0] == zero_one_bfs(binary_plain, start)[0]
        unweighted = [[target for target, _ in row] for row in plain]
        assert bfs_csr(graph, start)[0] == bfs(unweighted, start)[0]


def test_csr_topological_boundaries_and_degrees():
    graph = [[(2, -1), (2, 4)], [], [(1, 0)]]
    degrees = [0, 1, 2]
    for dag in (graph, CSRGraph.from_adjacency(graph)):
        for lex in (False, True):
            assert topological_sort_csr(dag, lex, check_unique=True) == ([0, 2, 1], True)
            assert topological_sort_csr(dag, lex, in_deg=degrees) == [0, 2, 1]
            assert degrees == [0, 1, 2]
        with pytest.raises(ValueError):
            topological_sort_csr(dag, in_deg=[])
    with pytest.raises(ValueError):
        topological_sort_csr(CSRGraph(2, [(0, 1)], directed=False), check_unique=True)
    for lex in (False, True):
        assert topological_sort_csr(CSRGraph(0), lex, check_unique=True) == ([], True)
        assert topological_sort_csr([[1, 2], [3], [3], [3]], lex, check_unique=True) == (None, False)


def test_csr_topological_components_and_bipartite():
    rng = random.Random(8204)
    for n in range(1, 120):
        permutation = list(range(n))
        rng.shuffle(permutation)
        position = [0] * n
        for index, vertex in enumerate(permutation):
            position[vertex] = index
        dag_edges = []
        for _ in range(rng.randrange(5 * n + 1)):
            first = rng.randrange(n)
            second = rng.randrange(n)
            if position[first] < position[second]:
                dag_edges.append((first, second, 1))
        dag = CSRGraph(n, dag_edges)
        plain_dag = adjacency(n, dag_edges)
        order = topological_sort_csr(dag)
        assert order is not None
        assert all(order.index(u) < order.index(v) for u, v, _ in dag_edges)
        assert topological_sort_csr(dag, True) == topological_sort(plain_dag, True)
        degrees = [0] * n
        for _, v, _ in dag_edges:
            degrees[v] += 1
        for lex in (False, True):
            expected = topological_sort(plain_dag, lex, check_unique=True)
            assert topological_sort_csr(dag, lex, check_unique=True, in_deg=tuple(degrees)) == expected

        edges = [
            (rng.randrange(n), rng.randrange(n), 1)
            for _ in range(rng.randrange(4 * n + 1))
        ]
        graph = CSRGraph(n, edges, directed=False)
        plain = adjacency(n, edges, directed=False)
        component, groups = connected_components_csr(graph)
        expected_component, expected_groups = connected_components(plain)
        assert len(groups) == len(expected_groups)
        for first in range(n):
            for second in range(n):
                assert (component[first] == component[second]) == (
                    expected_component[first] == expected_component[second]
                )
        color = bipartite_coloring_csr(graph)
        expected_color = bipartite_coloring(plain)
        assert (color is None) == (expected_color is None)
        if color is not None:
            assert all(color[u] != color[v] for u, v, _ in edges)

    cyclic = CSRGraph(3, [(0, 1), (1, 2), (2, 0)])
    assert topological_sort_csr(cyclic) is None


def test_csr_scc_requires_mutual_reachability():
    solver = CSRSCC([[1], [0, 2], []], build_dag=False)
    assert solver.same(0, 1)
    assert not solver.same(0, 2)
    assert not solver.same(2, 0)
    assert solver[0] == solver[1] < solver[2]
    assert solver.dag is None


def test_csr_scc_random_against_existing():
    rng = random.Random(8202)
    for n in range(1, 120):
        edges = [
            (rng.randrange(n), rng.randrange(n), 1)
            for _ in range(rng.randrange(6 * n + 1))
        ]
        plain = adjacency(n, edges)
        graph = CSRGraph(n, edges)
        expected = SCC(plain)
        result = CSRSCC(graph)
        count, component = scc_ids_csr(graph)
        assert count == result.count
        assert component == result.component
        for first in range(n):
            for second in range(n):
                assert result.same(first, second) == expected.same(first, second)
        assert sorted(v for group in result.groups for v in group) == list(range(n))
        assert all(group < other for group, row in enumerate(result.dag) for other in row)


def test_csr_lowlink_random_multigraph_against_existing():
    rng = random.Random(8203)
    for n in range(9):
        for _ in range(800):
            edges = [] if n == 0 else [
                (rng.randrange(n), rng.randrange(n))
                for _ in range(rng.randrange(18))
            ]
            expected = LowLink(n, edges)
            result = CSRLowLink(n, edges)
            assert result.order == expected.order
            assert result.low == expected.low
            assert result.parent == expected.parent
            assert result.parent_edge == expected.parent_edge
            assert result.is_bridge == expected.is_bridge
            assert result.is_articulation == expected.is_articulation
            assert set(result.bridge_ids) == set(expected.bridge_ids)


def test_csr_deep_paths_without_recursion():
    n = 100000
    directed_edges = [(vertex, vertex + 1, 1) for vertex in range(n - 1)]
    graph = CSRGraph(n, directed_edges)
    assert topological_sort_csr(graph, check_unique=True) == (list(range(n)), True)
    assert dijkstra_csr(graph)[0][-1] == n - 1
    assert bfs_csr(graph)[0][-1] == n - 1
    solver = CSRSCC(graph, build_dag=False)
    assert solver.count == n
    lowlink = CSRLowLink(n, ((v, v + 1) for v in range(n - 1)))
    assert len(lowlink.bridge_ids) == n - 1
    assert lowlink.articulation == list(range(1, n - 1))


def test_csr_article_and_standalone(tmp_path):
    from library_codex.tools.build_library_catalog import build_standalone_code

    root = Path(__file__).resolve().parents[2]
    article = (root / "docs/articles/graph/CSRGraph.md").read_text(encoding="utf-8")
    examples = re.findall(r"```python\n(.*?)```", article, re.S)
    assert examples
    for sample in examples:
        exec(sample, {})
    bundle, _ = build_standalone_code(root / "graph/CSRGraph.py", root)
    assert "from library_codex" not in bundle
    path = tmp_path / "csr.py"
    code = re.sub(r"(?m)^from library_codex.*$", "", "\n".join(examples))
    path.write_text(bundle + "\n" + code, encoding="utf-8")
    subprocess.run([sys.executable, "-I", str(path)], cwd=tmp_path, check=True, timeout=30)
