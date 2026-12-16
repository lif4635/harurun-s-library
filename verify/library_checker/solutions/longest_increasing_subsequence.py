"""転倒数と最長増加部分列を求め、座標圧縮や区間の併合を行う。"""
from bisect import bisect_left, bisect_right

def inversion_count(values):
    """Count pairs i < j with values[i] > values[j]."""
    values = list(values)
    compressed = {value: i for (i, value) in enumerate(sorted(set(values)))}
    bit = [0] * (len(compressed) + 1)
    answer = 0
    for (seen, value) in enumerate(values):
        index = compressed[value] + 1
        prefix = 0
        i = index
        while i:
            prefix += bit[i]
            i &= i - 1
        answer += seen - prefix
        i = index
        while i < len(bit):
            bit[i] += 1
            i += i & -i
    return answer

def _algorithm_sequence_algorithms_lis_scan(values, strict, lengths):
    tails = []
    search = bisect_left if strict else bisect_right
    i = 0
    for value in values:
        if not tails or (tails[-1] < value if strict else not value < tails[-1]):
            tails.append(value)
            length = len(tails)
        else:
            position = search(tails, value, 0, len(tails) - 1)
            tails[position] = value
            length = position + 1
        if lengths is not None:
            lengths[i] = length
            i += 1
    return len(tails)

def lis_lengths(values, strict=True):
    """各位置を末尾にする最長増加部分列の長さを入力順に返す。"""
    if not isinstance(values, (list, tuple, range)):
        values = list(values)
    lengths = [0] * len(values)
    _algorithm_sequence_algorithms_lis_scan(values, strict, lengths)
    return lengths

def lis(values, strict=True, restore=False):
    """最長増加部分列の長さを求め、必要なら添字と値を復元する。"""
    if not restore:
        return _algorithm_sequence_algorithms_lis_scan(values, strict, None)
    if not isinstance(values, (list, tuple)):
        values = list(values)
    lengths = [0] * len(values)
    size = _algorithm_sequence_algorithms_lis_scan(values, strict, lengths)
    indices = [0] * size
    remaining = size
    for i in range(len(values) - 1, -1, -1):
        if lengths[i] == remaining:
            remaining -= 1
            indices[remaining] = i
            if not remaining:
                break
    return (size, indices, [values[i] for i in indices])

def coordinate_compress(values):
    """Return sorted unique values and their 0-indexed ranks."""
    ordered = sorted(set(values))
    mapping = {value: i for (i, value) in enumerate(ordered)}
    return (ordered, mapping)

def merge_intervals(intervals, merge_adjacent=True):
    """Merge half-open intervals [left, right), optionally including adjacency."""
    intervals = sorted(intervals)
    result = []
    for (left, right) in intervals:
        if left > right:
            raise ValueError('interval endpoints are reversed')
        separated = result and (left > result[-1][1] if merge_adjacent else left >= result[-1][1])
        if not result or separated:
            result.append([left, right])
        elif right > result[-1][1]:
            result[-1][1] = right
    return [tuple(interval) for interval in result]
import sys

def main():
    read = sys.stdin.buffer.readline
    n = int(read())
    (length, indices, values) = lis(map(int, read().split()), restore=True)
    print(length)
    print(*indices)
if __name__ == '__main__':
    main()
