"""各行から異なる列を一つずつ選び、合計の最小値・最大値と選んだ列を求める。"""

def _graph_matching_hungarian_monge(cost, sign):
    n = len(cost)
    a, b = (cost[0], cost[-1])
    cols = sorted(range(n), key=lambda j: a[j] - b[j])
    left, right = (cols[0], cols[-1])
    rows = sorted(range(n), key=lambda i: cost[i][left] - cost[i][right])
    prev = cost[rows[0]]
    for i in rows[1:]:
        row = cost[i]
        last = prev[left] - row[left]
        for j in cols:
            d = prev[j] - row[j]
            if type(d) is not int or d < last:
                return None
            last = d
        prev = row
    if sign < 0:
        cols.reverse()
    assignment = [0] * n
    for i, j in zip(rows, cols):
        assignment[i] = j
    return assignment

def _graph_matching_hungarian_transfer(cost, sign, price, match):
    n = len(cost)
    for i, assigned in enumerate(match):
        if assigned < 0:
            continue
        row = cost[i]
        other = 1 if assigned == 0 else 0
        delta = row[other] * sign - price[other]
        for j in range(n):
            if not delta:
                break
            if j != assigned:
                delta = min(delta, row[j] * sign - price[j])
        price[assigned] -= delta

def _graph_matching_hungarian_reduce(cost, sign, price, match, owner):
    n = len(cost)
    price[:] = [x * sign for x in cost[0]]
    best_row = [0] * n
    for i in range(1, n):
        row = cost[i]
        for j in range(n):
            x = row[j] * sign
            if x < price[j]:
                price[j] = x
                best_row[j] = i
    for j in range(n):
        i = j if cost[j][j] * sign == price[j] else best_row[j]
        if match[i] < 0:
            match[i] = j
            owner[j] = i
    if -1 not in match:
        return
    _graph_matching_hungarian_transfer(cost, sign, price, match)
    for _ in range(2):
        for i in range(n):
            if match[i] >= 0:
                continue
            row = cost[i]
            first = 0
            best = row[0] * sign - price[0]
            second = row[1] * sign - price[1]
            if second < best or (second == best and owner[1] < 0):
                first = 1
                best, second = (second, best)
            for j in range(2, n):
                x = row[j] * sign - price[j]
                if x < best or (x == best and owner[j] < 0):
                    second, best, first = (best, x, j)
                elif x < second:
                    second = x
            price[first] -= second - best
            old = owner[first]
            if old >= 0:
                match[old] = -1
            match[i] = first
            owner[first] = i

def _graph_matching_hungarian_assign(cost, sign):
    n = len(cost)
    if not n:
        return (0, [])
    m = len(cost[0])
    if m < n or any((len(row) != m for row in cost)):
        raise ValueError('hungarian requires a rectangular matrix with rows <= columns')
    if n == m and n > 1:
        assignment = _graph_matching_hungarian_monge(cost, sign)
        if assignment is not None:
            return (sum((cost[i][j] for i, j in enumerate(assignment))), assignment)
    match = [-1] * n
    owner = [-1] * m
    price = [0] * m
    if n == m and n > 1:
        _graph_matching_hungarian_reduce(cost, sign, price, match, owner)
    for root in range(n):
        if match[root] >= 0:
            continue
        row = cost[root]
        dist = [row[j] * sign - price[j] for j in range(m)]
        level = min(dist)
        col = dist.index(level)
        if owner[col] < 0:
            match[root] = col
            owner[col] = root
            continue
        free = owner.index(-1)
        pred = [root] * m
        settled = []
        used = bytearray(m)
        while owner[col] >= 0:
            i = owner[col]
            row = cost[i]
            used[col] = 1
            settled.append(col)
            offset = row[col] * sign - price[col] - level
            col = free
            level = dist[free]
            for j in range(m):
                if used[j]:
                    continue
                x = row[j] * sign - price[j] - offset
                if x < dist[j]:
                    dist[j] = x
                    pred[j] = i
                else:
                    x = dist[j]
                if x < level or (x == level and owner[j] < 0):
                    level, col = (x, j)
        for j in settled:
            price[j] += dist[j] - level
        while col >= 0:
            i = pred[col]
            owner[col] = i
            match[i], col = (col, match[i])
    return (sum((cost[i][j] for i, j in enumerate(match))), match)

def hungarian(cost):
    """各行に異なる列を割り当て、最小費用と行ごとの列番号を返す。"""
    return _graph_matching_hungarian_assign(cost, 1)

def hungarian_max(cost):
    """各行に異なる列を割り当て、最大利益と行ごとの列番号を返す。"""
    return _graph_matching_hungarian_assign(cost, -1)
import sys

def main():
    read = sys.stdin.buffer.readline
    costs = [list(map(int, read().split())) for _ in range(int(read()))]
    value, assignment = hungarian(costs)
    print(value)
    print(*assignment)
if __name__ == '__main__':
    main()
