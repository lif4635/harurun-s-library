"""一点加算・代入、区間和、累積和の境界探索を扱う。"""

class BIT:
    __slots__ = ('n', 'data')

    def __init__(self, n):
        if isinstance(n, int):
            if n < 0:
                raise ValueError('size must be nonnegative')
            self.n = n
            self.data = [0] * (n + 1)
        else:
            values = list(n)
            self.n = len(values)
            self.build(values)

    def build(self, arr):
        """長さnのarrで全要素を置き換える。O(n)。"""
        data = [0]
        data.extend(arr)
        n = self.n
        if len(data) != n + 1:
            raise ValueError('arr must have length n')
        for i in range(1, n + 1):
            parent = i + (i & -i)
            if parent <= n:
                data[parent] += data[i]
        self.data = data

    def add(self, p, x):
        """a[p]へxを加える。"""
        n = self.n
        if not 0 <= p < n:
            raise IndexError('BIT index out of range')
        p += 1
        data = self.data
        while p <= n:
            data[p] += x
            p += p & -p

    def sum0(self, r):
        """半開区間[0, r)の和を返す。"""
        if not 0 <= r <= self.n:
            raise IndexError('BIT endpoint out of range')
        result = 0
        data = self.data
        while r:
            result += data[r]
            r &= r - 1
        return result

    def sum(self, l, r):
        """半開区間[l, r)の和を返す。"""
        if not 0 <= l <= r <= self.n:
            raise IndexError('requires 0 <= l <= r <= n')
        data = self.data
        result = 0
        while r > l:
            result += data[r]
            r &= r - 1
        while l > r:
            result -= data[l]
            l &= l - 1
        return result

    def get(self, p):
        """a[p]を返す。"""
        if not 0 <= p < self.n:
            raise IndexError('BIT index out of range')
        data = self.data
        result = data[p + 1]
        left = p & p + 1
        while p > left:
            result = result - data[p]
            p &= p - 1
        return result

    def set(self, index, value):
        """a[index]をvalueへ置き換える。"""
        self.add(index, value - self.get(index))

    def bisect_left(self, w):
        """sum0(r) >= wとなる最小のr。なければn+1。要素は非負。"""
        if w <= 0:
            return 0
        index = 0
        step = 1 << self.n.bit_length() - 1 if self.n else 0
        bit = self.data
        while step:
            next_index = index + step
            if next_index <= self.n and bit[next_index] < w:
                w -= bit[next_index]
                index = next_index
            step >>= 1
        return index + 1

    def bisect_right(self, w):
        """sum0(r) <= wとなる最大のrを返す。wと要素は非負。"""
        if w < 0:
            raise ValueError('w must be nonnegative')
        index = 0
        step = 1 << self.n.bit_length() - 1 if self.n else 0
        data = self.data
        while step:
            next_index = index + step
            if next_index <= self.n and data[next_index] <= w:
                w -= data[next_index]
                index = next_index
            step >>= 1
        return index

    def __len__(self):
        return self.n

    def tolist(self):
        """現在の要素列をlistで返す。O(N)。"""
        values = self.data[1:]
        for index in range(self.n, 0, -1):
            parent = index + (index & -index)
            if parent <= self.n:
                values[parent - 1] -= values[index - 1]
        return values

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return 'BIT(%r)' % self.tolist()
'重み付き点集合に対する静的なoffline矩形和queryを処理する。'
from bisect import bisect_left

class StaticRectangleSum:
    __slots__ = ('points', 'queries')

    def __init__(self):
        self.points = []
        self.queries = []

    def add(self, x, y, value):
        self.points.append((x, y, value))

    def query(self, left, bottom, right, top):
        self.queries.append((left, bottom, right, top))

    def solve(self):
        ys = sorted(set((y for _, y, _ in self.points)))
        points = sorted(self.points)
        events = []
        for index, (left, bottom, right, top) in enumerate(self.queries):
            events.append((left, -1, index, bottom, top))
            events.append((right, 1, index, bottom, top))
        events.sort()
        fenwick = BIT(len(ys))
        result = [0] * len(self.queries)
        point_index = 0
        for x, sign, index, bottom, top in events:
            while point_index < len(points) and points[point_index][0] < x:
                _, y, value = points[point_index]
                fenwick.add(bisect_left(ys, y), value)
                point_index += 1
            result[index] += sign * fenwick.sum(bisect_left(ys, bottom), bisect_left(ys, top))
        return result
    run = solve
import sys

def main():
    read = sys.stdin.buffer.readline
    n, q = map(int, read().split())
    solver = StaticRectangleSum()
    for _ in range(n):
        solver.add(*map(int, read().split()))
    for _ in range(q):
        solver.query(*map(int, read().split()))
    sys.stdout.write('\n'.join(map(str, solver.solve())))
if __name__ == '__main__':
    main()
