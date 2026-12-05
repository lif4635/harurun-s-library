import random

import pytest

from library_codex.benchmarks.experiments.set_series_cache import RightCached, PrefixCached
from library_codex.bitwise_convolution.SetFunction import SubsetConvolution
from library_codex.benchmarks.baselines.set_function_cache import SubsetConvolution as Baseline


def partitions(series, mod):
    size = len(series)
    bits = size.bit_length() - 1
    result = [[0] * size for _ in range(bits + 1)]
    result[0][0] = 1
    for mask in range(1, size):
        required = mask & -mask
        subset = mask
        while subset:
            if subset & required:
                for count in range(1, bits + 1):
                    result[count][mask] += series[subset] * result[count - 1][mask ^ subset]
                    result[count][mask] %= mod
            subset = (subset - 1) & mask
    return result


@pytest.mark.parametrize("cls", [SubsetConvolution, RightCached, PrefixCached])
@pytest.mark.parametrize("mod", [2, 6, 998244353, 1000000007])
def test_cache_composition_and_transpose_against_partitions(cls, mod):
    rng = random.Random(510)
    engine = cls(mod)
    for bits in range(7):
        for _ in range(3):
            size = 1 << bits
            series = [0] + [rng.randrange(-mod, 3 * mod) for _ in range(size - 1)]
            coefficients = [rng.randrange(-mod, 3 * mod) for _ in range(bits + 1)]
            weights = [rng.randrange(-mod, 3 * mod) for _ in range(size)]
            original = series[:], coefficients[:], weights[:]
            powers = partitions(series, mod)
            expected = [sum(coefficients[k] * powers[k][mask] for k in range(bits + 1)) % mod for mask in range(size)]
            assert engine.compose_egf(series, coefficients) == expected
            assert getattr(engine, "cache", None) is None
            assert engine.transpose_compose_egf(series, weights) == [sum(a * b for a, b in zip(row, weights)) % mod for row in powers]
            assert getattr(engine, "cache", None) is None
            assert (series, coefficients, weights) == original
            assert engine.compose_egf(series, []) == [0] * size


def test_composition_has_no_persistent_input_cache():
    engine = SubsetConvolution()
    series = [0, 3, 5, 8, 13, 21, 34, 55]
    for mod in (998244353, 6, 2, 1000000007):
        engine.mod = mod
        powers = partitions(series, mod)
        expected = [sum((k + 1) * row[mask] for k, row in enumerate(powers)) % mod for mask in range(8)]
        assert engine.compose_egf(series, [1, 2, 3, 4]) == expected
        series[3] += 1
    assert engine.__slots__ == ("mod",)


@pytest.mark.parametrize("variant", ["retain", "clear", "consume"])
def test_cache_lifetime_against_partitions(variant):
    from library_codex.benchmarks.compare_set_series_cache_lifetime import load_engine

    cls, _ = load_engine(variant)
    rng = random.Random(62026)
    for mod in (2, 6, 998244353):
        engine = cls(mod)
        for bits in range(7):
            for _ in range(2):
                series = [0] + [rng.randrange(-mod, 2 * mod) for _ in range((1 << bits) - 1)]
                coefficients = [rng.randrange(-mod, 2 * mod) for _ in range(bits + 1)]
                before = series[:], coefficients[:]
                powers = partitions(series, mod)
                expected = [sum(c * row[i] for c, row in zip(coefficients, powers)) % mod for i in range(len(series))]
                assert engine.compose_egf(series, coefficients) == expected
                assert engine.compose_egf(series, []) == [0] * len(series)
                assert (series, coefficients) == before


def test_last_stage_consumes_cached_blocks():
    class Traced(SubsetConvolution):
        def __init__(self):
            super().__init__()
            self.seen = []

        def _multiply(self, first, second, cache=None):
            self.seen.append((len(first), None if cache is None else tuple(sorted(cache))))
            return super()._multiply(first, second, cache)

    engine = Traced()
    series = [0, 1, 2, 3, 4, 5, 6, 7]
    assert engine.compose_egf(series, [1, 2, 3, 4]) == Baseline().compose_egf(series, [1, 2, 3, 4])
    assert engine.seen[-3:] == [(1, (1, 2)), (2, (2,)), (4, None)]


@pytest.mark.parametrize("cls", [SubsetConvolution, RightCached, PrefixCached])
def test_failed_call_releases_cache(cls):
    engine = cls()
    with pytest.raises(ValueError):
        engine.compose_egf([1, 2], [1, 2])
    assert getattr(engine, "cache", None) is None
    with pytest.raises(ValueError):
        engine.transpose_compose_egf([0, 1, 2], [0, 1, 2])
    assert getattr(engine, "cache", None) is None
    assert engine.compose_egf([0, 3], [2, 4]) == [2, 12]


@pytest.mark.parametrize("cls", [SubsetConvolution, RightCached, PrefixCached])
def test_public_compose_and_projection(cls):
    rng = random.Random(521)
    candidate = cls()
    baseline = Baseline()
    for bits in (3, 5, 9):
        series = [rng.randrange(998244353) for _ in range(1 << bits)]
        outer = [rng.randrange(998244353) for _ in range(13)]
        weights = [rng.randrange(998244353) for _ in series]
        assert candidate.compose(outer, series) == baseline.compose(outer, series)
        assert candidate.power_projection(series, weights, 13) == baseline.power_projection(series, weights, 13)
        assert getattr(candidate, "cache", None) is None
