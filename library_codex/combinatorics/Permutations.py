"""辞書順で前後の順列へ移動し、重複のない順列・部分順列を列挙する。"""

from itertools import permutations
from operator import gt, index, lt


def _permutation_step(a, before):
    i = len(a) - 2
    while i >= 0 and not before(a[i], a[i + 1]):
        i -= 1
    if i < 0:
        a.reverse()
        return False
    j = len(a) - 1
    while not before(a[i], a[j]):
        j -= 1
    a[i], a[j] = a[j], a[i]
    i += 1
    j = len(a) - 1
    while i < j:
        a[i], a[j] = a[j], a[i]
        i += 1
        j -= 1
    return True


def next_permutation(a):
    """a を次の順列に書き換える。最後なら昇順に戻して False を返す。"""
    return _permutation_step(a, lt)


def prev_permutation(a):
    """a を前の順列に書き換える。先頭なら降順に戻して False を返す。"""
    return _permutation_step(a, gt)


def distinct_permutations(values, r=None):
    """同じ並びを一度だけ、長さ r のタプルとして辞書順に返す。"""
    if r is not None:
        r = index(r)
        if r < 0:
            raise ValueError("r must be nonnegative")
        if r == 0:
            yield ()
            return
    a = sorted(values)
    n = len(a)
    if r is None:
        r = n
    if r > n:
        return
    if all(a[i - 1] < a[i] for i in range(1, n)):
        yield from permutations(a, r)
        return
    if r == n:
        yield tuple(a)
        while next_permutation(a):
            yield tuple(a)
        return
    last = list(range(n))
    for i in range(n - 2, -1, -1):
        if not a[i] < a[i + 1]:
            last[i] = last[i + 1]
    link = list(range(1, n + 1)) + [0]
    parent = [0] * r
    chosen = [0] * r
    row = [None] * r
    depth = 0
    prev = n
    while True:
        i = link[prev]
        if i != n:
            row[depth] = a[i]
            if depth + 1 == r:
                yield tuple(row)
                prev = last[i]
            else:
                parent[depth] = prev
                chosen[depth] = i
                link[prev] = link[i]
                depth += 1
                prev = n
        elif depth:
            depth -= 1
            i = chosen[depth]
            link[parent[depth]] = i
            prev = last[i]
        else:
            return
