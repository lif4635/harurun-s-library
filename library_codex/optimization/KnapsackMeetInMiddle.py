"""容量が大きく品物数が少ない0/1ナップサックを半分全列挙で解く。"""


def _frontier(items, capacity):
    states = [(0, 0)]
    for w, v in items:
        merged = []
        i = j = 0
        size = len(states)
        best = -1
        while i < size or j < size:
            if j < size and states[j][0] + w > capacity:
                j = size
            if i < size and (j == size or states[i][0] <= states[j][0] + w):
                weight, value = states[i]
                i += 1
            elif j < size:
                weight, value = states[j]
                weight += w
                value += v
                j += 1
            else:
                break
            if value > best:
                if merged and merged[-1][0] == weight:
                    merged[-1] = (weight, value)
                else:
                    merged.append((weight, value))
                best = value
        states = merged
    return states


def knapsack_mitm(weights, values, capacity):
    """各品物を高々1個選び、総重量がcapacity以下となる最大価値を返す。"""
    if capacity < 0 or len(weights) != len(values):
        raise ValueError("invalid capacity or array lengths")
    if any(w < 0 for w in weights):
        raise ValueError("weights must be nonnegative")
    base = sum(v for w, v in zip(weights, values) if w == 0 and v > 0)
    items = [(w, v) for w, v in zip(weights, values) if 0 < w <= capacity and v > 0]
    middle = len(items) // 2
    left = _frontier(items[:middle], capacity)
    right = _frontier(items[middle:], capacity)
    j = len(right) - 1
    answer = 0
    for w, v in left:
        while j >= 0 and w + right[j][0] > capacity:
            j -= 1
        if j < 0:
            break
        candidate = v + right[j][1]
        if candidate > answer:
            answer = candidate
    return base + answer
