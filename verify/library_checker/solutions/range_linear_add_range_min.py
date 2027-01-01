"""indexの一次式を区間加算し、区間最小値とその左端の位置を求める構造。"""

class RangeLinearAddRangeMin:
    """各位置iへ一次式を区間加算し、空でない区間の最小値やその左端の位置を取得する。"""
    __slots__ = ('length', 'n', 'height', 'base', 'lazy_a', 'lazy_b', 'left_x', 'left_y', 'right_x', 'right_y')

    def __init__(self, values):
        values = list(values)
        self.length = len(values)
        n = 1 << (len(values) - 1).bit_length() if values else 1
        self.n = n
        self.height = n.bit_length() - 1
        self.base = values + [0] * (n - len(values))
        self.lazy_a = [0] * (n << 1)
        self.lazy_b = [0] * (n << 1)
        self.left_x = [0] * n + list(range(n))
        self.right_x = self.left_x[:]
        self.left_y = [0] * n + self.base
        self.right_y = self.left_y[:]
        for node in range(n - 1, 0, -1):
            self._find_bridge(node)

    def _find_bridge(self, node):
        n = self.n
        (lazy_a, lazy_b) = (self.lazy_a, self.lazy_b)
        (lx, ly) = (self.left_x, self.left_y)
        (rx, ry) = (self.right_x, self.right_y)
        left = node << 1
        right = left | 1
        border = (right << self.height + 1 - right.bit_length()) - n
        (la, lb) = (lazy_a[left], lazy_b[left])
        (ra, rb) = (lazy_a[right], lazy_b[right])
        (ax, bx) = (lx[left], rx[left])
        ay = ly[left] + ax * la + lb
        by = ry[left] + bx * la + lb
        (cx, dx) = (lx[right], rx[right])
        cy = ly[right] + cx * ra + rb
        dy = ry[right] + dx * ra + rb
        while left < n or right < n:
            (bax, bay) = (bx - ax, by - ay)
            (dcx, dcy) = (dx - cx, dy - cy)
            cross = bax * (cy - ay) - bay * (cx - ax)
            if cross < 0:
                descend_left = True
                left <<= 1
            elif (cx - bx) * dcy < (cy - by) * dcx:
                descend_left = False
                right = right << 1 | 1
            elif right >= n or (left < n and (cx - border) * (bax * dcy - bay * dcx) < dcx * cross):
                descend_left = True
                left = left << 1 | 1
            else:
                descend_left = False
                right <<= 1
            if descend_left:
                la += lazy_a[left]
                lb += lazy_b[left]
                (ax, bx) = (lx[left], rx[left])
                ay = ly[left] + ax * la + lb
                by = ry[left] + bx * la + lb
            else:
                ra += lazy_a[right]
                rb += lazy_b[right]
                (cx, dx) = (lx[right], rx[right])
                cy = ly[right] + cx * ra + rb
                dy = ry[right] + dx * ra + rb
        (lx[node], rx[node]) = (ax, cx)
        (ly[node], ry[node]) = (ay, cy)

    def add(self, left, right, slope, intercept):
        """半開区間[left, right)の各値へslope*i+interceptを加える。"""
        if not 0 <= left <= right <= self.length:
            raise IndexError('invalid half-open range')
        if left == right or slope == intercept == 0:
            return
        n = self.n
        lower = left + n
        upper = right + n
        (lazy_a, lazy_b) = (self.lazy_a, self.lazy_b)
        while lower < upper:
            if lower & 1:
                lazy_a[lower] += slope
                lazy_b[lower] += intercept
                lower += 1
            lower >>= 1
            if upper & 1:
                upper -= 1
                lazy_a[upper] += slope
                lazy_b[upper] += intercept
            upper >>= 1
        lower = left + n
        upper = right + n
        for level in range(1, self.height + 1):
            first = lower >> level if lower >> level << level != lower else 0
            second = upper - 1 >> level if upper >> level << level != upper else 0
            if first:
                self._find_bridge(first)
            if second and second != first:
                self._find_bridge(second)
    update = add
    range_add = add

    def _minimum(self, left, right):
        if not 0 <= left < right <= self.length:
            raise IndexError('query range must be nonempty and valid')
        n = self.n
        (lazy_a, lazy_b) = (self.lazy_a, self.lazy_b)
        (lx, ly) = (self.left_x, self.left_y)
        (rx, ry) = (self.right_x, self.right_y)
        node = n + left >> (left ^ right - 1).bit_length()
        p = node
        a = b = 0
        while p:
            a += lazy_a[p]
            b += lazy_b[p]
            p >>= 1
        pending = None
        best = None
        while True:
            while node < n:
                go_right = ly[node] - ry[node] > (rx[node] - lx[node]) * a
                x = rx[node] if go_right else lx[node]
                node <<= 1
                if left <= x < right:
                    node += go_right
                else:
                    mid = (node + 1 << self.height + 1 - node.bit_length()) - n
                    if mid <= left:
                        node += 1
                    elif mid < right:
                        pending = (node + 1, a, b, pending)
                a += lazy_a[node]
                b += lazy_b[node]
            index = node - n
            value = self.base[index] + index * a + b
            if best is None or value < best:
                (best, pos) = (value, index)
            if not pending:
                return (best, pos)
            (node, a, b, pending) = pending
            a += lazy_a[node]
            b += lazy_b[node]

    def query(self, left, right):
        """空でない半開区間[left, right)の最小値を返す。"""
        return self._minimum(left, right)[0]
    range_min = query

    def argmin(self, left, right):
        """空でない半開区間[left, right)で最小値を取る最小のindexを返す。"""
        return self._minimum(left, right)[1]

    def tolist(self):
        """保留中の一次式加算を含む現在の列を、状態を変えずに返す。"""
        n = self.n
        (a, b) = (self.lazy_a[:], self.lazy_b[:])
        for node in range(1, n):
            left = node << 1
            a[left] += a[node]
            a[left | 1] += a[node]
            b[left] += b[node]
            b[left | 1] += b[node]
        return [self.base[i] + i * a[n + i] + b[n + i] for i in range(self.length)]

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return 'RangeLinearAddRangeMin(%r)' % self.tolist()
import sys

def main():
    read = sys.stdin.buffer.readline
    (n, q) = map(int, read().split())
    table = RangeLinearAddRangeMin(list(map(int, read().split())))
    result = []
    for _ in range(q):
        row = list(map(int, read().split()))
        if row[0] == 0:
            table.add(*row[1:])
        else:
            result.append(str(table.query(row[1], row[2])))
    sys.stdout.write('\n'.join(result))
if __name__ == '__main__':
    main()
