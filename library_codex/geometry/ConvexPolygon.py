from library_codex.geometry.Orientation import cross


_SUPPORT_SCAN = 64
_TANGENT_SCAN = 128


def _on_segment(first, second, point):
    return (
        cross(first, second, point) == 0
        and min(first[0], second[0]) <= point[0] <= max(first[0], second[0])
        and min(first[1], second[1]) <= point[1] <= max(first[1], second[1])
    )


def _corners(points, validate):
    n = len(points)
    if n < 3:
        return points
    vertices = points
    for i in range(n):
        if vertices[i] == vertices[i - 1]:
            vertices = [p for j, p in enumerate(points) if p != points[j - 1]]
            break
    corners = vertices
    turn = 0
    for i, point in enumerate(vertices):
        side = cross(vertices[i - 1], point, vertices[(i + 1) % len(vertices)])
        if not side:
            if corners is vertices:
                corners = vertices[:i]
        else:
            if validate and turn and (turn < 0) != (side < 0):
                raise ValueError("polygon must be convex")
            turn = side
            if corners is not vertices:
                corners.append(point)
    if not turn:
        if validate:
            raise ValueError("polygon must have nonzero area")
        return [min(points), max(points)]
    if turn < 0:
        points.reverse()
        if corners is not points:
            corners.reverse()
    return corners


def _sector(points, point, reverse):
    x, y = points[0]
    dx = point[0] - x
    dy = point[1] - y
    if reverse:
        dx, dy = -dx, -dy
    lo = 1
    hi = len(points) - 1
    while hi - lo > 1:
        mid = (lo + hi) >> 1
        u, v = points[mid]
        if (u - x) * dy >= (v - y) * dx:
            lo = mid
        else:
            hi = mid
    return lo


def _transition(vertices, point, lo, hi, visible):
    if lo > hi:
        lo -= len(vertices)
    while hi - lo > 1:
        mid = (lo + hi) >> 1
        if (cross(vertices[mid], vertices[mid + 1], point) < 0) == visible:
            hi = mid
        else:
            lo = mid
    return vertices[hi]


class ConvexPolygon:
    __slots__ = ("points", "n", "_vertices", "_lo", "_hi")

    def __init__(self, polygon, validate=True):
        points = list(polygon)
        if len(points) > 1 and points[0] == points[-1]:
            points.pop()
        vertices = _corners(points, validate)
        self.points = points
        self.n = len(points)
        self._vertices = vertices
        if len(vertices) > _SUPPORT_SCAN:
            self._lo = vertices.index(min(vertices))
            self._hi = vertices.index(max(vertices))

    def location(self, point):
        points = self._vertices
        n = len(points)
        if n == 0:
            return -1
        if n == 1:
            return 0 if point == points[0] else -1
        if n == 2:
            return 0 if _on_segment(points[0], points[1], point) else -1
        first_side = cross(points[0], points[1], point)
        last_side = cross(points[0], points[-1], point)
        if first_side < 0 or last_side > 0:
            return -1
        if first_side == 0:
            return 0 if _on_segment(points[0], points[1], point) else -1
        if last_side == 0:
            return 0 if _on_segment(points[0], points[-1], point) else -1
        lower = 1
        upper = n - 1
        while upper - lower > 1:
            middle = (lower + upper) >> 1
            if cross(points[0], points[middle], point) >= 0:
                lower = middle
            else:
                upper = middle
        side = cross(points[lower], points[upper], point)
        return 1 if side > 0 else 0 if side == 0 else -1

    def contains(self, point, boundary=True):
        """Return whether the point is inside, optionally including boundary."""
        location = self.location(point)
        return location >= 0 if boundary else location > 0

    __contains__ = contains

    def support(self, direction):
        vertices = self._vertices
        if not vertices:
            return None
        dx, dy = direction
        if len(vertices) <= _SUPPORT_SCAN:
            best = vertices[0]
            score = best[0] * dx + best[1] * dy
            for p in vertices:
                value = p[0] * dx + p[1] * dy
                if value > score or (value == score and p < best):
                    best, score = p, value
            return best
        lo = self._lo
        hi = self._hi
        if not dy:
            if dx <= 0:
                return vertices[lo]
            if vertices[hi - 1][0] == vertices[hi][0]:
                hi -= 1
            return vertices[hi]
        if dy > 0:
            lo, hi = hi, lo
        if lo > hi:
            lo -= len(vertices)
        while lo < hi:
            mid = (lo + hi) >> 1
            x, y = vertices[mid]
            u, v = vertices[mid + 1]
            change = (u - x) * dx + (v - y) * dy
            if change > 0 or (not change and dy > 0):
                lo = mid + 1
            else:
                hi = mid
        return vertices[lo]

    def tangents(self, point):
        vertices = self._vertices
        n = len(vertices)
        if not n:
            return None
        if n <= 2:
            a, b = vertices[0], vertices[-1]
            side = cross(point, a, b)
            if side:
                return (a, b) if side < 0 else (b, a)
            if _on_segment(a, b, point):
                return None
            x, y = point
            da = (a[0] - x) ** 2 + (a[1] - y) ** 2
            db = (b[0] - x) ** 2 + (b[1] - y) ** 2
            p = a if da <= db else b
            return p, p
        if n <= _TANGENT_SCAN:
            a = b = None
            visible = cross(vertices[-1], vertices[0], point) < 0
            for i in range(n):
                current = cross(vertices[i], vertices[(i + 1) % n], point) < 0
                if current != visible:
                    if current:
                        a = vertices[i]
                    else:
                        b = vertices[i]
                    visible = current
            return None if a is None else (a, b)
        first = cross(vertices[0], vertices[1], point)
        last = cross(vertices[-1], vertices[0], point)
        if first < 0:
            front = 0
        elif last < 0:
            front = n - 1
        else:
            front = _sector(vertices, point, False)
            if cross(vertices[front], vertices[front + 1], point) >= 0:
                return None
        if first > 0:
            back = 0
        elif last > 0:
            back = n - 1
        else:
            back = _sector(vertices, point, True)
        return (_transition(vertices, point, back, front, True),
                _transition(vertices, point, front, back, False))

    def _width_ratio(self):
        from math import hypot

        vertices = self._vertices
        n = len(vertices)
        if n < 3:
            return 0, 1
        j = 0
        x, y = vertices[-1]
        a, b = vertices[j]
        best, scale = 0, 0
        for u, v in vertices:
            dx, dy = u - x, v - y
            while True:
                k = j + 1 if j + 1 < n else 0
                c, d = vertices[k]
                if dx * (d - b) <= dy * (c - a):
                    break
                j, a, b = k, c, d
            area = dx * (b - y) - dy * (a - x)
            if isinstance(area, float):
                area /= hypot(dx, dy)
                norm = 1.0
            else:
                norm = dx * dx + dy * dy
            squared = area * area
            if not scale or squared * scale < best * norm:
                best, scale = squared, norm
            x, y = u, v
        return best, scale

    def min_width(self):
        from math import ldexp, sqrt

        num, den = self._width_ratio()
        if isinstance(num, int) and isinstance(den, int):
            shift = (num.bit_length() - den.bit_length()) // 2
            if shift > 0:
                den <<= 2 * shift
            else:
                num <<= -2 * shift
            return ldexp(sqrt(num / den), shift)
        return sqrt(num / den)

    def min_width2(self):
        from fractions import Fraction

        num, den = self._width_ratio()
        return Fraction(num, den)

    def tolist(self):
        return self.points.copy()

    def __str__(self):
        return str(self.points)

    def __repr__(self):
        return f"ConvexPolygon({self.points!r})"
