import io
import random
from array import array

import pytest

from library_codex.algorithm.IntegerInput import read_ints


class ShortReads:
    def __init__(self, data, width):
        self.stream = io.BytesIO(data)
        self.width = width

    def read(self, size):
        assert size > 0
        return self.stream.read(min(size, self.width))


def test_signed_chunk_boundaries_and_counts():
    data = b" \t+12 -0\r\n-345\v67\f8"
    for width in range(1, len(data) + 1):
        for count in (None, 5):
            for typecode in (None, "i", "q"):
                actual = read_ints(ShortReads(data, width), count, typecode=typecode, chunk_size=7)
                assert list(actual) == [12, 0, -345, 67, 8]
                assert isinstance(actual, list if typecode is None else array)


def test_random_against_split():
    rng = random.Random(81094)
    for _ in range(500):
        values = [rng.randrange(-10**9, 10**9) for _ in range(rng.randrange(100))]
        tokens = [(("+" if rng.randrange(2) else "") + str(v)) if v >= 0 else str(v) for v in values]
        data = rng.choice((" ", "\n", "\r\n", "\t")).join(tokens).encode()
        if rng.randrange(2):
            data += b"\n"
        assert values == list(map(int, data.split()))
        for count in (None, len(values)):
            actual = read_ints(io.BytesIO(data), count, chunk_size=rng.randrange(1, 100))
            assert actual == values
            assert list(read_ints(io.BytesIO(data), count, typecode="q")) == values


def test_empty_eof_and_current_position():
    for data in (b"", b" \t\r\n\v\f"):
        assert read_ints(io.BytesIO(data)) == []
        assert read_ints(io.BytesIO(data), 0) == []
    stream = io.BytesIO(b"3\n10 -2 +4")
    assert int(stream.readline()) == 3
    assert read_ints(stream, 3) == [10, -2, 4]
    assert stream.read() == b""
    assert read_ints(io.BytesIO(b"-" + b"9" * 200), 1) == [-int(b"9" * 200)]


@pytest.mark.parametrize("data", [b"+", b"-", b"+ ", b"--1", b"1-2", b"1+2", b"1_2", b"1.0", b"0x10", b"1\x002", b"\xff", b"+\n1"])
def test_invalid_tokens(data):
    for width in (1, 2, 65536):
        with pytest.raises(ValueError):
            read_ints(io.BytesIO(data), chunk_size=width)


def test_invalid_counts_options_and_array_overflow():
    for data, count in ((b"1", 0), (b"", 1), (b"1 2", 1), (b"1 2 ", 3)):
        with pytest.raises(ValueError):
            read_ints(io.BytesIO(data), count)
    for options in ({"count": -1}, {"chunk_size": 0}, {"chunk_size": -1}, {"typecode": "f"}, {"typecode": ""}):
        with pytest.raises(ValueError):
            read_ints(io.BytesIO(b""), **options)
    for code in "bBhHiIlLqQ":
        bits = array(code).itemsize * 8
        signed = code.islower()
        lower = -(1 << (bits - 1)) if signed else 0
        upper = (1 << (bits - signed)) - 1
        data = f"{lower} {upper}".encode()
        assert list(read_ints(io.BytesIO(data), 2, typecode=code)) == [lower, upper]
        for bad in (lower - 1, upper + 1):
            for count in (None, 1):
                with pytest.raises(OverflowError):
                    read_ints(io.BytesIO(str(bad).encode()), count, typecode=code)
