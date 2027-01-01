from itertools import product
import random

from library_codex.graph_flow.MinCostBFlow import MinCostBFlow


def brute(vertex_count, edges, supply):
    best = None
    ranges = [range(lower, upper + 1) for _, _, lower, upper, _ in edges]
    for flows in product(*ranges):
        balance = [0] * vertex_count
        cost = 0
        for flow, edge in zip(flows, edges):
            source, target, _, _, edge_cost = edge
            balance[source] += flow
            balance[target] -= flow
            cost += flow * edge_cost
        if balance != supply:
            continue
        if best is None or cost < best:
            best = cost
    return best


def check_certificate(solver, supply, total_cost):
    dual = solver.dual
    assert len(dual) == len(supply)
    balance = [0] * len(supply)
    actual_cost = 0
    for source, target, lower, upper, cost, flow in solver.edges():
        assert lower <= flow <= upper
        balance[source] += flow
        balance[target] -= flow
        actual_cost += cost * flow
        if flow < upper:
            assert cost + dual[source] - dual[target] >= 0
        if flow > lower:
            assert -cost + dual[target] - dual[source] >= 0
    assert balance == supply
    assert actual_cost == total_cost


def check_small(edges, supply):
    expected = brute(len(supply), edges, supply)
    solver = MinCostBFlow(len(supply))
    for vertex, value in enumerate(supply):
        solver.add_supply(vertex, value)
    for edge in edges:
        solver.add_edge(*edge)
    if expected is None:
        assert solver.run() == (False, 0)
        return
    assert solver.run() == (True, expected)
    assert [edge[:5] for edge in solver.edges()] == edges
    check_certificate(solver, supply, expected)


def test_min_cost_b_flow_exhaustive_random_small():
    rng = random.Random(719834)
    for vertex_count in range(1, 6):
        for _ in range(1200):
            edge_count = rng.randrange(8)
            edges = []
            for _ in range(edge_count):
                source = rng.randrange(vertex_count)
                target = rng.randrange(vertex_count)
                lower = rng.randrange(-2, 3)
                upper = lower + rng.randrange(4)
                cost = rng.randrange(-5, 6)
                edges.append((source, target, lower, upper, cost))
            supply = [rng.randrange(-3, 4) for _ in range(vertex_count - 1)]
            supply.append(-sum(supply))
            check_small(edges, supply)


def test_feasible_signed_cycles_against_enumeration():
    rng = random.Random(81460)
    for n in (3, 5, 7):
        for _ in range(30):
            order = rng.sample(range(n), n)
            supply = [0] * n
            edges = []
            for u, v in zip(order, order[1:] + order[:1]):
                flow = rng.randrange(-2, 3)
                cost = rng.choice((-10**9, -1, 0, 1, 10**9))
                edges.append((u, v, flow - 1, flow + 1, cost))
                supply[u] += flow
                supply[v] -= flow
            check_small(edges, supply)


def test_parallel_fixed_and_zero_cost_edges():
    check_small([], [])
    check_small([], [1])
    edges = [
        (0, 1, -3, -1, 0),
        (0, 1, -1, 2, 0),
        (1, 2, -2, 1, 0),
        (2, 0, -1, -1, 0),
        (1, 1, -2, 2, 0),
    ]
    check_small(edges, [2, -1, -1])
    check_small(edges, [3, -2, -1])
    check_small(edges + [(0, 1, 0, 2, -1), (1, 1, -2, 0, 7)], [2, -1, -1])


def test_negative_cycles_self_loops_and_infeasible():
    solver = MinCostBFlow(3)
    first = solver.add_edge(0, 1, 0, 10, 5)
    second = solver.add_edge(1, 2, 0, 10, -8)
    third = solver.add_edge(2, 0, 0, 10, 1)
    loop = solver.add_edge(1, 1, -4, 7, -3)
    feasible, cost = solver.run()
    assert feasible
    assert [solver.get_flow(i) for i in (first, second, third)] == [10, 10, 10]
    assert solver.get_flow(loop) == 7
    assert cost == -41
    check_certificate(solver, [0] * 3, cost)
    impossible = MinCostBFlow(2)
    impossible.add_supply(0, 1)
    impossible.add_supply(1, -1)
    assert impossible.run() == (False, 0)


def test_large_banded_transport():
    size = 10000
    solver = MinCostBFlow(size)
    solver.add_supply(0, 10**9)
    solver.add_supply(size - 1, -(10**9))
    edge_ids = []
    for vertex in range(size - 1):
        edge_ids.append(
            solver.add_edge(vertex, vertex + 1, 0, 10**9, vertex % 17 - 8)
        )
        solver.add_edge(vertex + 1, vertex, 0, 10**9, 20)
    feasible, cost = solver.run()
    assert feasible
    assert all(solver.get_flow(edge_id) == 10**9 for edge_id in edge_ids)
    assert cost == sum(vertex % 17 - 8 for vertex in range(size - 1)) * 10**9
    check_certificate(solver, [10**9] + [0] * (size - 2) + [-10**9], cost)


def test_long_reverse_residual_path():
    n = 1025
    solver = MinCostBFlow(n)
    solver.add_supply(0, 1)
    solver.add_demand(n - 1, 1)
    for i in range(n - 1):
        solver.add_edge(i, i + 1, 0, 2, int(i == n - 2))
    assert solver.run() == (True, 1)
    check_certificate(solver, [1] + [0] * (n - 2) + [-1], 1)


def test_negative_unit_cycle_and_zero_cost_edges():
    for n in range(2, 17):
        for rotation in range(n):
            solver = MinCostBFlow(n)
            for i in range(n):
                solver.add_edge((i + rotation) % n, (i + rotation + 1) % n, 0, 13, -1 if i == 0 else 0)
            assert solver.run() == (True, -13)
            assert all(solver.get_flow(i) == 13 for i in range(n))
            check_certificate(solver, [0] * n, -13)
