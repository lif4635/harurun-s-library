import random

from library_codex.string.ZAlgorithm import z_algorithm


def brute_z(sequence):
    result = []
    for start in range(len(sequence)):
        length = 0
        while (
            start + length < len(sequence)
            and sequence[length] == sequence[start + length]
        ):
            length += 1
        result.append(length)
    return result


def test_z_algorithm_against_brute():
    rng = random.Random(0)
    values = ["", "a", "aaaa", "abacaba", bytes((0, 1, 0, 1, 0))]
    values.extend(
        "".join(rng.choice("abcd") for _ in range(rng.randrange(100)))
        for _ in range(5000)
    )
    values.extend(
        tuple(rng.randrange(-2, 3) for _ in range(rng.randrange(50)))
        for _ in range(1000)
    )
    for sequence in values:
        assert z_algorithm(sequence) == brute_z(sequence)


def test_repetitive_sequence():
    size = 300000
    z = z_algorithm("a" * size)
    assert z[0] == size
    assert z[-1] == 1
