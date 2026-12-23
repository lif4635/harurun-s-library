"""列の周期、先頭と末尾が一致する長さ、各接頭辞の出現回数を求める。"""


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


def prefix_counts(sequence, text=None):
    """各 k について、sequence[:k] が本文に現れる回数を重なりも含めて返す。"""
    n = len(sequence)
    if text is None or text is sequence:
        counts = [1] * (n + 1)
        pi = prefix_function(sequence)
    else:
        m = len(text)
        counts = [0] * (n + 1)
        if not n or not m:
            counts[0] = m + 1
            return counts
        counts[0] = 1
        if n > m:
            n = m
            sequence = sequence[:n]
        pi = prefix_function(sequence)
        j = 0
        for value in text:
            while j and value != sequence[j]:
                j = pi[j - 1]
            if value == sequence[j]:
                j += 1
            counts[j] += 1
            if j == n:
                j = pi[j - 1]
    for i in range(n, 0, -1):
        counts[pi[i - 1]] += counts[i]
    return counts
