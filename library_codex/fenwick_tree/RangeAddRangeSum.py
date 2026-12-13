"""区間加算と区間和を2本のFenwick Treeで処理する構造。"""

from library_codex.fenwick_tree.BIT import BIT

class RangeAddRangeSum:
    __slots__ = ("n", "first", "second")

    def __init__(self, values):
        if isinstance(values, int):
            n = values
            values = None
        else:
            values = list(values)
            n = len(values)
        self.n = n
        self.first = BIT(n + 1)
        self.second = BIT(n + 1)
        if values is not None:
            first = self.first.data
            second = self.second.data
            previous = 0
            for index, value in enumerate(values, 1):
                delta = value - previous
                first[index] = delta
                second[index] = delta * (index - 1)
                previous = value
            for index in range(1, n + 2):
                parent = index + (index & -index)
                if parent <= n + 1:
                    first[parent] += first[index]
                    second[parent] += second[index]

    def add(self, left, right, value):
        if left >= right:
            return
        self.first.add(left, value)
        self.first.add(right, -value)
        self.second.add(left, value * left)
        self.second.add(right, -value * right)

    range_add = add

    def prefix_sum(self, right):
        return (
            self.first.sum0(right) * right
            - self.second.sum0(right)
        )

    def sum(self, left, right):
        return self.prefix_sum(right) - self.prefix_sum(left)

    prod = sum

    def get(self, index):
        return self.sum(index, index + 1)

    def __len__(self):
        return self.n

    def tolist(self):
        values = self.first.tolist()
        values.pop()
        total = 0
        for index, delta in enumerate(values):
            total += delta
            values[index] = total
        return values

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return "RangeAddRangeSum(%r)" % self.tolist()
