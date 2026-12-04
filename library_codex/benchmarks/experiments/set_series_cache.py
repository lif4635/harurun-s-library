from library_codex.benchmarks.baselines.set_function_cache import SubsetConvolution, _popcounts, _check_size


def lift(values, mod):
    size = len(values)
    bits = size.bit_length() - 1
    width = bits + 1
    counts = _popcounts(size)
    result = [0] * (size * width)
    for mask, value in enumerate(values):
        result[mask * width + counts[mask]] = value % mod
    step = 1
    while step < size:
        for start in range(0, size, step << 1):
            for offset in range(step):
                source = start + offset
                target = source + step
                first = source * width
                second = target * width
                for rank in range(counts[target]):
                    result[second + rank] += result[first + rank]
        step <<= 1
    return result, counts, bits, width


class RightCached(SubsetConvolution):
    __slots__ = ("cache", "limit")

    def __init__(self, mod=998244353):
        super().__init__(mod)
        self.cache = None
        self.limit = 0

    def _lift_and_zeta(self, first, second):
        size = len(first)
        if self.cache is None or size >= self.limit:
            return super()._lift_and_zeta(first, second)
        cached = self.cache.get(size)
        if cached is None:
            left, right, counts, bits, width = super()._lift_and_zeta(first, second)
            self.cache[size] = right
            return left, right, counts, bits, width
        left, counts, bits, width = lift(first, self.mod)
        return left, cached, counts, bits, width

    def compose_egf(self, series, derivatives):
        self.cache = {}
        self.limit = len(series) >> 1
        try:
            return super().compose_egf(series, derivatives)
        finally:
            self.cache = None

    def transpose_compose_egf(self, series, weights):
        self.cache = {}
        self.limit = len(series) >> 1
        try:
            return super().transpose_compose_egf(series, weights)
        finally:
            self.cache = None


class PrefixCached(RightCached):
    __slots__ = ("prefix", "prefix_width")

    def __init__(self, mod=998244353):
        super().__init__(mod)
        self.prefix = None
        self.prefix_width = 0

    def _lift_and_zeta(self, first, second):
        if self.prefix is None:
            return super()._lift_and_zeta(first, second)
        size = len(first)
        bits = size.bit_length() - 1
        width = bits + 1
        counts = _popcounts(size)
        if width == self.prefix_width:
            left = self.prefix
        else:
            left = [0] * (size * width)
            for mask, count in enumerate(counts):
                start = mask * width
                source = mask * self.prefix_width
                for rank in range(count + 1):
                    left[start + rank] = self.prefix[source + rank]
        right = self.cache.get(size)
        if right is None:
            right = lift(second, self.mod)[0]
            if size < self.limit:
                self.cache[size] = right
        return left, right, counts, bits, width

    def compose_egf(self, series, derivatives):
        _check_size(len(series))
        if series[0] % self.mod:
            raise ValueError("EGF composition requires series[0] = 0")
        bits = len(series).bit_length() - 1
        coefficients = [value % self.mod for value in derivatives[:bits + 1]]
        coefficients.extend([0] * (bits + 1 - len(coefficients)))
        current = [coefficients[bits]]
        self.cache = {}
        self.limit = len(series) >> 1
        try:
            for degree in range(bits - 1, -1, -1):
                stages = bits - degree
                self.prefix, _, _, self.prefix_width = lift(current, self.mod)
                next_values = [0] * (1 << stages)
                next_values[0] = coefficients[degree]
                for stage in range(stages):
                    half = 1 << stage
                    next_values[half:half << 1] = self.multiply(current[:half], series[half:half << 1])
                current = next_values
            return current
        finally:
            self.cache = None
            self.prefix = None
