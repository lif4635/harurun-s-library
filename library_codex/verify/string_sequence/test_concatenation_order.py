from itertools import permutations, product
from random import Random

from library_codex.string_sequence.ConcatenationOrder import concat_order, max_concat, min_concat


def check_strings(parts):
    original = parts[:]
    empty = [i for i, s in enumerate(parts) if not s]
    indices = [i for i, s in enumerate(parts) if s]
    candidates = [("".join(parts[i] for i in order), order) for order in permutations(indices)]
    for reverse, choose, join in ((False, min, min_concat), (True, max, max_concat)):
        result, order = choose(candidates, key=lambda pair: pair[0])
        expected = empty + list(order)
        assert concat_order(parts, reverse=reverse) == expected
        assert concat_order(iter(parts), reverse) == expected
        assert join(parts) == join(iter(parts)) == result
        assert parts == original


def test_exhaustive_strings():
    for n in range(5):
        for parts in product(("", "a", "b", "aa", "ab", "ba"), repeat=n):
            check_strings(list(parts))


def test_random_unicode():
    rng = Random(123021)
    for _ in range(100):
        parts = ["".join(rng.choices("aaあ😀\0", k=rng.randrange(8)))
                 for _ in range(rng.randrange(7))]
        check_strings(parts)


def test_empty_and_equal_periods():
    parts = ["b", "", "abab", "a", "ab", "", "ababab", "b"]
    assert concat_order(parts) == [1, 5, 3, 2, 4, 6, 0, 7]
    assert concat_order(parts, reverse=True) == [1, 5, 0, 7, 2, 4, 6, 3]


def test_binary_and_integer_sequences():
    rng = Random(123022)
    for _ in range(60):
        data = [[rng.choice([0, 127, 128, 255]) for _ in range(rng.randrange(6))]
                for _ in range(rng.randrange(7))]
        integers = [[(value - 128) << 80 for value in row] for row in data]
        empty = [i for i, row in enumerate(data) if not row]
        orders = list(permutations(i for i, row in enumerate(data) if row))
        for reverse, choose in ((False, min), (True, max)):
            best = choose(orders, key=lambda order: [v for i in order for v in data[i]])
            expected = empty + list(best)
            for parts in (list(map(bytes, data)), integers, list(map(tuple, integers))):
                before = [row[:] for row in parts]
                assert concat_order(parts, reverse) == expected
                assert concat_order(iter(parts), reverse) == expected
                assert parts == before


def test_stability_across_length_groups():
    rng = Random(4319)
    for _ in range(12):
        parts = ["ab" * (1 << k) for k in range(8)] + ["ab"] * 250
        parts += ["ab" * 40 + "c", "ab" * 100 + "a", "", ""]
        rng.shuffle(parts)
        empty = [i for i, s in enumerate(parts) if not s]
        tied = [i for i, s in enumerate(parts) if s.endswith("b")]
        small = parts.index("ab" * 100 + "a")
        large = parts.index("ab" * 40 + "c")
        assert concat_order(parts) == empty + [small] + tied + [large]
        assert concat_order(parts, True) == empty + [large] + tied + [small]


def test_skewed_lengths_and_long_common_prefix():
    prefix = "ab" * 50000
    parts = [prefix + "c", "ab", prefix, prefix + "a"] + ["ab"] * 1024
    tied = [1, 2] + list(range(4, len(parts)))
    assert concat_order(parts) == [3] + tied + [0]
    assert concat_order(parts, reverse=True) == [0] + tied + [3]
