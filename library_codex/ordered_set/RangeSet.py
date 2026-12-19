"""整数集合を互いに交わらない半開区間 $[left, right)$ で保持する。"""

from library_codex.ordered_set.TreapSet import TreapSet


class _RangeStarts(TreapSet):
    __slots__ = ("ends", "sums")

    def __init__(self, starts, ends):
        self.ends = ends
        self.sums = []
        super().__init__(starts)

    def _new(self, key):
        node = super()._new(key)
        if node == len(self.sums):
            self.sums.append(0)
        self.sums[node] = self.ends[key] - key
        return node

    def _update(self, node):
        left = self.left[node]
        right = self.right[node]
        key = self.key[node]
        total = self.ends[key] - key
        size = 1
        if left >= 0:
            total += self.sums[left]
            size += self.size[left]
        if right >= 0:
            total += self.sums[right]
            size += self.size[right]
        self.sums[node] = total
        self.size[node] = size

    def _adjust(self, start, delta):
        node = self._find(start)
        while node >= 0:
            self.sums[node] += delta
            node = self.parent[node]

    def _prefix(self, value):
        node = self.root
        total = 0
        while node >= 0:
            start = self.key[node]
            if value <= start:
                node = self.left[node]
            else:
                right = self.right[node]
                end = self.ends[start]
                total += self.sums[node]
                if right >= 0:
                    total -= self.sums[right]
                if value <= end:
                    return total - (end - value)
                node = right
        return total


class RangeSet:
    """A set of integers stored as disjoint half-open intervals."""
    __slots__ = ("starts", "ends", "covered_length")

    def __init__(self, intervals=()):
        self.ends = {}
        self.covered_length = 0
        pairs = []
        left = right = None
        ordered = True
        for l, r in intervals:
            if l >= r:
                continue
            if right is None:
                left, right = l, r
            elif l > right or r < left:
                if r < left:
                    ordered = False
                pairs.append((left, right))
                left, right = l, r
            else:
                if l < left:
                    left = l
                    ordered = False
                if r > right:
                    right = r
        if right is None:
            self.starts = TreapSet()
            return
        pairs.append((left, right))
        if not ordered:
            pairs.sort(key=lambda p: p[0])
        left, right = pairs[0]
        total = 0
        for l, r in pairs:
            if l > right:
                self.ends[left] = right
                total += right - left
                left, right = l, r
            elif r > right:
                right = r
        self.ends[left] = right
        self.covered_length = total + right - left
        self.starts = TreapSet(self.ends)

    def _index(self):
        if not isinstance(self.starts, _RangeStarts):
            self.starts = _RangeStarts(self.starts, self.ends)
        return self.starts

    def add(self, left, right):
        """Add every integer in the half-open interval [left, right)."""
        if left >= right:
            return 0
        starts = self.starts
        ends = self.ends
        start = starts.le(left)
        if start is not None and ends[start] >= left:
            if ends[start] >= right:
                return 0
            left = start
            covered = ends[start] - start
        else:
            covered = 0
        start = starts.gt(left)
        if covered and start is not None and ends[start] < right:
            starts.discard(left)
            del ends[left]
        while start is not None and start <= right:
            starts.discard(start)
            end = ends.pop(start)
            covered += end - start
            if end >= right:
                right = end
                break
            start = starts.ge(left)
        if left not in ends:
            ends[left] = right
            starts.add(left)
        else:
            if isinstance(starts, _RangeStarts):
                starts._adjust(left, right - ends[left])
            ends[left] = right
        added = right - left - covered
        self.covered_length += added
        return added

    def discard(self, left, right):
        """Remove every integer in the half-open interval [left, right)."""
        if left >= right:
            return 0
        starts = self.starts
        ends = self.ends
        removed = 0
        start = starts.le(left)
        if start is not None and start < left and ends[start] > left:
            end = ends[start]
            if isinstance(starts, _RangeStarts):
                starts._adjust(start, left - end)
            ends[start] = left
            if end >= right:
                if end > right:
                    ends[right] = end
                    starts.add(right)
                self.covered_length -= right - left
                return right - left
            removed = end - left
        if start != left:
            start = starts.ge(left)
        while start is not None and start < right:
            starts.discard(start)
            end = ends.pop(start)
            if end > right:
                ends[right] = end
                starts.add(right)
                removed += right - start
                break
            removed += end - start
            start = starts.ge(left)
        self.covered_length -= removed
        return removed

    erase = discard

    def compact(self):
        self.ends = {start: self.ends[start] for start in self.starts}
        if isinstance(self.starts, _RangeStarts):
            self.starts = _RangeStarts(self.ends, self.ends)
        else:
            self.starts.compact()

    def count(self, left, right):
        if left >= right or not self.ends:
            return 0
        tree = self.starts
        if not isinstance(tree, _RangeStarts):
            total = 0
            start = tree.lt(right)
            for _ in range(2):
                if start is None or self.ends[start] <= left:
                    return total
                end = min(self.ends[start], right)
                if start <= left:
                    return total + end - left
                total += end - start
                start = tree.lt(start)
            if start is None or self.ends[start] <= left:
                return total
            tree = self._index()
        return tree._prefix(right) - tree._prefix(left)

    def kth(self, index):
        if index < 0 or index >= self.covered_length:
            raise IndexError("kth index out of range")
        tree = self._index()
        node = tree.root
        while True:
            left = tree.left[node]
            if left >= 0:
                if index < tree.sums[left]:
                    node = left
                    continue
                index -= tree.sums[left]
            start = tree.key[node]
            width = self.ends[start] - start
            if index < width:
                return start + index
            index -= width
            node = tree.right[node]

    def contains(self, value):
        """Return whether value belongs to one of the stored intervals."""
        start = self.starts.le(value)
        return start is not None and value < self.ends[start]

    def covers(self, left, right):
        if left >= right:
            return True
        start = self.starts.le(left)
        return start is not None and self.ends[start] >= right

    def intersects(self, left, right):
        if left >= right:
            return False
        start = self.starts.lt(right)
        return start is not None and self.ends[start] > left

    def next(self, value):
        start = self.starts.le(value)
        if start is not None and value < self.ends[start]:
            return value
        return self.starts.gt(value)

    def prev(self, value):
        start = self.starts.le(value)
        if start is not None:
            return min(value, self.ends[start] - 1)
        return None

    def mex(self, value=0):
        """Return the smallest integer at least value that is not stored."""
        start = self.starts.le(value)
        if start is not None and value < self.ends[start]:
            return self.ends[start]
        return value

    def intervals(self):
        """Return disjoint half-open intervals [left, right) by left endpoint."""
        return [(start, self.ends[start]) for start in self.starts]

    def __len__(self):
        """Return the number of disjoint intervals, not covered integers."""
        return len(self.starts)

    def __str__(self):
        return str(self.intervals())

    def __repr__(self):
        return "RangeSet(%r)" % self.intervals()
