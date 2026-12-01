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
import sys

def main():
    read = sys.stdin.buffer.readline
    count, mod = map(int, read().split())
    data = list(map(int, sys.stdin.buffer.read().split()))
    maximum = max(data[::2], default=0)
    comb = Comb(maximum, mod)
    result = [str(comb.C(data[i], data[i + 1])) for i in range(0, count * 2, 2)]
    sys.stdout.write('\n'.join(result))
if __name__ == '__main__':
    main()
