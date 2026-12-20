from collections import deque

class GeneralWeightedMatching:
    """Maximum-weight matching in a general graph (primal-dual blossom)."""
    __slots__ = ('n', 'm', 'stamp', 'mate', 'root', 'used', 'flower', 'belong', 'dual', 'state', 'slack', 'parent', 'queue', 'infinity', 'weight', '_contact', '_best', '_elapsed', '_adj', '_done', '_free')

    def __init__(self, vertex_count, infinity=10 ** 30):
        n = self.n = self.m = vertex_count
        capacity = n + n // 2 + 1
        self.stamp = 0
        self.weight = [[0] * (n + 1) for _ in range(n + 1)]
        self.mate = [0] * capacity
        self.root = list(range(n + 1)) + [0] * (n // 2)
        self.used = [0] * capacity
        self.flower = [None] * capacity
        self.belong = [None] * capacity
        self._contact = [None] * capacity
        self.dual = [0] * capacity
        self._best = [0] * capacity
        self._elapsed = 0
        self.queue = deque()
        self.infinity = infinity
        self._done = False

    def add_edge(self, first, second, weight):
        if not 0 <= first < self.n or not 0 <= second < self.n:
            raise IndexError('vertex out of range')
        if first == second:
            return
        first += 1
        second += 1
        weight *= 2
        if weight > self.weight[first][second]:
            self.weight[first][second] = self.weight[second][first] = weight

    def _end(self, a, b):
        return a if a <= self.n else self._contact[a][b]

    def _recalculate(self, b):
        source = 0
        best = 0
        for u in range(1, self.n + 1):
            if self.root[u] == b or self.state[self.root[u]] != 1:
                continue
            v = self._end(b, u)
            w = self.weight[u][v]
            if w:
                gap = self.dual[u] + self.dual[v] - w
                if not source or gap < best:
                    source, best = (u, gap)
        self.slack[b] = source
        self._best[b] = self._elapsed + (best >> self.state[b])

    def _push(self, vertex):
        stack = [vertex]
        while stack:
            current = stack.pop()
            if current <= self.n:
                self.queue.append(current)
            else:
                stack.extend(reversed(self.flower[current]))

    def _set_root(self, vertex, root):
        stack = [vertex]
        while stack:
            current = stack.pop()
            self.root[current] = root
            if current > self.n:
                stack.extend(self.flower[current])

    def _find_even(self, blossom, vertex):
        position = self.flower[blossom].index(vertex)
        if position & 1:
            self.flower[blossom][1:] = reversed(self.flower[blossom][1:])
            position = len(self.flower[blossom]) - position
        return position

    def _match(self, first, second):
        stack = [(0, first, second)]
        while stack:
            kind, first, second = stack.pop()
            if kind:
                position = first
                blossom = second
                values = self.flower[blossom]
                self.flower[blossom] = values[position:] + values[:position]
                continue
            self.mate[first] = self._end(second, first)
            if first <= self.n:
                continue
            inside = self.belong[first][self._end(first, second)]
            position = self._find_even(first, inside)
            stack.append((1, position, first))
            stack.append((0, inside, second))
            for index in range(position - 1, -1, -1):
                stack.append((0, self.flower[first][index], self.flower[first][index ^ 1]))

    def _link(self, first, second):
        while True:
            next_vertex = self.root[self.mate[first]]
            self._match(first, second)
            if next_vertex == 0:
                return
            second = next_vertex
            first = self.root[self.parent[next_vertex]]
            self._match(second, first)

    def _make_blossom(self, first, second, lca):
        blossom = self.n + 1
        while blossom <= self.m and self.root[blossom]:
            blossom += 1
        if blossom > self.m:
            self.m += 1
        self.flower[blossom] = []
        self.state[blossom] = 1
        self.dual[blossom] = 0
        self.mate[blossom] = self.mate[lca]
        while first != lca:
            self.flower[blossom].append(first)
            first = self.root[self.mate[first]]
            self._push(first)
            self.flower[blossom].append(first)
            first = self.root[self.parent[first]]
        self.flower[blossom].append(lca)
        self.flower[blossom].reverse()
        while second != lca:
            self.flower[blossom].append(second)
            second = self.root[self.mate[second]]
            self._push(second)
            self.flower[blossom].append(second)
            second = self.root[self.parent[second]]
        self._set_root(blossom, blossom)
        n = self.n
        ends = self._contact[blossom] = [0] * len(self.root)
        belong = self.belong[blossom] = [0] * (n + 1)
        best = [0] * (self.m + 1)
        for component in self.flower[blossom]:
            if component <= n:
                belong[component] = component
            else:
                for v, child in enumerate(self.belong[component]):
                    if child:
                        belong[v] = component
            for x in range(1, self.m + 1):
                if self.root[x] == blossom or not self.root[x]:
                    continue
                u = self._end(component, x)
                v = self._end(x, component)
                w = self.weight[u][v]
                if w:
                    gap = self.dual[u] + self.dual[v] - w
                    if not ends[x] or gap < best[x]:
                        ends[x] = u
                        best[x] = gap
                        if x > n:
                            self._contact[x][blossom] = v
        self._recalculate(blossom)

    def _expand(self, blossom):
        for component in self.flower[blossom]:
            self._set_root(component, component)
        inside = self.belong[blossom][self._end(blossom, self.parent[blossom])]
        self.state[inside] = 2
        self.slack[inside] = 0
        self.parent[inside] = self.parent[blossom]
        position = self._find_even(blossom, inside)
        for index in range(0, position, 2):
            outer = self.flower[blossom][index]
            inner = self.flower[blossom][index + 1]
            self.state[inner] = 1
            self.state[outer] = 2
            self.parent[outer] = self._end(inner, outer)
            self.slack[outer] = 0
            self._recalculate(inner)
            self._push(inner)
        for index in range(position + 1, len(self.flower[blossom])):
            component = self.flower[blossom][index]
            self.state[component] = 0
            self._recalculate(component)
        self.flower[blossom] = self._contact[blossom] = self.belong[blossom] = None
        self.root[blossom] = 0

    def _path(self, u, v):
        first = self.root[u]
        second = self.root[v]
        if self.state[second] == 0:
            self.parent[second] = u
            self.state[second] = 2
            next_vertex = self.root[self.mate[second]]
            self.slack[second] = self.slack[next_vertex] = 0
            self.state[next_vertex] = 1
            self._push(next_vertex)
        elif self.state[second] == 1:
            self.stamp += 1
            first_base = first
            second_base = second
            while first_base:
                self.used[first_base] = self.stamp
                first_base = self.root[self.mate[first_base]]
                if first_base:
                    first_base = self.root[self.parent[first_base]]
            lca = 0
            while second_base:
                if self.used[second_base] == self.stamp:
                    lca = second_base
                    break
                second_base = self.root[self.mate[second_base]]
                if second_base:
                    second_base = self.root[self.parent[second_base]]
            if lca:
                self._make_blossom(first, second, lca)
            else:
                self._link(first, second)
                self._link(second, first)
                return True
        return False

    def _augment(self):
        root = self.root
        n = self.n
        state = self.state = [0] * len(root)
        slack = self.slack = [0] * len(root)
        self.parent = [0] * len(root)
        elapsed = self._elapsed = 0
        dual = self.dual
        best = self._best
        queue = self.queue
        queue.clear()
        free = []
        for b in range(1, self.m + 1):
            if root[b] == b and (not self.mate[b]):
                state[b] = 1
                if b <= n:
                    free.append(b)
                else:
                    self._push(b)
        if free:
            label = dual[free[0]]
            candidate = self._free
            for v in range(1, n + 1):
                u = candidate[v]
                if not u:
                    continue
                row = self.weight[v]
                if u < 0 or root[u] != u or (not state[u]):
                    u = 0
                    for x in free:
                        if row[x] > row[u]:
                            u = x
                    candidate[v] = u
                    if not u:
                        continue
                b = root[v]
                key = label + dual[v] - row[u] >> state[b]
                if not slack[b] or key < best[b]:
                    slack[b] = u
                    best[b] = key
        elif not queue:
            return False
        anchor = free[0] if free else queue[0]
        bound = min(self.infinity, dual[anchor])
        while True:
            while queue:
                u = queue.popleft()
                if state[root[u]] != 1:
                    continue
                row = self.weight[u]
                label = dual[u]
                for v in self._adj[u]:
                    b = root[v]
                    if root[u] == b or state[b] == 2:
                        continue
                    gap = label + dual[v] - row[v]
                    if not gap:
                        if self._path(u, v):
                            return True
                    else:
                        key = elapsed + (gap >> state[b])
                        if not slack[b] or key < best[b]:
                            slack[b] = u
                            best[b] = key
            delta = min(bound, dual[anchor])
            for b in range(n + 1, self.m + 1):
                if root[b] == b and state[b] == 2:
                    delta = min(delta, dual[b] // 2)
            tight = []
            for b in range(1, self.m + 1):
                if slack[b] and root[b] == b and (state[b] != 2):
                    d = best[b] - elapsed
                    if d < delta:
                        delta = d
                        tight = [b]
                    elif d == delta:
                        tight.append(b)
            for v in range(1, n + 1):
                color = state[root[v]]
                if color == 1:
                    if dual[v] <= delta:
                        return False
                    dual[v] -= delta
                elif color == 2:
                    dual[v] += delta
            for b in range(n + 1, self.m + 1):
                if root[b] == b and state[b]:
                    dual[b] += delta * (2 if state[b] == 1 else -2)
            elapsed += delta
            self._elapsed = elapsed
            for b in tight:
                u = slack[b]
                if u and root[b] == b and (root[u] != b) and (best[b] == elapsed):
                    if self._path(u, self._end(b, u)):
                        return True
            for b in range(n + 1, self.m + 1):
                if root[b] == b and state[b] == 2 and (not dual[b]):
                    self._expand(b)

    def run(self):
        if not self._done:
            self._free = [-1] * (self.n + 1)
            self._adj = [[v for v, w in enumerate(row) if w] for row in self.weight]
            maximum = max(map(max, self.weight)) // 2
            self.dual[1:self.n + 1] = [maximum] * self.n
            while self._augment():
                pass
            self._done = True
        return [v - 1 for v in self.mate[1:self.n + 1]]
WeightedMatching = GeneralWeightedMatching
import sys

def main():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    edges = [tuple(map(int, read().split())) for _ in range(m)]
    solver = GeneralWeightedMatching(n)
    for u, v, w in edges:
        solver.add_edge(u, v, w)
    mate = solver.run()
    pairs = [(u, v) for u, v in enumerate(mate) if u < v]
    weight = sum((w for u, v, w in edges if mate[u] == v))
    answer = [f'{len(pairs)} {weight}']
    answer.extend((f'{u} {v}' for u, v in pairs))
    sys.stdout.write('\n'.join(answer))
if __name__ == '__main__':
    main()
