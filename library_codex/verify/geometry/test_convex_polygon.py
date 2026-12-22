import random
from fractions import Fraction
from itertools import combinations, product
from math import sqrt

import pytest

from library_codex.geometry.ConvexHull import convex_hull
from library_codex.geometry.ConvexPolygon import ConvexPolygon
from library_codex.geometry.PointInPolygon import point_location


def test_convex_polygon_against_general_location():
    rng = random.Random(481023)
    for _ in range(500):
        points = {(rng.randrange(-20, 21), rng.randrange(-20, 21)) for _ in range(30)}
        hull = convex_hull(points, keep_collinear=False)
        if len(hull) < 3:
            continue
        solver = ConvexPolygon(hull)
        reverse = ConvexPolygon(list(reversed(hull)))
        for _ in range(100):
            point = (rng.randrange(-25, 26), rng.randrange(-25, 26))
            expected = point_location(hull, point)
            assert solver.location(point) == expected
            assert reverse.location(point) == expected


def brute_tangents(points, point):
    x, y = point

    def contact(sign):
        candidates = []
        for a, b in points:
            if all(sign * ((a - x) * (v - y) - (b - y) * (u - x)) >= 0 for u, v in points):
                candidates.append(((a - x) ** 2 + (b - y) ** 2, (a, b)))
        return min(candidates)[1]

    return contact(-1), contact(1)


def check_queries(points, queries):
    poly = ConvexPolygon(points)
    for point in queries:
        x, y = point
        best = min(points, key=lambda p: (-x * p[0] - y * p[1], p), default=None)
        assert poly.support(point) == best
        side = point_location(points, point)
        assert poly.location(point) == side
        assert poly.contains(point) == (side >= 0)
        assert poly.contains(point, boundary=False) == (side > 0)
        expected = brute_tangents(points, point) if points and side < 0 else None
        assert poly.tangents(point) == expected


def test_empty_point_and_segment():
    for points in ([], [(0, 1)], [(2, 2), (-1, -1)], [(0, 1), (0, -2)]):
        check_queries(points, product(range(-3, 4), repeat=2))
    with pytest.raises(ValueError):
        ConvexPolygon([(0, 0), (1, 1), (2, 2)])
    with pytest.raises(ValueError):
        ConvexPolygon([(0, 0), (4, 0), (1, 1), (0, 4)])


def brute_width2(points):
    widths = []
    for (x, y), (u, v) in combinations(set(points), 2):
        a, b = y - v, u - x
        values = [a * px + b * py for px, py in points]
        widths.append(Fraction((max(values) - min(values)) ** 2, a * a + b * b))
    return min(widths, default=Fraction(0))


def test_width_against_all_point_pairs():
    rng = random.Random(122202)
    for _ in range(400):
        points = [(rng.randrange(-6, 7), rng.randrange(-6, 7)) for _ in range(rng.randrange(15))]
        expected = brute_width2(points)
        poly = ConvexPolygon(convex_hull(points))
        squared = poly.min_width2()
        assert isinstance(squared, Fraction)
        assert squared == expected
        assert poly.min_width() == pytest.approx(sqrt(expected))


def test_width_degenerate_and_parallel_edges():
    for points in ([], [(2, 1)] * 4, [(1, 1), (3, 3)], [(0, 0), (1, 2), (2, 4)]):
        poly = ConvexPolygon(convex_hull(points))
        assert poly.min_width2() == poly.min_width() == 0
    points = [(0, 0), (2, 0), (2, 0), (6, 0), (9, 4), (3, 4)]
    for i in range(len(points)):
        closed = points[i:] + points[:i + 1]
        for polygon in (closed, closed[::-1]):
            poly = ConvexPolygon(polygon)
            before = poly.tolist()
            assert poly.min_width2() == 16
            assert poly.min_width() == 4.0
            assert poly.tolist() == before
    triangle = ConvexPolygon([(0.0, 0.0), (1.5, 0.0), (0.0, 2.0)])
    assert triangle.min_width() == pytest.approx(1.2)


def test_width_nearly_equal_candidates_and_thin_triangle():
    m = 10 ** 24
    points = [(0, 0), (m, 0), (0, 1)]
    for i in range(3):
        poly = ConvexPolygon(points[i:] + points[:i])
        assert poly.min_width2() == Fraction(m * m, m * m + 1)
    poly = ConvexPolygon([(0, 0), (m, m - 1), (m + 1, m)])
    squared = Fraction(1, m * m + (m + 1) ** 2)
    assert poly.min_width2() == squared
    assert poly.min_width() == pytest.approx(sqrt(squared), abs=0)


def test_width_rescaling():
    for a in (1e-90, 1e-60, 1e60, 1e90, 10**200):
        poly = ConvexPolygon([(0, 0), (4*a, 0), (4*a, a), (0, a)])
        assert poly.min_width() / a == pytest.approx(1.0)
    m = 10**200
    poly = ConvexPolygon([(0, 0), (m, m-1), (m+1, m)])
    assert poly.min_width() * m == pytest.approx(sqrt(0.5))


def test_collinear_edges_and_rotated_origins():
    points = [(0, 0), (1, 0), (4, 0), (4, 0), (4, 3), (0, 3), (0, 1)]
    for i in range(len(points)):
        rotated = points[i:] + points[:i]
        for polygon in (rotated, rotated[::-1]):
            check_queries(polygon, product(range(-1, 6), repeat=2))
    poly = ConvexPolygon(points, validate=False)
    assert poly.location((3, 0)) == poly.location((0, 2)) == 0
    assert poly.support((1, 0)) == (4, 0)
    assert poly.tangents((6, 0)) == ((4, 0), (4, 3))


def test_random_support_and_tangents():
    rng = random.Random(1416)
    for _ in range(200):
        points = convex_hull([(rng.randrange(-9, 10), rng.randrange(-9, 10)) for _ in range(20)], True)
        i = rng.randrange(len(points))
        points = points[i:] + points[:i]
        queries = [(rng.randrange(-20, 21), rng.randrange(-20, 21)) for _ in range(12)]
        for (x, y), (u, v) in zip(points, points[1:] + points[:1]):
            queries.extend([(v - y, x - u), (2 * x - u, 2 * y - v), (2 * u - x, 2 * v - y)])
        check_queries(points[::rng.choice((-1, 1))], queries)


def test_tangent_search_on_long_chains():
    for n in (8, 9, 17, 64, 65, 128, 129):
        points = [(x, x*x) for x in range(n - 2)]
        points.extend([(n - 3, n*n), (0, n*n)])
        queries = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 2), (n, n*n)]
        for i in (0, 1, n//2, n - 2, n - 1):
            x, y = points[i]
            u, v = points[i - 1]
            queries.extend([(x, y), (y - v, u - x), (2*x - u, 2*y - v), (2*u - x, 2*v - y)])
        for offset in (0, n//2, n - 1):
            rotated = points[offset:] + points[:offset]
            check_queries(rotated, queries)
            check_queries(rotated[::-1], queries)


def test_shifted_hulls():
    rng = random.Random(55367)
    for _ in range(16):
        scale = rng.choice((-1, 1))
        offsets = sorted(rng.sample(range(-500, 501), 150))
        points = [(x * scale + 20, x*x - 2*x + 30) for x in offsets]
        pivot = rng.randrange(len(points))
        points = points[pivot:] + points[:pivot]
        queries = [(rng.randrange(-800, 801), rng.randrange(-50000, 300001)) for _ in range(30)]
        for i in rng.sample(range(len(points)), 5):
            x, y = points[i]
            u, v = points[i - 1]
            queries.extend([(x, y), (v - y, x - u), (y - v, u - x), (2*x - u, 2*y - v)])
        check_queries(points, queries)


def test_large_coordinates_and_debug_output():
    m = 10 ** 24
    points = [(m, m), (m + 1, m), (m + 4, m), (m + 4, m + 3), (m, m + 3)]
    check_queries(points, [(m + x, m + y) for x, y in product(range(-1, 6), repeat=2)])
    closed = points[::-1] + [points[-1]]
    poly = ConvexPolygon(closed)
    assert poly.n == len(points)
    assert poly.points == poly.tolist() == points
    assert str(poly) == str(points)
    assert repr(poly) == f"ConvexPolygon({points})"
    poly.tolist().clear()
    assert poly.points == points
    assert poly.support((m, -1)) == points[2]
    assert poly.tangents((m + 5, m)) == (points[2], points[3])
