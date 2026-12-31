import random

from library_codex.spatial_structure.UnionRectangle import (
    UnionRectangle,
    union_rectangle_area,
    union_rectangle_perimeter,
)


def test_union_rectangle_boundaries_and_repeated_run():
    assert union_rectangle_area([]) == 0
    assert union_rectangle_area([(0, 0, 0, 5), (5, 2, 0, 1)]) == 0
    assert union_rectangle_area([(0, 2, 0, 2)] * 100) == 4
    assert union_rectangle_area([(0, 1, 0, 2), (1, 3, 0, 2)]) == 6
    assert union_rectangle_area([(-10**20, 10**20, -10**20, 10**20)]) == 4 * 10**40
    for count in (1, 2, 3, 7, 8, 9, 31, 32, 33, 127, 128, 129):
        rectangles = [(i, i + 2, i, i + 2) for i in range(count)]
        original = rectangles[:]
        assert union_rectangle_area(iter(rectangles)) == 3 * count + 1
        assert rectangles == original
        assert union_rectangle_area([(a, b, 0, 1) for a, b, _, _ in rectangles]) == count + 1
    solver = UnionRectangle()
    assert solver.perimeter() == 0
    solver.add(0, 2, 0, 2)
    assert solver.run() == solver.run() == 4
    assert solver.perimeter() == solver.perimeter() == 8
    solver.add(1, 3, 1, 3)
    assert solver.perimeter() == 12
    assert solver.run() == 7
    assert solver.tolist() == [(0, 2, 0, 2), (1, 3, 1, 3)]
    assert str(solver) == str(solver.tolist())
    assert repr(solver) == "UnionRectangle(" + str(solver.tolist()) + ")"
    copied = solver.tolist()
    copied.clear()
    assert solver.run() == 7
    assert solver.perimeter() == 12


def test_union_rectangle_perimeter_boundaries():
    frame = [(0, 4, 0, 1), (0, 4, 3, 4), (0, 1, 1, 3), (3, 4, 1, 3)]
    invalid = [(0, 0, 0, 5), (5, 2, 0, 1), (0, 2, 3, 3), (0, 2, 3, 1)]
    cases = [
        ([], 0),
        (invalid, 0),
        (invalid + [(0, 2, 0, 2)] * 100, 8),
        ([(0, 1, 0, 2), (1, 3, 0, 2)], 10),
        ([(0, 1, 0, 1), (1, 2, 1, 2)], 8),
        ([(0, 2, 0, 3), (2, 5, 1, 4), (1, 2, 0, 1)], 18),
        ([(0, 2, 0, 1), (2, 4, 2, 3), (4, 5, 2, 3)], 14),
        (frame, 24),
        (frame + [(1, 3, 1, 3)], 16),
        ([(-10**20, 10**20, -10**20, 10**20)], 8 * 10**20),
    ]
    for rectangles, expected in cases:
        original = rectangles[:]
        assert union_rectangle_perimeter(rectangles=rectangles) == expected
        assert rectangles == original
        assert union_rectangle_perimeter(reversed(rectangles)) == expected
        assert union_rectangle_perimeter((b, t, l, r) for l, r, b, t in rectangles) == expected


def test_union_rectangle_common_span():
    spans = [(-9, -5), (-5, 0), (-6, -4), (2, 3), (4, 10), (5, 6)]
    for rectangles in ([(a, b, -2, 3) for a, b in spans], [(-2, 3, a, b) for a, b in spans]):
        assert union_rectangle_area(reversed(rectangles)) == 16 * 5
        assert union_rectangle_perimeter(reversed(rectangles)) == 2 * (16 + 3 * 5)


def _unit_cells(rectangles):
    return {(x, y) for l, r, b, t in rectangles for x in range(l, r) for y in range(b, t)}


def _exposed_edges(cells):
    return sum((x + dx, y + dy) not in cells for x, y in cells
               for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))


def test_union_rectangle_non_power_of_two_intervals():
    for size in (3, 5, 7, 9, 15, 17, 31, 33):
        rectangles = [(i, i + 3, i * i, (i + 1) ** 2) for i in range(size)]
        rectangles.extend([(1, size, 0, size * size), (0, size + 1, 1, (size - 1) ** 2)])
        cells = _unit_cells(rectangles)
        perimeter = _exposed_edges(cells)
        for regions in (rectangles, [(b, t, l, r) for l, r, b, t in rectangles]):
            assert union_rectangle_area(regions) == len(cells)
            assert union_rectangle_perimeter(regions) == perimeter


def _random_rectangles(rng, bound):
    rectangles = []
    for _ in range(rng.randrange(20)):
        left, right = sorted((rng.randint(-bound, bound), rng.randint(-bound, bound)))
        bottom, top = sorted((rng.randint(-bound, bound), rng.randint(-bound, bound)))
        rectangles.append((left, right, bottom, top))
    return rectangles


def test_union_rectangle_area_against_unit_cells():
    rng = random.Random(131)
    for _ in range(20_000):
        rectangles = _random_rectangles(rng, 10)
        cells = _unit_cells(rectangles)
        assert union_rectangle_area(rectangles) == len(cells)
        solver = UnionRectangle()
        for rectangle in rectangles:
            solver.add(*rectangle)
        assert solver.run() == len(cells)


def test_union_rectangle_perimeter_against_exposed_edges():
    rng = random.Random(132)
    for _ in range(3000):
        rectangles = _random_rectangles(rng, 6)
        expected = _exposed_edges(_unit_cells(rectangles))
        assert union_rectangle_perimeter(rectangles) == expected
        solver = UnionRectangle()
        for rectangle in rectangles:
            solver.add(*rectangle)
        assert solver.perimeter() == expected
