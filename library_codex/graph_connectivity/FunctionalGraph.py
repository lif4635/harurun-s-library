class FunctionalGraph:
    __slots__ = (
        "n", "to", "depth", "component", "entry", "cycle_pos", "cycles",
        "_pos", "_order", "_head", "_size"
    )

    def __init__(self, to):
        n = len(to)
        indeg = [0] * n
        for v in to:
            assert 0 <= v < n
            indeg[v] += 1
        que = [v for v in range(n) if indeg[v] == 0]
        size = [1] * n
        heavy = [-1] * n
        for u in que:
            v = to[u]
            size[v] += size[u]
            if heavy[v] < 0 or size[u] > size[heavy[v]]:
                heavy[v] = u
            indeg[v] -= 1
            if indeg[v] == 0:
                que.append(v)

        component = [-1] * n
        entry = [-1] * n
        cycle_pos = [-1] * n
        depth = [0] * n
        cycles = []
        pos = [0] * n
        head = [0] * n
        end = indeg
        start = 0
        for s in range(n):
            if indeg[s] and component[s] == -1:
                cid = len(cycles)
                cycle = []
                u = s
                while True:
                    component[u] = cid
                    entry[u] = u
                    cycle_pos[u] = len(cycle)
                    cycle.append(u)
                    head[u] = u
                    pos[u] = start
                    start += size[u]
                    end[u] = start
                    u = to[u]
                    if u == s:
                        break
                cycles.append(cycle)

        for u in reversed(que):
            v = to[u]
            component[u] = component[v]
            entry[u] = entry[v]
            cycle_pos[u] = cycle_pos[v]
            depth[u] = depth[v] + 1
            if heavy[v] == u:
                head[u] = head[v]
                pos[u] = pos[v] + 1
            else:
                head[u] = u
                end[v] -= size[u]
                pos[u] = end[v]
            end[u] = pos[u] + size[u]

        order = end
        for v in range(n):
            order[pos[v]] = v

        self.n = n
        self.to = list(to)
        self.depth = depth
        self.component = component
        self.entry = entry
        self.cycle_pos = cycle_pos
        self.cycles = cycles
        self._pos = pos
        self._order = order
        self._head = head
        self._size = size

    def subtree(self, v):
        assert 0 <= v < self.n
        left = self._pos[v]
        return left, left + self._size[v]

    def vertex_at(self, i):
        assert 0 <= i < self.n
        return self._order[i]

    def lca(self, u, v):
        if self.entry[u] != self.entry[v]:
            return -1
        head, depth, to = self._head, self.depth, self.to
        while head[u] != head[v]:
            if depth[head[u]] < depth[head[v]]:
                u, v = v, u
            u = to[head[u]]
        return u if depth[u] < depth[v] else v

    def move(self, v, k):
        assert k >= 0
        d = self.depth[v]
        if k < d:
            if k < 8:
                while k:
                    v = self.to[v]
                    k -= 1
                return v
            depth, head, to = self.depth, self._head, self.to
            target = d - k
            while depth[head[v]] > target:
                v = to[head[v]]
            return self._order[self._pos[v] - (depth[v] - target)]
        cycle = self.cycles[self.component[v]]
        return cycle[(self.cycle_pos[v] + k - d) % len(cycle)]

    jump = move

    def dist(self, u, v):
        if self.component[u] != self.component[v]:
            return -1
        du = self.depth[u]
        dv = self.depth[v]
        if dv:
            if du <= dv:
                return 0 if u == v else -1
            return du - dv if 0 <= self._pos[u] - self._pos[v] < self._size[v] else -1
        cycle = self.cycles[self.component[u]]
        return du + (self.cycle_pos[v] - self.cycle_pos[u]) % len(cycle)

    def in_cycle(self, v):
        return self.depth[v] == 0

    def root(self, v):
        return self.entry[v]

    def cycle_size(self, v):
        return len(self.cycles[self.component[v]])

    def reachable_size(self, v):
        return self.depth[v] + len(self.cycles[self.component[v]])

    def get_cycle(self, v):
        return self.cycles[self.component[v]]

    def first_meeting(self, first, second):
        """Return the first time equal-speed walks meet, or ``-1``."""
        if self.component[first] != self.component[second]:
            return -1
        if first == second:
            return 0
        first_depth = self.depth[first]
        second_depth = self.depth[second]
        if first_depth == second_depth:
            if self.to[first] == self.to[second]:
                return 1
            ancestor = self.lca(first, second)
            return -1 if ancestor < 0 else first_depth - self.depth[ancestor]
        cycle = self.cycles[self.component[first]]
        size = len(cycle)
        first_phase = self.cycle_pos[first] - first_depth
        second_phase = self.cycle_pos[second] - second_depth
        if (first_phase - second_phase) % size:
            return -1
        return max(first_depth, second_depth)

    def meeting_vertex(self, first, second):
        """Return ``(time, vertex)`` of the first meeting, or ``None``."""
        time = self.first_meeting(first, second)
        return None if time < 0 else (time, self.move(first, time))
