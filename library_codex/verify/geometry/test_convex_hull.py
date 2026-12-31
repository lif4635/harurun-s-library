import random
from itertools import combinations

from library_codex.geometry.ConvexHull import convex_hull
from library_codex.geometry.Orientation import cross


def brute(points, keep):
    points = sorted(set(points))
    if len(points) <= 2:
        return points
    successor = {}
    for (ax, ay), (bx, by) in combinations(points, 2):
        turns = [ax * (by - y) + bx * (y - ay) + x * (ay - by) for x, y in points]
        if min(turns) < 0 < max(turns):
            continue
        edge = [p for p, t in zip(points, turns) if t == 0]
        if len(edge) == len(points):
            return points if keep else [points[0], points[-1]]
        if not keep:
            edge = [edge[0], edge[-1]]
        if min(turns) < 0:
            edge.reverse()
        successor.update(zip(edge, edge[1:]))
    hull = []
    point = points[0]
    for _ in range(len(successor)):
        hull.append(point)
        point = successor[point]
    return hull


def check(points):
    before = points[:]
    for keep in (False, True):
        expected = brute(points, keep)
        assert convex_hull(points, keep) == expected
        assert convex_hull(points=(p for p in points), keep_collinear=keep) == expected
    assert points == before


def test_boundaries_and_duplicates():
    for points in ([], [(1, 2)], [(1, 2)] * 50, [(1, 5), (1, -2), (1, 5)]):
        check(points)
    points = [(0, 0), (2, 0), (2, 2), (0, 2), (1, 1), (1, 0), (0, 0)]
    assert convex_hull(points) == [(0, 0), (2, 0), (2, 2), (0, 2)]
    check(points + [(2, 1), (0, 1), (1, 2), (1, 0)])
    assert convex_hull([(0, 0), (1, 0), (2, 0)], keep_collinear=True) == [
        (0, 0), (1, 0), (2, 0)
    ]


def test_random_against_supporting_lines():
    rng = random.Random(149)
    for n in range(16):
        for _ in range(20):
            check([(rng.randrange(-3, 4), rng.randrange(-3, 4)) for _ in range(n)])


def test_all_points_on_left():
    rng = random.Random(410)
    for _ in range(200):
        points = [(rng.randrange(-20, 21), rng.randrange(-20, 21))
                  for _ in range(30)]
        hull = convex_hull(points)
        if len(hull) >= 3:
            for first, second in zip(hull, hull[1:] + hull[:1]):
                assert all(cross(first, second, point) >= 0 for point in points)


def test_long_collinear_runs():
    for dx, dy in ((1, 0), (0, 1), (2, -3)):
        line = [(dx * i + 7, dy * i - 11) for i in range(-1000, 1001)]
        points = line[::-1] + line[::2]
        assert convex_hull(points) == [line[0], line[-1]]
        assert convex_hull(iter(points), True) == line


def test_unit_determinants_at_large_coordinates():
    m = 10**9
    for sign in (-1, 1):
        a = (0, 0)
        b = (m - 1, sign * (m - 2))
        c = (m, sign * (m - 1))
        assert cross(a, b, c) == sign
        check([c, b, a, b])
