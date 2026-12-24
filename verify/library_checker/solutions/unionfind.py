"""要素の併合・連結判定・成分サイズを扱う基本Union-Find。"""

class UnionFind:
    __slots__ = ('n', 'parent', 'component_count')

    def __init__(self, size):
        if size < 0:
            raise ValueError('size must be nonnegative')
        self.n = size
        self.parent = [-1] * size
        self.component_count = size

    def find(self, node):
        if not 0 <= node < self.n:
            raise IndexError('UnionFind index out of range')
        parent = self.parent
        root = node
        while parent[root] >= 0:
            root = parent[root]
        while node != root:
            next_node = parent[node]
            if next_node == root:
                break
            parent[node] = root
            node = next_node
        return root
    leader = find
    root = find

    def merge(self, first, second):
        first = self.find(first)
        second = self.find(second)
        if first == second:
            return first
        parent = self.parent
        if parent[first] > parent[second]:
            first, second = (second, first)
        parent[first] += parent[second]
        parent[second] = first
        self.component_count -= 1
        return first
    unite = merge
    union = merge

    def same(self, first, second):
        return self.find(first) == self.find(second)

    def size(self, node):
        return -self.parent[self.find(node)]

    def groups(self):
        indices = [0] * self.n
        result = []
        for node in range(self.n):
            if self.parent[node] < 0:
                indices[node] = len(result)
                result.append([])
        for node in range(self.n):
            result[indices[self.find(node)]].append(node)
        return result

    def __str__(self):
        return str(self.groups())

    def __repr__(self):
        return 'UnionFind(%r)' % self.groups()
import sys

def solve():
    read = sys.stdin.buffer.readline
    n, q = map(int, read().split())
    uf = UnionFind(n)
    answer = bytearray()
    for _ in range(q):
        t, u, v = read().split()
        if t == b'0':
            uf.merge(int(u), int(v))
        else:
            answer.append(48 + uf.same(int(u), int(v)))
            answer.append(10)
    sys.stdout.buffer.write(answer)
solve()
