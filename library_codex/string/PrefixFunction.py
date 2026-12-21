"""列全体の周期と、先頭と末尾が一致する長さを求める。"""


def prefix_function(sequence):
    n = len(sequence)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j and sequence[i] != sequence[j]:
            j = pi[j - 1]
        if sequence[i] == sequence[j]:
            j += 1
        pi[i] = j
    return pi


def periods(sequence, exact=False):
    n = len(sequence)
    if not n:
        return []
    pi = prefix_function(sequence)
    step = n - pi[-1]
    if exact:
        if step == n or n % step:
            return [n]
        from math import isqrt

        times = n // step
        small = [d for d in range(1, isqrt(times) + 1) if times % d == 0]
        result = [d * step for d in small]
        result.extend(n // d for d in reversed(small) if d * d != times)
        return result
    result = list(range(step, n - step + 1, step))
    i = n - len(result) * step
    while i:
        i = pi[i - 1]
        result.append(n - i)
    return result


def min_period(sequence, exact=False):
    n = len(sequence)
    if not n:
        return 0
    p = n - prefix_function(sequence)[-1]
    return n if exact and n % p else p


def borders(sequence):
    n = len(sequence)
    if not n:
        return []
    pi = prefix_function(sequence)
    step = n - pi[-1]
    result = list(range(n - step, step - 1, -step))
    i = n - len(result) * step
    while i:
        i = pi[i - 1]
        if i:
            result.append(i)
    result.reverse()
    return result
