"""元の順序で値が増加するように要素を選び、重みの合計を最大にする。"""


def weighted_lis(values, weights, strict=True, restore=False, allow_empty=True):
    """増加部分列の最大重みを求め、必要なら選んだ添字と値の列も返す。"""
    return _weighted_lis(values, weights, strict, restore, allow_empty, False)


def weighted_lis_values(values, weights, strict=True):
    """各位置を必ず末尾に選んだ増加部分列の最大重みを、元の添字順に返す。"""
    return _weighted_lis(values, weights, strict, False, True, True)


def _weighted_lis(values, weights, strict, restore, allow_empty, per_end):
    n = len(values)
    if n != len(weights):
        raise ValueError("values and weights must have the same length")
    if not n and not allow_empty:
        raise ValueError("cannot select an element from an empty sequence")

    if per_end:
        keys = set(values)
        result = [0] * n
    else:
        keys = {values[i] for i in range(n) if weights[i] > 0}
    if not per_end and not keys:
        if allow_empty:
            return (0, [], []) if restore else 0
        best = max(weights)
        if not restore:
            return best
        last = next(i for i in range(n) if weights[i] == best)
        return best, [last], [values[last]]

    ranks = {x: i for i, x in enumerate(sorted(keys), 1)}
    del keys
    size = len(ranks) + 1
    scores = [0] * size
    if restore:
        ends = [-1] * size
        parent = [-1] * n
    best = 0
    last = -1
    offset = 1 if strict else 0
    for i, weight in enumerate(weights):
        if not per_end and weight <= 0:
            continue
        r = ranks[values[i]]
        j = r - offset
        score = 0
        prev = -1
        while j:
            if scores[j] > score:
                score = scores[j]
                if restore:
                    prev = ends[j]
            j &= j - 1
        score += weight
        if per_end:
            result[i] = score
            if weight <= 0:
                continue
        elif score > best:
            best = score
            last = i
        if restore:
            parent[i] = prev
        while r < size and scores[r] < score:
            scores[r] = score
            if restore:
                ends[r] = i
            r += r & -r

    if per_end:
        return result
    if not restore:
        return best
    indices = []
    while last >= 0:
        indices.append(last)
        last = parent[last]
    indices.reverse()
    return best, indices, [values[i] for i in indices]
