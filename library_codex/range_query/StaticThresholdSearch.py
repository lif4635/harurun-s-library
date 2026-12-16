"""固定列でしきい値を満たす最初・最後の添字を探す。"""

from operator import gt, lt

_SHIFT = 4
_BLOCK = 1 << _SHIFT
_MASK = _BLOCK - 1


def _at_least(value, x):
    return not value < x


def _at_most(value, x):
    return not x < value


class StaticThresholdSearch:
    __slots__ = ("_values", "_tree", "_base", "_smaller", "_strict", "_inclusive")

    def __init__(self, values, smaller=False):
        a = self._values = list(values)
        self._smaller = smaller
        self._strict = lt if smaller else gt
        self._inclusive = _at_most if smaller else _at_least
        n = len(a)
        blocks = (n + _MASK) >> _SHIFT
        base = self._base = 1 << (blocks - 1).bit_length() if blocks else 1
        if not n:
            self._tree = []
            return
        best = min if smaller else max
        tree = self._tree = [a[-1]] * (base << 1)
        for i in range(0, n, _BLOCK):
            tree[base + (i >> _SHIFT)] = best(a[i:i + _BLOCK])
        for i in range(base - 1, 0, -1):
            tree[i] = best(tree[i << 1], tree[i << 1 | 1])

    def next(self, l, x, strict=False):
        a = self._values
        n = len(a)
        if not 0 <= l <= n:
            raise IndexError(l)
        if l == n:
            return n
        accept = self._strict if strict else self._inclusive
        tree = self._tree
        if not accept(tree[1], x):
            return n
        end = min(n, (l | _MASK) + 1)
        for i in range(l, end):
            if accept(a[i], x):
                return i
        if end == n:
            return n
        base = self._base
        node = base + (l >> _SHIFT)
        while node > 1:
            if not node & 1 and accept(tree[node + 1], x):
                node += 1
                while node < base:
                    node <<= 1
                    if not accept(tree[node], x):
                        node += 1
                i = (node - base) << _SHIFT
                while not accept(a[i], x):
                    i += 1
                return i
            node >>= 1
        return n

    def prev(self, r, x, strict=False):
        a = self._values
        n = len(a)
        if not 0 <= r <= n:
            raise IndexError(r)
        if not r:
            return n
        accept = self._strict if strict else self._inclusive
        tree = self._tree
        if not accept(tree[1], x):
            return n
        start = (r - 1) & -_BLOCK
        for i in range(r - 1, start - 1, -1):
            if accept(a[i], x):
                return i
        base = self._base
        node = base + (start >> _SHIFT)
        while node > 1:
            if node & 1 and accept(tree[node - 1], x):
                node -= 1
                while node < base:
                    node = node << 1 | 1
                    if not accept(tree[node], x):
                        node -= 1
                i = ((node - base + 1) << _SHIFT) - 1
                while not accept(a[i], x):
                    i -= 1
                return i
            node >>= 1
        return n

    def first(self, l, r, x, strict=False):
        n = len(self._values)
        if not 0 <= l <= r <= n:
            raise IndexError((l, r))
        if l == r:
            return n
        i = self.next(l, x, strict)
        return i if i < r else n

    def last(self, l, r, x, strict=False):
        n = len(self._values)
        if not 0 <= l <= r <= n:
            raise IndexError((l, r))
        if l == r:
            return n
        i = self.prev(r, x, strict)
        return i if i >= l else n

    def __len__(self):
        return len(self._values)

    def tolist(self):
        return self._values.copy()

    def __str__(self):
        return str(self._values)

    def __repr__(self):
        return f"StaticThresholdSearch({self._values!r}, smaller={self._smaller!r})"
