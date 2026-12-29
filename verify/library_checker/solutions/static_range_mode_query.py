"""更新のない列で、区間の最頻値・最初の出現位置・出現回数を求める。"""
from bisect import bisect_left
from math import isqrt

class StaticRangeMode:
    """Return a most frequent value in a half-open range in O(sqrt(N))."""
    __slots__ = ('values', 'n', 'block_size', 'block_count', '_modes', 'positions', '_ids', '_ranks', '_occurrences', '_mode_counts', '_mode_indices')

    def __init__(self, values, block_size=None):
        values = list(values)
        n = len(values)
        if block_size is None:
            block_size = max(1, isqrt(max(1, n)))
        if block_size <= 0:
            raise ValueError('block_size must be positive')
        ids = []
        ranks = []
        occurrences = []
        positions = {}
        mapping = {}
        for index, value in enumerate(values):
            code = mapping.get(value)
            if code is None:
                code = len(occurrences)
                mapping[value] = code
                row = []
                occurrences.append(row)
                positions[value] = row
            row = occurrences[code]
            ids.append(code)
            ranks.append(len(row))
            row.append(index)
        block_count = (n + block_size - 1) // block_size
        self.values = values
        self.n = n
        self.block_size = block_size
        self.block_count = block_count
        self.positions = positions
        self._ids = ids
        self._ranks = ranks
        self._occurrences = occurrences
        self._modes = None
        if len(occurrences) <= 2 or len(occurrences) == n:
            self._mode_counts = self._mode_indices = None
            return
        mode_counts = [[0] * block_count for _ in range(block_count)]
        mode_indices = [[n] * block_count for _ in range(block_count)]
        for first_block in range(block_count):
            count = [0] * len(occurrences)
            first_position = [n] * len(occurrences)
            best_count = 0
            best_position = n
            for last_block in range(first_block, block_count):
                for index in range(last_block * block_size, min(n, (last_block + 1) * block_size)):
                    code = ids[index]
                    if count[code] == 0:
                        first_position[code] = index
                    current = count[code] + 1
                    count[code] = current
                    position = first_position[code]
                    if current > best_count or (current == best_count and position < best_position):
                        best_count = current
                        best_position = position
                mode_counts[first_block][last_block] = best_count
                mode_indices[first_block][last_block] = best_position
        self._mode_counts = mode_counts
        self._mode_indices = mode_indices

    @property
    def modes(self):
        if self._modes is None:
            size = self.block_count
            width = self.block_size
            rows = [[None] * size for _ in range(size)]
            for i in range(size):
                for j in range(i, size):
                    if self._mode_indices is None:
                        rows[i][j] = self.mode(i * width, min(self.n, (j + 1) * width))[0]
                    else:
                        rows[i][j] = self.values[self._mode_indices[i][j]]
            self._modes = rows
        return self._modes

    def count(self, value, left, right):
        """Return occurrences of value in [left, right)."""
        row = self.positions.get(value, ())
        return bisect_left(row, right) - bisect_left(row, left)

    def mode(self, left, right):
        """Return (value, count); ties use the earliest range occurrence."""
        index, count = self.mode_index(left, right)
        return (self.values[index], count) if count else (None, 0)

    def mode_index(self, left, right):
        """最頻値の区間内で最初の添字と回数を返す。同率なら最左を選ぶ。"""
        if not 0 <= left <= right <= self.n:
            raise IndexError('invalid half-open range')
        if left == right:
            return (None, 0)
        ids = self._ids
        ranks = self._ranks
        occurrences = self._occurrences
        if self._mode_indices is None:
            if len(occurrences) == self.n:
                return (left, 1)
            code = ids[left]
            last = right - 1
            end = ranks[last] + 1 if ids[last] == code else last - ranks[last]
            count = end - ranks[left]
            other = right - left - count
            if count >= other:
                return (left, count)
            return (occurrences[1 - code][left - ranks[left]], other)
        width = self.block_size
        first_full = (left + width - 1) // width
        after_full = right // width
        best_count = 0
        best_position = self.n
        left_end = right
        right_start = right
        if first_full < after_full:
            best_count = self._mode_counts[first_full][after_full - 1]
            best_position = self._mode_indices[first_full][after_full - 1]
            left_end = first_full * width
            right_start = after_full * width
        for index in range(left, left_end):
            row = occurrences[ids[index]]
            rank = ranks[index]
            if rank and row[rank - 1] >= left:
                continue
            while rank + best_count < len(row) and row[rank + best_count] < right:
                best_count += 1
                best_position = index
            if index < best_position and rank + best_count <= len(row):
                if row[rank + best_count - 1] < right:
                    best_position = index
        for index in range(right - 1, right_start - 1, -1):
            row = occurrences[ids[index]]
            rank = ranks[index]
            if rank + 1 < len(row) and row[rank + 1] < right:
                continue
            while rank - best_count >= 0 and row[rank - best_count] >= left:
                best_count += 1
                best_position = row[rank - best_count + 1]
            begin = rank - best_count + 1
            if begin >= 0 and left <= row[begin] < best_position:
                best_position = row[begin]
        return (best_position, best_count)
    query = mode

    def tolist(self):
        return self.values[:]

    def __str__(self):
        return str(self.tolist())

    def __repr__(self):
        return 'StaticRangeMode(%r)' % self.tolist()
import sys

def main():
    read = sys.stdin.buffer.readline
    n, q = map(int, read().split())
    table = StaticRangeMode(list(map(int, read().split())))
    result = []
    for _ in range(q):
        left, right = map(int, read().split())
        value, count = table.mode(left, right)
        result.append(f'{value} {count}')
    sys.stdout.write('\n'.join(result))
if __name__ == '__main__':
    main()
