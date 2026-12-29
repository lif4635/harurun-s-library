"""文字列や数列を連結した結果が辞書順最小・最大になる順序を求める。"""


def _merge(parts, short, long, reverse):
    merged = []
    start = 0
    for j in long:
        b = parts[j]
        lo, hi = start, len(short)
        while lo < hi:
            mid = (lo + hi) // 2
            i = short[mid]
            a = parts[i]
            ab, ba = a + b, b + a
            if ab == ba:
                before = i < j
            else:
                before = ab > ba if reverse else ab < ba
            if before:
                lo = mid + 1
            else:
                hi = mid
        merged.extend(short[start:lo])
        merged.append(j)
        start = lo
    merged.extend(short[start:])
    return merged


def _sort_group(parts, group, reverse):
    width = 2 * max(len(parts[i]) for i in group)

    def key(i):
        a = parts[i]
        return (a * ((width - 1) // len(a) + 1))[:width]

    group.sort(key=key, reverse=reverse)


def concat_order(parts, reverse=False):
    """連結する順に元の添字を返す。空の列は先頭にまとめる。"""
    if not isinstance(parts, (list, tuple)):
        parts = list(parts)
    empty = []
    order = []
    total = longest = 0
    for i, part in enumerate(parts):
        if part:
            order.append(i)
            total += len(part)
            longest = max(longest, len(part))
        else:
            empty.append(i)
    n = len(order)
    if n < 2:
        return empty + order
    if total == longest * n:
        order.sort(key=parts.__getitem__, reverse=reverse)
    else:
        limit = 2 * total // n + 1
        if longest < limit:
            groups = [order]
        else:
            groups = [[] for _ in range((longest // limit).bit_length() + 1)]
            for i in order:
                groups[(len(parts[i]) // limit).bit_length()].append(i)
        order = []
        for group in groups:
            if not group:
                continue
            if len(group) > 1:
                _sort_group(parts, group, reverse)
            order = _merge(parts, order, group, reverse) if order else group
    return empty + order if empty else order


def min_concat(parts):
    """すべての文字列を一度ずつ使って辞書順最小の文字列を作る。"""
    parts = list(parts)
    return "".join(parts[i] for i in concat_order(parts))


def max_concat(parts):
    """すべての文字列を一度ずつ使って辞書順最大の文字列を作る。"""
    parts = list(parts)
    return "".join(parts[i] for i in concat_order(parts, True))
