"""指定した各区間に何種類の値が現れるか、まとめて求める。"""

def range_distinct(values, queries):
    """半開区間 [left, right) ごとの異なる値の個数を入力順に返す。"""
    if not isinstance(values, (list, tuple, str, bytes)):
        values = list(values)
    n = len(values)
    lefts = []
    rights = []
    start = n
    end = total = 0
    for (left, right) in queries:
        if not 0 <= left <= right <= n:
            raise ValueError('query must satisfy 0 <= left <= right <= len(values)')
        lefts.append(left)
        rights.append(right)
        if left < right:
            start = min(start, left)
            end = max(end, right)
            total += right - left
    q = len(lefts)
    if not total:
        return [0] * q
    span = end - start
    if total <= span + 2 * q:
        return [r - l if r - l < 2 else len(set(values[l:r])) for (l, r) in zip(lefts, rights)]
    head = [-1] * span
    rank = [0] * span
    answer = [0] * q
    for i in range(q):
        if lefts[i] != rights[i]:
            rank[lefts[i] - start] = 1
            pos = rights[i] - start - 1
            rights[i] = head[pos]
            head[pos] = i
    bit = [0] * (sum(rank) + 1)
    last = {}
    group = 0
    for pos in range(span):
        group += rank[pos]
        rank[pos] = group
        value = values[start + pos]
        k = last.get(value, 0)
        last[value] = group
        while k:
            bit[k] += 1
            k &= k - 1
        i = head[pos]
        while i != -1:
            left = lefts[i] - start
            count = pos + 1 - left
            k = rank[left]
            while k <= group:
                count -= bit[k]
                k += k & -k
            answer[i] = count
            i = rights[i]
    return answer
import sys
read = sys.stdin.buffer.readline
(n, q) = map(int, read().split())
values = list(map(int, read().split()))
queries = (map(int, read().split()) for _ in range(q))
sys.stdout.write('\n'.join(map(str, range_distinct(values, queries))) + '\n')
