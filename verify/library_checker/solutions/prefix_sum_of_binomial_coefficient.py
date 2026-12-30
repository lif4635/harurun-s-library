"""階乗表を使うCombと、小さいk向けの乗法式で二項係数を計算する。"""
DEFAULT_MOD = 998244353

class Comb:
    """素数mod上の階乗表を必要なところまで自動で拡張する。"""
    __slots__ = ('mod', 'fac', 'finv')

    def __init__(self, lim=0, mod=DEFAULT_MOD):
        """0からlimまでの階乗表を構築する。O(lim + log mod)。"""
        self.mod = mod
        self.fac = [1]
        self.finv = [1]
        self.ensure(lim)

    def ensure(self, size):
        """階乗表と逆階乗表をsizeまで拡張する。"""
        old = len(self.fac) - 1
        if size <= old:
            return
        mod = self.mod
        self.fac.extend([1] * (size - old))
        for value in range(old + 1, size + 1):
            self.fac[value] = self.fac[value - 1] * value % mod
        self.finv.extend([1] * (size - old))
        self.finv[size] = pow(self.fac[size], -1, mod)
        for value in range(size, old + 1, -1):
            self.finv[value - 1] = self.finv[value] * value % mod

    def F(self, a):
        """a!をmodで割った余りを返す。"""
        if a < 0:
            raise ValueError('a must be nonnegative')
        self.ensure(a)
        return self.fac[a]

    def Fi(self, a):
        """1/a!をmodで割った余りを返す。"""
        if a < 0:
            raise ValueError('a must be nonnegative')
        self.ensure(a)
        return self.finv[a]

    def inv(self, n):
        """nのmodにおける乗法逆元を返す。O(1)、表の拡張時は償却O(n)。"""
        if not 0 < n < self.mod:
            raise ValueError('n must satisfy 0 < n < mod')
        self.ensure(n)
        return self.fac[n - 1] * self.finv[n] % self.mod

    def C(self, a, b):
        """二項係数C(a, b)を返す。範囲外なら0。"""
        if b < 0 or a < b or a < 0:
            return 0
        self.ensure(a)
        return self.fac[a] * self.finv[b] % self.mod * self.finv[a - b] % self.mod

    def __call__(self, a, b):
        """C(a, b)を返す。範囲外なら0。"""
        return self.C(a, b)

    def P(self, a, b):
        """順列数P(a, b)を返す。範囲外なら0。"""
        if b < 0 or a < b or a < 0:
            return 0
        self.ensure(a)
        return self.fac[a] * self.finv[a - b] % self.mod

    def H(self, a, b):
        """a種類から重複を許してb個選ぶ重複組合せH(a, b)を返す。"""
        if a == 0:
            return int(b == 0)
        return self.C(a + b - 1, b)

    def M(self, *k):
        """各種類の個数kから多項係数sum(k)!/prod(ki!)を返す。"""
        if any((ki < 0 for ki in k)):
            return 0
        n = sum(k)
        self.ensure(n)
        result = self.fac[n]
        finv = self.finv
        mod = self.mod
        for ki in k:
            result = result * finv[ki] % mod
        return result

    def catalan(self, n, m, k=0):
        """y <= x + kを保つ(n, m)までの格子路数を返す。O(1)。

        (0, 0)から右へn回、上へm回進む。境界y = x + k上は通れるが、
        その上へ出る経路は数えない。
        """
        if n < 0 or m < 0 or k < 0 or (m > n + k):
            return 0
        return (self.C(n + m, m) - self.C(n + m, m - k - 1)) % self.mod

def comb_small_k(n, k, mod=DEFAULT_MOD):
    """nが大きくkが小さいときに二項係数C(n, k)を乗法式で求める。

    O(min(k, n-k))。1からmin(k, n-k)までがmodで可逆である必要がある。
    """
    if k < 0 or n < k:
        return 0
    k = min(k, n - k)
    numerator = denominator = 1
    for i in range(1, k + 1):
        numerator = numerator * (n - k + i) % mod
        denominator = denominator * i % mod
    return numerator * pow(denominator, -1, mod) % mod
'二項係数の累積和と半開区間の和を、異なる n についてまとめて求める。'
from math import isqrt

class BinomialPrefix:
    """現在の (n, m) を動かし、m 以下の二項係数の和を更新する。"""
    __slots__ = ('combination', 'inverse_two', 'n', 'm', 'value')

    def __init__(self, combination):
        self.combination = combination
        self.inverse_two = pow(2, -1, combination.mod)
        self.n = self.m = 0
        self.value = 1

    def move(self, n, m):
        """(n, m) へ移動し、C(n, 0) から C(n, m) までの和を返す。"""
        comb = self.combination
        mod = comb.mod
        if not 0 <= m <= n < mod:
            raise ValueError('move requires 0 <= m <= n < mod')
        if isinstance(comb, Comb) and n >= len(comb.fac):
            comb.ensure(n)
        while self.m > m:
            self.value = (self.value - comb.C(self.n, self.m)) % mod
            self.m -= 1
        while self.n < n:
            self.value = (2 * self.value - comb.C(self.n, self.m)) % mod
            self.n += 1
        while self.n > n:
            self.n -= 1
            self.value = (self.value + comb.C(self.n, self.m)) * self.inverse_two % mod
        while self.m < m:
            self.m += 1
            self.value = (self.value + comb.C(self.n, self.m)) % mod
        return self.value

    def get(self):
        """現在の (n, m) に対する累積和を返す。"""
        return self.value

def _combinatorics_binomial_queries_row(inv, n, l, r, mod):
    total = 0
    while l + 4 <= r:
        j = n - l
        total = (total + inv[l] * inv[j] + inv[l + 1] * inv[j - 1] + inv[l + 2] * inv[j - 2] + inv[l + 3] * inv[j - 3]) % mod
        l += 4
    for k in range(l, r):
        total = (total + inv[k] * inv[n - k]) % mod
    return total

def _combinatorics_binomial_queries_prefix(queries, comb):
    (fac, inv, mod) = (comb.fac, comb.finv, comb.mod)
    limit = len(fac) - 1
    size = len(queries)
    if size * 8 >= limit and all((n == limit for (n, m) in queries)):
        row = [1] * (limit + 1)
        for k in range(1, limit + 1):
            row[k] = (row[k - 1] + fac[limit] * inv[k] % mod * inv[limit - k]) % mod
        return [row[m] for (n, m) in queries]
    block = max(1, limit // isqrt(size))
    power = [1] * (limit + 1)
    for i in range(limit):
        power[i + 1] = 2 * power[i] % mod
    half = (mod + 1) // 2
    result = [0] * size
    groups = [[] for _ in range(limit // block + 1)]
    for (i, (n, m)) in enumerate(queries):
        count = min(m + 1, n - m)
        center = (n + 1) // 2
        if count <= block // 4:
            value = fac[n] * _combinatorics_binomial_queries_row(inv, n, 0, count, mod) % mod
        elif center - count <= block // 4:
            middle = 0 if n & 1 else comb.C(n, center)
            value = ((power[n] - middle) * half - fac[n] * _combinatorics_binomial_queries_row(inv, n, count, center, mod)) % mod
        else:
            groups[n // block].append(count * size + i)
            continue
        result[i] = value if count == m + 1 else (power[n] - value) % mod
    if not any(groups):
        return result
    scaled = [0] * (limit + 1)
    factor = pow(power[limit], -1, mod)
    for i in range(limit, -1, -1):
        scaled[i] = fac[i] * factor % mod
        factor = 2 * factor % mod
    for (b, group) in enumerate(groups):
        if not group:
            continue
        group.sort()
        anchor = min(limit, b * block + block // 2)
        start = total = 0
        for key in group:
            (count, i) = divmod(key, size)
            (n, m) = queries[i]
            total = (total + _combinatorics_binomial_queries_row(inv, anchor, start, count, mod)) % mod
            start = count
            correction = 0
            (j, end) = (min(n, anchor), max(n, anchor))
            while j + 4 <= end:
                k = j - count + 1
                correction = (correction + scaled[j] * inv[k] + scaled[j + 1] * inv[k + 1] + scaled[j + 2] * inv[k + 2] + scaled[j + 3] * inv[k + 3]) % mod
                j += 4
            while j < end:
                correction = (correction + scaled[j] * inv[j - count + 1]) % mod
                j += 1
            correction = correction * inv[count - 1] % mod * half % mod
            if n > anchor:
                correction = -correction
            value = (total * scaled[anchor] + correction) % mod * power[n] % mod
            result[i] = value if count == m + 1 else (power[n] - value) % mod
    return result

def comb_prefix_sums(queries, mod=DEFAULT_MOD):
    """各 (n, m) について C(n, 0) から C(n, m) までの和を入力順に返す。"""
    if not queries:
        return []
    limit = 0
    for (n, m) in queries:
        if not 0 <= m <= n < mod or mod % 2 == 0:
            raise ValueError('expected 0 <= m <= n < mod and odd mod')
        limit = max(limit, n)
    return _combinatorics_binomial_queries_prefix(queries, Comb(limit, mod))

def comb_range_sums(queries, mod=DEFAULT_MOD):
    """各 (n, l, r) について半開区間 [l, r) の二項係数の和を入力順に返す。"""
    if not queries:
        return []
    limit = 0
    for (n, l, r) in queries:
        if not 0 <= n < mod or l > r or mod % 2 == 0:
            raise ValueError('expected 0 <= n < mod, l <= r and odd mod')
        limit = max(limit, n)
    comb = Comb(limit, mod)
    width = max(1, limit // isqrt(len(queries)))
    result = [0] * len(queries)
    ends = []
    indices = []
    for (i, (n, l, r)) in enumerate(queries):
        (l, r) = (max(0, l), min(n + 1, r))
        if l >= r:
            continue
        if r - l <= width:
            result[i] = comb.fac[n] * _combinatorics_binomial_queries_row(comb.finv, n, l, r, mod) % mod
            continue
        ends.append((n, r - 1))
        indices.append(i)
        if l:
            ends.append((n, l - 1))
            indices.append(~i)
    if ends:
        for (i, value) in zip(indices, _combinatorics_binomial_queries_prefix(ends, comb)):
            if i >= 0:
                result[i] = value
            else:
                result[~i] = (result[~i] - value) % mod
    return result
import sys

def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    answers = comb_prefix_sums([(next(data), next(data)) for _ in range(next(data))])
    sys.stdout.write('\n'.join(map(str, answers)) + '\n')
if __name__ == '__main__':
    main()
