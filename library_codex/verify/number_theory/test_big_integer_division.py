import random
import sys

import pytest

from library_codex.number_theory.BigIntegerDivision import divide_decimal, divide_hex


def decimal(value):
    n = abs(value)
    chunks = []
    base = 10 ** 600
    while n >= base:
        n, low = divmod(n, base)
        chunks.append(str(low).zfill(600))
    return ("-" if value < 0 else "") + str(n) + "".join(reversed(chunks))


def hexadecimal(value):
    return format(value, "X")


def check_division(divide, encode, a, b):
    first, second = encode(a), encode(b)
    assert divide(first, second) == tuple(map(encode, divmod(a, b)))
    q = abs(a) // abs(b)
    if (a < 0) != (b < 0):
        q = -q
    assert divide(first, second, trunc=True) == (encode(q), encode(a - b * q))


def test_division():
    rng = random.Random(6519)
    for bits in (1, 31, 2048, 2049, 4096, 8193, 16001):
        for quotient_bits in (0, 1, 2048, 2049, 4097, 17001):
            for _ in range(3):
                divisor = rng.getrandbits(bits) | (1 << (bits - 1))
                quotient = rng.getrandbits(quotient_bits)
                for remainder in (0, 1, divisor - 1, rng.randrange(divisor)):
                    first = divisor * quotient + remainder
                    for a, b in ((first, divisor), (-first, divisor), (first, -divisor), (-first, -divisor)):
                        check_division(divide_hex, hexadecimal, a, b)


def test_rounding_and_format():
    for divide, first, second, floor, trunc in (
        (divide_decimal, "-00017", "+005", ("-4", "3"), ("-3", "-2")),
        (divide_decimal, "+0002", "-005", ("-1", "-3"), ("0", "2")),
        (divide_hex, "-00fF", "+0010", ("-10", "1"), ("-F", "-F")),
        (divide_hex, "000ff", "-0010", ("-10", "-1"), ("-F", "F")),
    ):
        assert divide(first, second) == divide(first, second, trunc=False) == floor
        assert divide(first, second, trunc=True) == trunc
        with pytest.raises(TypeError):
            divide(first, second, True)


def test_large_constructed_division():
    rng = random.Random(87511)
    for divisor_bits, quotient_bits in ((300001, 250003), (10007, 900001), (900001, 2100)):
        divisor = rng.getrandbits(divisor_bits) | (1 << (divisor_bits - 1))
        quotient = rng.getrandbits(quotient_bits) | (1 << (quotient_bits - 1))
        for remainder in (0, 1, divisor - 1):
            first = hexadecimal(divisor * quotient + remainder)
            assert divide_hex(first, hexadecimal(divisor)) == (hexadecimal(quotient), hexadecimal(remainder))


def test_small_signed_division():
    for first in range(-100, 101):
        for second in range(-25, 26):
            if second:
                check_division(divide_decimal, str, first, second)


def test_decimal():
    rng = random.Random(651978)
    for size in (1, 31, 511, 512, 513, 1023, 1024, 1025, 4097, 8193):
        for other in (1, size // 2 + 1, size):
            first = rng.randrange(10 ** (size - 1), 10 ** size)
            second = rng.randrange(10 ** (other - 1), 10 ** other)
            for a, b in ((first, second), (-first, second), (first, -second), (-first, -second)):
                check_division(divide_decimal, decimal, a, b)


def test_block_division_carry():
    rng = random.Random(234567)
    for size in (1, 511, 512, 513, 1024, 1025, 2049):
        b = 7 * 10 ** (size - 1) + 1
        width = max(512, 1 << (size - 1).bit_length())
        for q in (10 ** (width * 3) - 1, 31 * 10 ** (width * 3) - 1, rng.randrange(10 ** (width * 4))):
            a = q * b + b - 1
            check_division(divide_decimal, decimal, -a, b)
            check_division(divide_decimal, decimal, a, -b)


def test_near_equal_and_exact_powers():
    for divide, encode, radix in ((divide_decimal, decimal, 10), (divide_hex, hexadecimal, 16)):
        for digits in (511, 512, 513, 1024):
            power = radix ** digits
            for first in (power - 1, power, power + 1, power * power):
                check_division(divide, encode, -first, power)
                check_division(divide, encode, first, -power)


@pytest.mark.parametrize("options", ({}, {"trunc": True}))
def test_validation(options):
    for function in (divide_decimal, divide_hex):
        for value in ("", "+", "-", " 1", "1 ", "1_0", "0x10", "１２", "--1", "G", "9" * 512 + "G"):
            with pytest.raises(ValueError):
                function(value, "2", **options)
            with pytest.raises(ValueError):
                function("2", value, **options)
            with pytest.raises(ValueError):
                function(value, "-000", **options)
        for zero in ("0", "-000", "+" + "0" * 513):
            with pytest.raises(ZeroDivisionError):
                function("1", zero, **options)
            assert function(zero, "-123", **options) == ("0", "0")
    with pytest.raises(ValueError):
        divide_decimal("f", "1", **options)


def test_decimal_digit_limit():
    old = sys.get_int_max_str_digits()
    try:
        sys.set_int_max_str_digits(640)
        power = "1" + "0" * 5000
        nines = "9" * 5000
        assert divide_decimal("1" + "0" * 10000, power) == (power, "0")
        assert divide_decimal("9" * 9000, "1") == ("9" * 9000, "0")
        assert divide_decimal("-" + nines * 2, power) == ("-" + power, "1")
        assert divide_decimal("-" + nines * 2, power, trunc=True) == ("-" + nines, "-" + nines)
        assert sys.get_int_max_str_digits() == 640
    finally:
        sys.set_int_max_str_digits(old)
