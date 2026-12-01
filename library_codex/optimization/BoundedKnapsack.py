"""品物ごとの使用個数に上限があるナップサックの、重さごとの最大価値を求める。"""


def knapsack_bounded(weights, values, counts, capacity):
    """dp[s]に総重量がちょうどsの最大価値、到達不能ならNoneを返す。"""
    if capacity < 0 or len(weights) != len(values) or len(weights) != len(counts):
        raise ValueError("invalid capacity or array lengths")
    if any(w < 0 for w in weights) or any(c < 0 for c in counts):
        raise ValueError("weights and counts must be nonnegative")
    dp = [None] * (capacity + 1)
    dp[0] = 0
    for w, v, count in zip(weights, values, counts):
        if not count or w > capacity:
            continue
        if not w:
            if v > 0:
                gain = v * count
                for s in range(capacity + 1):
                    if dp[s] is not None:
                        dp[s] += gain
            continue
        count = min(count, capacity // w)
        if count <= 3:
            for take in ((1,) if count == 1 else (1, count - 1)):
                weight, value = w * take, v * take
                for s in range(capacity, weight - 1, -1):
                    old = dp[s - weight]
                    if old is not None:
                        candidate = old + value
                        if dp[s] is None or candidate > dp[s]:
                            dp[s] = candidate
            continue
        if count == capacity // w:
            for s in range(w, capacity + 1):
                old = dp[s - w]
                if old is not None:
                    candidate = old + v
                    if dp[s] is None or candidate > dp[s]:
                        dp[s] = candidate
            continue
        size = capacity // w + 1
        positions = [0] * size
        scores = [0] * size
        for r in range(w):
            head = tail = 0
            k = 0
            for s in range(r, capacity + 1, w):
                if head < tail and positions[head] < k - count:
                    head += 1
                old = dp[s]
                if old is not None:
                    score = old - k * v
                    while head < tail and scores[tail - 1] <= score:
                        tail -= 1
                    positions[tail] = k
                    scores[tail] = score
                    tail += 1
                dp[s] = scores[head] + k * v if head < tail else None
                k += 1
    return dp
