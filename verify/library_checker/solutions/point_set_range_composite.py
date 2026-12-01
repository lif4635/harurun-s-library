"""Point updates and range products for an arbitrary monoid.

Use this when values change one position at a time and a half-open interval
must be folded with an associative operation.  ``max_right`` and ``min_left``
also find the first boundary where a monotone predicate stops holding.
"""

class SegTree:
    __slots__ = ('n', 'size', 'log', 'data', 'op', 'e')

    def __init__(self, op, e, lst):
        if isinstance(lst, int):
            n = lst
            if n < 0:
                raise ValueError('size must be nonnegative')
            lst = [e] * n
        else:
            lst = list(lst)
            n = len(lst)
        size = 1 << (n - 1).bit_length() if n else 1
        data = [e] * (size << 1)
        data[size:size + n] = lst
        for node in range(size - 1, 0, -1):
            data[node] = op(data[node << 1], data[node << 1 | 1])
        self.n = n
        self.size = size
        self.log = size.bit_length() - 1
        self.data = data
        self.op = op
        self.e = e

    def set(self, i, x):
        node = i + self.size
        data = self.data
        data[node] = x
        op = self.op
        node >>= 1
        while node:
            data[node] = op(data[node << 1], data[node << 1 | 1])
            node >>= 1

    def add(self, i, x):
        """iの現在値をop(x, current)で置き換える。O(log N)。"""
        node = i + self.size
        data = self.data
        op = self.op
        data[node] = op(x, data[node])
        node >>= 1
        while node:
            data[node] = op(data[node << 1], data[node << 1 | 1])
            node >>= 1

    def get(self, i):
        return self.data[i + self.size]

    def tolist(self):
        """現在の要素列をlistで返す。O(N)。"""
        return self.data[self.size:self.size + self.n]

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return 'SegTree(%r)' % self.tolist()

    def prod(self, l, r):
        left = l + self.size
        right = r + self.size
        first = self.e
        second = self.e
        data = self.data
        op = self.op
        while left < right:
            if left & 1:
                first = op(first, data[left])
                left += 1
            if right & 1:
                right -= 1
                second = op(data[right], second)
            left >>= 1
            right >>= 1
        return op(first, second)

    def all_prod(self):
        return self.data[1]

    def max_right(self, l, g):
        if l == self.n:
            return self.n
        left = l + self.size
        value = self.e
        data = self.data
        op = self.op
        while True:
            while not left & 1:
                left >>= 1
            merged = op(value, data[left])
            if not g(merged):
                while left < self.size:
                    left <<= 1
                    merged = op(value, data[left])
                    if g(merged):
                        value = merged
                        left += 1
                return min(left - self.size, self.n)
            value = merged
            left += 1
            if left & -left == left:
                break
        return self.n

    def min_left(self, r, g):
        if r == -1:
            r = self.n
        if r == 0:
            return 0
        right = r + self.size
        value = self.e
        data = self.data
        op = self.op
        while True:
            right -= 1
            while right > 1 and right & 1:
                right >>= 1
            merged = op(data[right], value)
            if not g(merged):
                while right < self.size:
                    right = right << 1 | 1
                    merged = op(data[right], value)
                    if g(merged):
                        value = merged
                        right -= 1
                return max(0, right + 1 - self.size)
            value = merged
            if right & -right == right:
                break
        return 0

    def __getitem__(self, index):
        return self.get(index)
import sys

def compose(first, second):
    a, b = first
    c, d = second
    return (a * c % 998244353, (b * c + d) % 998244353)

def solve():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, q = (next(data), next(data))
    tree = SegTree(compose, (1, 0), [(next(data), next(data)) for _ in range(n)])
    answer = []
    for _ in range(q):
        kind, x, y, z = (next(data), next(data), next(data), next(data))
        if kind == 0:
            tree.set(x, (y, z))
        else:
            a, b = tree.prod(x, y)
            answer.append(str((a * z + b) % 998244353))
    print('\n'.join(answer))
if __name__ == '__main__':
    solve()
