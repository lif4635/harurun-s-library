"""各区間に現れない最小の非負整数（mex）をまとめて求める。"""


def range_mex(values, queries):
    """半開区間 [left, right) ごとの mex を入力順に返す。"""
    if not isinstance(values, (list, tuple)):
        values = list(values)
    n = len(values)
    lefts = []
    rights = []
    start = n
    shortest = n + 1
    end = width = total = 0
    for left, right in queries:
        if not 0 <= left <= right <= n:
            raise ValueError("query must satisfy 0 <= left <= right <= len(values)")
        lefts.append(left)
        rights.append(right)
        if left < right:
            start = min(start, left)
            shortest = min(shortest, right - left)
            end = max(end, right)
            width = max(width, right - left)
            total += right - left

    q = len(lefts)
    answer = [0] * q
    if not width:
        return answer
    budget = 8 * (end - start + q)
    cutoff = width if total <= budget else budget // q
    if shortest <= cutoff:
        seen = [-1] * (cutoff + 1)
        start = n
        end = 0
        for i in range(q):
            left, right = lefts[i], rights[i]
            if right - left > cutoff:
                start = min(start, left)
                end = max(end, right)
                continue
            for j in range(left, right):
                value = values[j]
                if 0 <= value < right - left:
                    seen[value] = i
            mex = 0
            while seen[mex] == i:
                mex += 1
            answer[i] = mex
            rights[i] = left
        if not end:
            return answer

    present = bytearray(width + 1)
    for pos in range(start, end):
        value = values[pos]
        if 0 <= value < width:
            present[value] = 1
    limit = present.index(0)
    if not limit:
        return answer

    head = [-1] * (end - start)
    first = end
    for i in range(q):
        if lefts[i] < rights[i]:
            first = min(first, rights[i])
            pos = rights[i] - start - 1
            rights[i] = head[pos]
            head[pos] = i

    size = 1 << limit.bit_length()
    last = [-1] * (size << 1)
    sweep = start
    if (first - start) * 4 >= size:
        sweep = first - 1
        for pos in range(start, sweep):
            value = values[pos]
            if 0 <= value < limit:
                last[size + value] = pos
        for node in range(size - 1, 0, -1):
            last[node] = min(last[node << 1], last[node << 1 | 1])

    for pos in range(sweep, end):
        value = values[pos]
        if 0 <= value < limit:
            node = size + value
            last[node] = pos
            node >>= 1
            while node:
                a = last[node << 1]
                b = last[node << 1 | 1]
                new = a if a < b else b
                if last[node] == new:
                    break
                last[node] = new
                node >>= 1

        i = head[pos - start]
        while i != -1:
            left = lefts[i]
            node = size if last[size] < left else 1
            while node < size:
                node <<= 1
                if last[node] >= left:
                    node += 1
            answer[i] = node - size
            i = rights[i]
    return answer
