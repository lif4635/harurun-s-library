"""親配列から木や森を深さ優先順に並べ、各部分木を半開区間で表す。"""


class SubtreeIndex:
    """部分木の頂点や辺の区間を取り出し、祖先関係を判定する。"""

    __slots__ = ("tin", "tout", "order")

    def __init__(self, parents):
        """根の親を-1とする親配列から、根と各頂点の子を番号順にたどる。"""
        n = len(parents)
        tin = [-1] * (n + 1)
        tout = [-1] * n
        for v in range(n - 1, -1, -1):
            p = parents[v]
            if p < -1 or p >= n:
                raise ValueError("parent is out of range")
            tout[v] = tin[p]
            tin[p] = v

        order = [0] * n
        v = tin.pop()
        i = 0
        while v != -1:
            child = tin[v]
            tin[v] = i
            order[i] = v
            i += 1
            if child != -1:
                v = child
                continue
            while v != -1:
                sibling = tout[v]
                tout[v] = i
                if sibling != -1:
                    v = sibling
                    break
                v = parents[v]
        if i != n:
            raise ValueError("parents contain a cycle")
        self.tin = tin
        self.tout = tout
        self.order = order

    def subtree(self, v, edge=False):
        """部分木の頂点が並ぶ半開区間を返す。edge=Trueなら先頭のvを除く。"""
        if v < 0:
            raise IndexError("vertex is out of range")
        return self.tin[v] + edge, self.tout[v]

    def is_ancestor(self, u, v):
        """uを根とする部分木にvが含まれるか判定する。uとvが同じならTrue。"""
        if u < 0 or v < 0:
            raise IndexError("vertex is out of range")
        return self.tin[u] <= self.tin[v] < self.tout[u]

    def __len__(self):
        return len(self.order)

    def tolist(self):
        """深さ優先順に並べた頂点番号の配列を複製して返す。"""
        return self.order.copy()

    def __str__(self):
        return str(self.order)

    def __repr__(self):
        return f"SubtreeIndex(order={self.order})"
