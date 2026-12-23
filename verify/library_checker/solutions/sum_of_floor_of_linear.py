"""一次式を割った商の総和と、余りが指定区間に入る整数の個数を求める。"""
from math import gcd

def floor_sum(n, modulus, multiplier, addend):
    """0 <= i < n で (multiplier*i + addend) // modulus を足す。"""
    if n < 0 or modulus <= 0:
        raise ValueError('requires n >= 0 and modulus > 0')
    quotient_a, multiplier = divmod(multiplier, modulus)
    quotient_b, addend = divmod(addend, modulus)
    answer = quotient_a * n * (n - 1) // 2 + quotient_b * n
    while True:
        if multiplier >= modulus:
            quotient, multiplier = divmod(multiplier, modulus)
            answer += quotient * n * (n - 1) // 2
        if addend >= modulus:
            quotient, addend = divmod(addend, modulus)
            answer += quotient * n
        maximum = multiplier * n + addend
        if maximum < modulus:
            return answer
        n, addend = divmod(maximum, modulus)
        multiplier, modulus = (modulus, multiplier)

def mod_affine_range_count(multiplier, addend, modulus, x_limit, y_limit, *, x_start=0, y_start=0):
    """[x_start, x_limit) で一次式の余りが [y_start, y_limit) に入る整数を数える。"""
    if modulus <= 0 or not 0 <= y_start <= y_limit <= modulus:
        raise ValueError('requires modulus > 0 and 0 <= y_start <= y_limit <= modulus')
    if x_start > x_limit:
        raise ValueError('requires x_start <= x_limit')
    n = x_limit - x_start
    width = y_limit - y_start
    if not n or not width:
        return 0
    if width == modulus:
        return n
    a = multiplier % modulus
    b = (a * x_start + addend - y_start) % modulus
    if not a:
        return n if b < width else 0
    answer = 0
    if n >= 1 << 63 and n >= modulus:
        d = gcd(a, modulus)
        cycles, n = divmod(n, modulus // d)
        answer = cycles * ((width + d - 1 - b % d) // d)
    if n <= 8:
        for _ in range(n):
            answer += b < width
            b += a
            if b >= modulus:
                b -= modulus
        return answer
    while a:
        n, end = divmod(a * n + b, modulus)
        if b < width:
            answer += (width - b + a - 1) // a
        if end < width:
            answer -= (width - end + a - 1) // a
        whole, width = divmod(width, a)
        answer += whole * n
        if not n or not width:
            return answer
        b = end % a
        a, modulus = (modulus % a, a)
    return answer + n if b < width else answer
import sys
read = sys.stdin.buffer.readline
answers = [str(floor_sum(*map(int, read().split()))) for _ in range(int(read()))]
sys.stdout.write('\n'.join(answers) + '\n')
