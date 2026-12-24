"""非負整数の n 乗根を小数点以下切り捨てで求める。"""
from bisect import bisect_right
from math import isqrt, sqrt
_algorithm_integer_utilities_POWERS = tuple((tuple((x ** k for x in range(3, 1 << 63 // k + 1))) for k in range(16, 41)))

def integer_nth_root(number, degree):
    """degree 乗しても number を超えない最大の非負整数を返す。"""
    if number < 0:
        raise ValueError('number must be nonnegative')
    if degree <= 0:
        raise ValueError('degree must be positive')
    if number < 2 or degree == 1:
        return number
    if degree == 2:
        if number.bit_length() > 64:
            return isqrt(number)
        root = int(sqrt(number))
        while root * root > number:
            root -= 1
        while (root + 1) * (root + 1) <= number:
            root += 1
        return root
    bits = number.bit_length()
    if degree >= bits:
        return 1
    if bits <= 64 and degree >= 16:
        if degree > 40:
            return 2
        return 2 + bisect_right(_algorithm_integer_utilities_POWERS[degree - 16], number)
    if degree * 2 >= bits:
        return 2 + (3 ** degree <= number)
    if bits <= 64:
        root = int(number ** (1.0 / degree))
        while root ** degree > number:
            root -= 1
        while (root + 1) ** degree <= number:
            root += 1
        return root
    root = 1 << (bits + degree - 1) // degree
    exponent = degree - 1
    while True:
        next_root = (exponent * root + number // root ** exponent) // degree
        if next_root >= root:
            return root
        root = next_root
import sys

def solve():
    read = sys.stdin.buffer.readline
    answers = bytearray()
    for _ in range(int(read())):
        number, degree = read().split()
        root = integer_nth_root(int(number), int(degree))
        if root < 10:
            answers.append(48 + root)
        else:
            answers.extend(str(root).encode())
        answers.append(10)
    sys.stdout.buffer.write(answers)
solve()
