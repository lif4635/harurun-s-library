"""無向グラフから辺か頂点を一つ除いたときの連結性と成分の大きさを求める。"""

from bisect import bisect_right

from library_codex.graph_connectivity.LowLink import LowLink


class CutConnectivity:
    """同じ無向グラフについて、毎回異なる辺や頂点を除いて調べる。"""

    __slots__ = ("_order", "_root", "_end", "_bridge", "_offset", "_starts", "_rest", "_count")

    def __init__(self, n, edges=None):
        if isinstance(n, LowLink):
            if edges is not None:
                raise ValueError("edges must be omitted with LowLink")
            graph = n.build()
            n = graph.n
        else:
            graph = LowLink(n, edges).build()
        order = graph.order
        parent = graph.parent
        low = graph.low
        visit = [0] * n
        for v, i in enumerate(order):
            visit[i] = v

        root = [0] * n
        end = list(range(1, n + 1))
        offset = [0] * (n + 1)
        count = 0
        for i, v in enumerate(visit):
            p = parent[v]
            if p == -1:
                root[v] = i
                count += 1
            else:
                root[v] = root[p]
                if low[v] >= order[p]:
                    offset[p] += 1
        total = 0
        for v in range(n):
            total += offset[v]
            offset[v] = total
        offset[n] = total

        starts = [0] * total
        bridge = [-1] * len(graph.edge_from)
        rest = [-1] * n
        for i in range(n - 1, -1, -1):
            v = visit[i]
            p = parent[v]
            if p == -1:
                continue
            j = order[p]
            if end[i] > end[j]:
                end[j] = end[i]
            if low[v] >= j:
                offset[p] -= 1
                starts[offset[p]] = i
                rest[p] -= end[i] - i
                if low[v] > j:
                    bridge[graph.parent_edge[v]] = i
        for v, r in enumerate(root):
            rest[v] += end[r] - r

        self._order = order
        self._root = root
        self._end = end
        self._bridge = bridge
        self._offset = offset
        self._starts = starts
        self._rest = rest
        self._count = count

    def _part(self, u, x):
        left = self._offset[x]
        right = self._offset[x + 1]
        pos = self._order[u]
        starts = self._starts
        if left == right or pos < starts[left]:
            return -1
        i = starts[left] if right == left + 1 else starts[bisect_right(starts, pos, left, right) - 1]
        return i if pos < self._end[i] else -1

    def without_vertex(self, u, v, x):
        """頂点 x を通らずに u から v へ行けるかを返す。"""
        n = len(self._order)
        if not (0 <= u < n and 0 <= v < n and 0 <= x < n):
            raise IndexError("vertex out of range")
        if u == x or v == x or self._root[u] != self._root[v]:
            return False
        return self._part(u, x) == self._part(v, x)

    def without_edge(self, u, v, edge_id):
        """指定した辺だけを使わずに u から v へ行けるかを返す。"""
        order = self._order
        if not (0 <= u < len(order) and 0 <= v < len(order) and 0 <= edge_id < len(self._bridge)):
            raise IndexError("vertex or edge out of range")
        if self._root[u] != self._root[v]:
            return False
        i = self._bridge[edge_id]
        if i < 0:
            return True
        end = self._end[i]
        return (i <= order[u] < end) == (i <= order[v] < end)

    def size_without_vertex(self, u, x):
        """頂点 x を除いた後、u から到達できる頂点数を返す。"""
        n = len(self._order)
        if not (0 <= u < n and 0 <= x < n):
            raise IndexError("vertex out of range")
        if u == x:
            return 0
        r = self._root[u]
        if r != self._root[x]:
            return self._end[r] - r
        i = self._part(u, x)
        return self._end[i] - i if i >= 0 else self._rest[x]

    def size_without_edge(self, u, edge_id):
        """指定した辺を除いた後、u から到達できる頂点数を返す。"""
        if not (0 <= u < len(self._order) and 0 <= edge_id < len(self._bridge)):
            raise IndexError("vertex or edge out of range")
        r = self._root[u]
        end = self._end
        size = end[r] - r
        i = self._bridge[edge_id]
        if not r <= i < end[r]:
            return size
        cut = end[i] - i
        return cut if i <= self._order[u] < end[i] else size - cut

    def tolist(self):
        """頂点ごとに、その頂点を除いた後のグラフ全体の連結成分数を返す。"""
        base = self._count - 1
        off = self._offset
        return [base + off[v + 1] - off[v] + (s > 0) for v, s in enumerate(self._rest)]

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return f"CutConnectivity({self.tolist()})"
