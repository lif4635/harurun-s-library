"""LIS・LDS の長さ、または転倒数を指定して辞書順最小の順列を作る。"""

from math import isqrt


def lis_lds_permutation(n, lis, lds):
    """最長増加部分列と最長減少部分列の長さを指定する。構築できなければ None。"""
    if n == lis == lds == 0:
        return []
    if lis <= 0 or lds <= 0 or not lis + lds - 1 <= n <= lis * lds:
        return None
    p = list(range(n))
    extra = n - lis
    end = n
    while extra:
        width = min(lds, extra + 1)
        left = end - width
        right = end - 1
        while left < right:
            p[left], p[right] = p[right], p[left]
            left += 1
            right -= 1
        end -= width
        extra -= width - 1
    return p


def inversion_permutation(n, k):
    """転倒数が k の順列を作る。構築できなければ None。"""
    if n < 0 or not 0 <= k <= n * (n - 1) // 2:
        return None
    if not k:
        return list(range(n))
    tail = (isqrt(8 * k - 1) + 1) // 2
    first = n - tail - 1
    pivot = first + k - tail * (tail - 1) // 2
    p = list(range(first))
    p.append(pivot)
    p.extend(range(n - 1, pivot, -1))
    p.extend(range(pivot - 1, first - 1, -1))
    return p
