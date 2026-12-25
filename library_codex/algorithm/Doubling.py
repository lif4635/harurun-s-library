"""Binary lifting for a functional graph."""


class Doubling:
    """Jump through successors, optionally accumulating per-vertex values."""

    __slots__ = ("table", "sums", "_max_steps")

    def __init__(self, successor, max_steps, values=None):
        if max_steps < 0:
            raise ValueError("max_steps must be nonnegative")
        self._max_steps = max_steps
        successor = list(successor)
        n = len(successor)
        for v in successor:
            if not 0 <= v < n:
                raise IndexError("successor out of range")
        self.table = [successor]
        self.sums = [list(values)] if values is not None else None
        if self.sums is not None and len(self.sums[0]) != n:
            raise ValueError("values and successor must have the same length")
        for _ in range(1, max_steps.bit_length()):
            previous = self.table[-1]
            self.table.append([previous[v] for v in previous])
            if values is not None:
                old = self.sums[-1]
                self.sums.append([old[v] + old[previous[v]] for v in range(n)])

    def _check(self, vertex, steps):
        if not 0 <= steps <= self._max_steps:
            raise ValueError("steps out of range")
        if not 0 <= vertex < len(self.table[0]):
            raise IndexError("vertex out of range")

    def jump(self, vertex, steps):
        self._check(vertex, steps)
        table = self.table
        level = -1
        while steps:
            shift = (steps & -steps).bit_length()
            level += shift
            vertex = table[level][vertex]
            steps >>= shift
        return vertex

    def jump_with_sum(self, vertex, steps):
        if self.sums is None:
            raise ValueError("values were not supplied")
        self._check(vertex, steps)
        table, sums = self.table, self.sums
        total = 0
        level = -1
        while steps:
            shift = (steps & -steps).bit_length()
            level += shift
            total += sums[level][vertex]
            vertex = table[level][vertex]
            steps >>= shift
        return vertex, total
