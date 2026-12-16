"""回転や反転などの対称操作で一致する彩色を、まとめて1通りと数える。"""


def _color_sum(terms, colors, order, mod):
    if colors < 0 or (mod is not None and mod <= 0):
        raise ValueError("colors must be nonnegative and mod must be positive")
    if mod is None:
        return sum(freq * colors ** cycles for cycles, freq in terms) // order
    modulus = order * mod
    colors %= modulus
    total = sum(freq * pow(colors, cycles, modulus) for cycles, freq in terms)
    return total % modulus // order


class Polya:
    """置換群の巡回型を集計し、色数を変えながら異なる彩色を数える。"""

    __slots__ = ("_n", "_size", "_terms", "_counts")

    def __init__(self, group):
        n = None
        size = 0
        terms = {}
        counts = {}
        for p in group:
            if n is None:
                n = len(p)
            if len(p) != n:
                raise ValueError("permutations must have the same length")
            seen = bytearray(n)
            lengths = {}
            cycles = 0
            for i in range(n):
                if seen[i]:
                    continue
                j = i
                length = 0
                while not seen[j]:
                    seen[j] = 1
                    length += 1
                    j = p[j]
                    if not 0 <= j < n:
                        raise ValueError("permutation index out of range")
                if j != i:
                    raise ValueError("not a permutation")
                lengths[length] = lengths.get(length, 0) + 1
                cycles += 1
            term = tuple(sorted(lengths.items()))
            terms[term] = terms.get(term, 0) + 1
            counts[cycles] = counts.get(cycles, 0) + 1
            size += 1
        if not size:
            raise ValueError("empty group")
        self._n = n
        self._size = size
        self._terms = terms
        self._counts = counts

    def count(self, colors, mod=None):
        """各位置を colors 色から自由に選んだときの彩色数を返す。"""
        return _color_sum(self._counts.items(), colors, self._size, mod)

    def cycle_index(self, weights):
        """各置換について長さ i のサイクルごとに weights[i-1] を掛け、その平均を返す。"""
        from fractions import Fraction

        if len(weights) != self._n:
            raise ValueError("one weight per cycle length required")
        total = 0
        for term, freq in self._terms.items():
            value = freq
            for length, count in term:
                value *= weights[length - 1] ** count
            total += value
        result = Fraction(total, self._size)
        return result.numerator if result.denominator == 1 else result

    def items(self):
        """巡回型と出現数の組を初出順に返す。"""
        return list(self._terms.items())

    def __str__(self):
        return str(self.items())

    def __repr__(self):
        return f"Polya({self.items()})"


def _rotations(n, flip):
    divisors = [(1, 1)]
    rest = n
    p = 2
    while rest > 1:
        if p * p > rest:
            p = rest
        if rest % p == 0:
            size = len(divisors)
            power = 1
            while rest % p == 0:
                rest //= p
                phi = power * (p - 1)
                power *= p
                for i in range(size):
                    d, freq = divisors[i]
                    divisors.append((d * power, freq * phi))
        p = 3 if p == 2 else p + 2
    for d, freq in divisors:
        yield n // d, freq
    if flip:
        if n & 1:
            yield n // 2 + 1, n
        else:
            yield n // 2, n // 2
            yield n // 2 + 1, n // 2


def necklace(n, colors, flip=False, mod=None):
    """円周上の n 個の玉を塗る。回転を同一視し、flip=True なら裏返しも同一視する。"""
    if n < 1:
        raise ValueError("n must be positive")
    return _color_sum(_rotations(n, flip), colors, 2 * n if flip else n, mod)
