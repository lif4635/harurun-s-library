import itertools
import random
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from algorithm.DynamicProgramming import (  # noqa: E402
    knapsack_01_max,
    subset_sum_possible,
    subset_sum_restore,
)
from algorithm.Fibonacci import fibonacci  # noqa: E402
from algorithm.RangeQueries import Mo  # noqa: E402
from algorithm.Search import binary_search_int  # noqa: E402


def test_fibonacci_and_binary_search():
    a, b = 0, 1
    for n in range(1000):
        assert fibonacci(n) == a
        assert fibonacci(n, 97) == a % 97
        a, b = b, a + b
    for target in range(-100, 101):
        assert binary_search_int(lambda x: x >= target, target - 1000,
                                 target + 1000) == target


def test_knapsack_and_subset_sum_against_subsets():
    rng = random.Random(91)
    for n in range(13):
        for _ in range(250):
            weights = [rng.randrange(11) for _ in range(n)]
            values = [rng.randrange(-10, 20) for _ in range(n)]
            capacity = rng.randrange(35)
            expected = max(
                sum(values[i] for i in range(n) if mask >> i & 1)
                for mask in range(1 << n)
                if sum(weights[i] for i in range(n) if mask >> i & 1) <= capacity
            )
            assert knapsack_01_max(weights, values, capacity) == expected
            target = rng.randrange(35)
            bits = subset_sum_possible(weights, target)
            possible = any(sum(weights[i] for i in range(n) if mask >> i & 1) == target
                           for mask in range(1 << n))
            assert bool(bits >> target & 1) == possible
            restored = subset_sum_restore(weights, target)
            assert (restored is not None) == possible
            if restored is not None:
                assert len(restored) == len(set(restored))
                assert sum(weights[i] for i in restored) == target


def test_mo_and_small_utilities():
    rng = random.Random(92)
    values = [rng.randrange(100) for _ in range(500)]
    queries = [(rng.randrange(501), rng.randrange(501)) for _ in range(2000)]
    queries = [(min(l, r), max(l, r)) for l, r in queries]
    mo = Mo(len(values), len(queries))
    for query in queries:
        mo.add_query(*query)
    current = 0
    add = lambda i: None
    # Closures using a box keep the callback path representative.
    box = [0]
    def add_value(i):
        box[0] += values[i]
    def remove_value(i):
        box[0] -= values[i]
    answer = mo.run(add_value, add_value, remove_value, remove_value,
                    lambda: box[0])
    assert answer == [sum(values[l:r]) for l, r in queries]
