"""数値を追加・削除しながら、指定した順位までの和と値の区間に含まれる個数・和を求める。"""


from operator import index as _index


class SumMultiset:
    __slots__ = (
        "_root", "_key", "_count", "_left", "_right", "_size", "_total", "_height", "_free"
    )

    def __init__(self, values=()):
        self._root = 0
        self._key = [0]
        self._count = [0]
        self._left = [0]
        self._right = [0]
        self._size = [0]
        self._total = [0]
        self._height = [0]
        self._free = []
        for value in values:
            self.add(value)

    def _new(self, value, amount):
        if self._free:
            v = self._free.pop()
            self._key[v] = value
            self._count[v] = self._size[v] = amount
            self._total[v] = value * amount
            self._height[v] = 1
            self._left[v] = self._right[v] = 0
            return v
        v = len(self._key)
        self._key.append(value)
        self._count.append(amount)
        self._left.append(0)
        self._right.append(0)
        self._size.append(amount)
        self._total.append(value * amount)
        self._height.append(1)
        return v

    def _pull(self, v):
        a, b = self._left[v], self._right[v]
        self._size[v] = self._size[a] + self._size[b] + self._count[v]
        self._total[v] = self._total[a] + self._total[b] + self._key[v] * self._count[v]
        self._height[v] = max(self._height[a], self._height[b]) + 1

    def _rotate(self, v, near, far):
        u = near[v]
        near[v] = far[u]
        far[u] = v
        self._pull(v)
        self._pull(u)
        return u

    def _repair(self, path, child):
        left, right, height = self._left, self._right, self._height
        while path:
            edge = path.pop()
            v = abs(edge)
            if edge < 0:
                left[v] = child
            else:
                right[v] = child
            diff = height[left[v]] - height[right[v]]
            if -1 <= diff <= 1:
                self._pull(v)
                child = v
                continue
            near, far = (left, right) if diff > 0 else (right, left)
            u = near[v]
            if height[near[u]] < height[far[u]]:
                near[v] = self._rotate(u, far, near)
            child = self._rotate(v, near, far)
        self._root = child

    def _change(self, value, delta):
        v = self._root
        path = []
        key, left, right = self._key, self._left, self._right
        while v and key[v] != value:
            if value < key[v]:
                path.append(-v)
                v = left[v]
            else:
                path.append(v)
                v = right[v]
        if not v:
            if delta < 0:
                return 0
            self._repair(path, self._new(value, delta))
            return 0
        count = self._count
        if count[v] + delta > 0:
            count[v] += delta
            self._pull(v)
            self._repair(path, v)
            return -delta
        removed = count[v]
        if left[v] and right[v]:
            path.append(v)
            u = right[v]
            while left[u]:
                path.append(-u)
                u = left[u]
            key[v], count[v] = key[u], count[u]
            v = u
        self._repair(path, left[v] or right[v])
        key[v] = count[v] = self._size[v] = self._total[v] = 0
        self._free.append(v)
        return removed

    def add(self, value, amount=1):
        amount = _index(amount)
        if amount < 0:
            raise ValueError("amount must be nonnegative")
        if amount:
            self._change(value, amount)

    def discard(self, value, amount=1):
        amount = _index(amount)
        if amount < 0:
            raise ValueError("amount must be nonnegative")
        return self._change(value, -amount) if amount else 0

    def count(self, value):
        v = self._root
        while v:
            if self._key[v] == value:
                return self._count[v]
            v = self._left[v] if value < self._key[v] else self._right[v]
        return 0

    def kth(self, index):
        v = self._root
        index = _index(index)
        if not 0 <= index < self._size[v]:
            raise IndexError("kth index out of range")
        while True:
            left = self._left[v]
            if index < self._size[left]:
                v = left
                continue
            index -= self._size[left]
            if index < self._count[v]:
                return self._key[v]
            index -= self._count[v]
            v = self._right[v]

    def _take(self, k, near, far):
        k = _index(k)
        if k < 0:
            raise ValueError("k must be nonnegative")
        v = self._root
        size, total = self._size, self._total
        if k >= size[v]:
            return total[v]
        result = 0
        while k:
            u = near[v]
            if k < size[u]:
                v = u
                continue
            result += total[u]
            k -= size[u]
            if not k:
                return result
            if k <= self._count[v]:
                return result + self._key[v] * k
            result += self._key[v] * self._count[v]
            k -= self._count[v]
            v = far[v]
        return result

    def sum_k_smallest(self, k):
        return self._take(k, self._left, self._right)

    def sum_k_largest(self, k):
        return self._take(k, self._right, self._left)

    def _prefix(self, upper):
        v = self._root
        size = total = 0
        while v:
            if self._key[v] < upper:
                u = self._left[v]
                size += self._size[u] + self._count[v]
                total += self._total[u] + self._key[v] * self._count[v]
                v = self._right[v]
            else:
                v = self._left[v]
        return size, total

    def range_freq(self, lower, upper):
        if lower >= upper:
            return 0
        return self._prefix(upper)[0] - self._prefix(lower)[0]

    def range_sum(self, lower, upper):
        if lower >= upper:
            return 0
        return self._prefix(upper)[1] - self._prefix(lower)[1]

    def __len__(self):
        return self._size[self._root]

    def items(self):
        result = []
        stack = []
        v = self._root
        while v or stack:
            while v:
                stack.append(v)
                v = self._left[v]
            v = stack.pop()
            result.append((self._key[v], self._count[v]))
            v = self._right[v]
        return result

    def __str__(self):
        return str(self.items())

    def __repr__(self):
        return "SumMultiset(" + str(self.items()) + ")"
