from itertools import product
import random

from library_codex.sequence_structure.SlidingWindowMinimum import (
    sliding_window_maximum,
    sliding_window_minimum,
)


def test_sliding_window_minimum_random():
    rng = random.Random(420817)
    for size in range(1, 200):
        values = [rng.randrange(-100, 101) for _ in range(size)]
        for width in range(1, size + 1):
            expected = [
                min(values[index:index + width])
                for index in range(size - width + 1)
            ]
            assert sliding_window_minimum(values, width) == expected


def test_extrema_and_indices_exhaustive():
    methods = ((sliding_window_minimum, min), (sliding_window_maximum, max))
    for size in range(6):
        for values in product((-1, 0, 1), repeat=size):
            for width in range(-1, size + 2):
                starts = range(size - width + 1) if width > 0 else ()
                windows = [range(i, i + width) for i in starts]
                for solve, choose in methods:
                    expected = [choose(values[i:i + width]) for i in starts]
                    left = [choose(w, key=values.__getitem__) for w in windows]
                    right = [choose(reversed(w), key=values.__getitem__) for w in windows]
                    assert solve(values, width) == expected
                    assert solve(values, width, rightmost=False) == expected
                    assert solve(values, width, index=True) == right
                    assert solve(values, width, index=True, rightmost=True) == right
                    assert solve(values, width, index=True, rightmost=False) == left


def test_generator_and_keyword_arguments():
    assert sliding_window_minimum(values=(x for x in "baac"), width=2) == ["a", "a", "a"]
    assert sliding_window_maximum((x for x in "baac"), 2, index=True) == [0, 2, 3]
    assert sliding_window_maximum(iter("baac"), 2, index=True, rightmost=False) == [0, 1, 3]


def test_long_monotone_windows():
    size, width = 16000, 2053
    values = list(range(size))
    left = values[:size - width + 1]
    right = values[width - 1:]
    assert sliding_window_minimum(values, width, index=True) == left
    assert sliding_window_maximum(values, width, index=True) == right
    assert values == list(range(size))
    values.reverse()
    assert sliding_window_minimum(values, width, index=True) == right
    assert sliding_window_maximum(values, width, index=True) == left
    for solve in (sliding_window_minimum, sliding_window_maximum):
        assert solve([7] * size, width, index=True) == right
        assert solve([7] * size, width, index=True, rightmost=False) == left
