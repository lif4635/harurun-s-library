"""区間内の全頂点を始点・終点とする同じ重みの有向辺をまとめて追加し、経路を元の頂点列に戻す。"""


class RangeEdgeGraph:
    __slots__ = ("n", "zero", "graph")

    def __init__(self, n, zero=0):
        if n < 0:
            raise ValueError("n must be nonnegative")
        self.n = n
        self.zero = zero
        if n <= 1:
            self.graph = [[] for _ in range(n)]
            return
        down = n - 1
        up = 2 * down
        graph = [None] * (3 * n - 2)
        graph[up + 1] = []
        for parent in range(1, n):
            edge = (up + parent, zero)
            left = parent * 2
            right = left + 1
            graph[up + left if left < n else left - n] = [edge]
            graph[up + right if right < n else right - n] = [edge]
            graph[down + parent] = [
                (down + left if left < n else left - n, zero),
                (down + right if right < n else right - n, zero),
            ]
        self.graph = graph

    def __len__(self):
        return len(self.graph)

    def _validate_range(self, left, right):
        if not 0 <= left <= right <= self.n:
            raise IndexError("invalid half-open range")

    def _validate_vertex(self, vertex):
        if not 0 <= vertex < self.n:
            raise IndexError("original vertex out of range")

    def _cover(self, left, right, offset):
        if left == right:
            return []
        if left + 1 == right:
            return [left]
        n = self.n
        if left == 0 and right == n:
            return [offset + 1]
        left += n
        right += n
        result = []
        while left < right:
            if left & 1:
                result.append(left - n if left >= n else left + offset)
                left += 1
            if right & 1:
                right -= 1
                result.append(right - n if right >= n else right + offset)
            left >>= 1
            right >>= 1
        return result

    def original_path(self, path):
        n = self.n
        size = len(self.graph)
        result = []
        for vertex in path:
            if not 0 <= vertex < size:
                raise IndexError("vertex out of range")
            if vertex < n:
                result.append(vertex)
        return result

    def add_point_to_point(self, source, target, cost):
        self._validate_vertex(source)
        self._validate_vertex(target)
        self.graph[source].append((target, cost))

    def add_point_to_range(self, source, left, right, cost):
        self._validate_vertex(source)
        self._validate_range(left, right)
        edges = self.graph[source]
        for target in self._cover(left, right, self.n - 1):
            edges.append((target, cost))

    def add_range_to_point(self, left, right, target, cost):
        self._validate_range(left, right)
        self._validate_vertex(target)
        graph = self.graph
        edge = (target, cost)
        for source in self._cover(left, right, 2 * self.n - 2):
            graph[source].append(edge)

    def add_range_to_range(self, from_left, from_right,
                           to_left, to_right, cost):
        self._validate_range(from_left, from_right)
        self._validate_range(to_left, to_right)
        if from_left == from_right or to_left == to_right:
            return
        graph = self.graph
        sources = self._cover(from_left, from_right, 2 * self.n - 2)
        targets = self._cover(to_left, to_right, self.n - 1)
        if len(sources) == 1:
            edges = graph[sources[0]]
            for target in targets:
                edges.append((target, cost))
            return
        if len(targets) == 1:
            edge = (targets[0], cost)
        else:
            edge = (len(graph), cost)
            graph.append([(target, self.zero) for target in targets])
        for source in sources:
            graph[source].append(edge)

    def add_edge(self, source, target, cost):
        self.add_point_to_point(source, target, cost)

