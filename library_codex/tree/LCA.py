"""木または森の2頂点に対するLCAと距離を取得する。"""

from library_codex.tree.EulerTour import EulerTour


class LCA:
    """Euler tourとRMQでLCAをO(1)で返す。"""

    __slots__ = ("n", "parent", "depth", "component", "_euler")

    def __init__(self, edge, root=0):
        """Euler tourとRMQを構築する。O(N)。"""
        euler = EulerTour(edge, root)
        self.n = euler.n
        self.parent = euler.parent
        self.depth = euler.depth
        self.component = euler.component
        self._euler = euler

    def __call__(self, u, v):
        """uとvのLCAを返す。異なる連結成分なら-1。O(1)。"""
        return self._euler.lca(u, v)

    def dis(self, u, v):
        """uとvの辺数距離を返す。異なる連結成分なら-1。O(1)。"""
        return self._euler.distance(u, v)

    def is_ancestor(self, u, v):
        euler = self._euler
        return euler.down[u] <= euler.down[v] < euler.up[u]

    def subtree(self, v, edge=False):
        euler = self._euler
        start = euler.down[v]
        left = (start + self.depth[v] + self.component[v]) >> 1
        size = (euler.up[v] - start + 1) >> 1
        return left + edge, left + size

    def on_path(self, vertex, first, second):
        euler = self._euler
        if self.component[first] != self.component[second]:
            return False
        down = euler.down
        l = down[vertex]
        r = euler.up[vertex]
        a = l <= down[first] < r
        b = l <= down[second] < r
        if a != b:
            return True
        return a and euler.lca(first, second) == vertex

    def path_intersection(self, first, second, third, fourth):
        component = self.component
        if not component[first] == component[second] == component[third] == component[fourth]:
            return None
        lca = self._euler.lca
        root = lca(first, second)
        a = root ^ lca(first, third) ^ lca(second, third)
        b = root ^ lca(first, fourth) ^ lca(second, fourth)
        if a == b and not self.on_path(a, third, fourth):
            return None
        return a, b
