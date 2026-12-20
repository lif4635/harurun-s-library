"""一定の幅で区間をずらしながら、最小値・最大値またはその位置を求める。"""

from operator import ge, gt, le, lt


def _sliding_window(values, width, drop, index):
    if not isinstance(values, (list, tuple)):
        values = list(values)
    n = len(values)
    if width <= 0 or width > n:
        return []
    if width == 1:
        return list(range(n)) if index else list(values)
    if width == n:
        best = 0
        for i in range(1, n):
            if drop(values[best], values[i]):
                best = i
        return [best if index else values[best]]
    queue = [0] * width
    head = tail = 0
    result = [0] * (n - width + 1)
    for i, value in enumerate(values):
        while head != tail and drop(values[queue[tail - 1]], value):
            tail = tail - 1 if tail else width - 1
        queue[tail] = i
        tail += 1
        if tail == width:
            tail = 0
        left = i - width + 1
        if left >= 0:
            best = queue[head]
            result[left] = best if index else values[best]
            if best == left:
                head += 1
                if head == width:
                    head = 0
    return result


def sliding_window_minimum(values, width, *, index=False, rightmost=True):
    """長さ width の各区間の最小値を左から順に返す。index=True なら最小値の位置を返す。"""
    return _sliding_window(values, width, ge if rightmost else gt, index)


def sliding_window_maximum(values, width, *, index=False, rightmost=True):
    """長さ width の各区間の最大値を左から順に返す。index=True なら最大値の位置を返す。"""
    return _sliding_window(values, width, le if rightmost else lt, index)
