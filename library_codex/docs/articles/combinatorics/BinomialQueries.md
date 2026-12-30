# 選ぶ個数に範囲を指定して組合せを数える

## 主な機能

$$n$$ 個の異なる要素から、指定した個数を選ぶ方法を数える。

- `comb_prefix_sums`：$$0$$ 個から $$m$$ 個まで。$$m$$ 個を含む。
- `comb_range_sums`：$$l$$ 個以上 $$r$$ 個未満。$$r$$ 個は含まない。

どちらも組ごとに $$n$$ を変えられる。最大の $$n$$ を $$N$$、組の数を $$Q$$ とすると、固定の法で $$O(N\sqrt Q + Q\log(Q+1))$$ 時間、$$O(N+Q)$$ 領域。

## 使い方

```python
from library_codex.combinatorics.BinomialQueries import comb_prefix_sums, comb_range_sums

assert comb_prefix_sums([(5, 2), (3, 3)]) == [16, 8]
assert comb_range_sums([(5, 1, 3), (5, 2, 2)]) == [15, 0]
```

$$n=5$$ のとき、選ぶ個数が少ない順に `[1, 5, 10, 10, 5, 1]` 通り。

- `(5, 2)`：0、1、2 個を選ぶので $$1+5+10=16$$。
- `(5, 1, 3)`：1、2 個だけを選ぶので $$5+10=15$$。
- `(5, 2, 2)`：空区間なので 0。

## 近くの項へ移動する

次の問いが直前の答えで決まるときは、`BinomialPrefix` で累積和を更新できる。

```python
from library_codex.combinatorics.Combination import Comb
from library_codex.combinatorics.BinomialQueries import BinomialPrefix

s = BinomialPrefix(Comb(10))
assert s.get() == 1
assert s.move(5, 2) == 16
assert s.move(5, 1) == 6
assert s.get() == 6
```

- `move(n, m)` は前の位置との差に比例する時間で、$$m$$ 個以下の選び方の総数を返す。
- `get()` は位置を動かさずに直近の答えを返す。初期位置は `(0, 0)`。

## 注意点

- 答えは奇素数 `mod` で割った余り。既定値は 998244353。$$0\le n<\mathrm{mod}$$ が必要。
- 累積和は $$0\le m\le n$$ を指定する。区間和は $$l\le r$$ を指定し、$$0\le k\le n$$ の範囲外の項を 0 とする。

## 仕組み

累積和を $$S(n,m)=\sum_{k=0}^m\binom nk$$ とおく。パスカルの関係式から

$$S(n+1,m)=2S(n,m)-\binom nm$$

となる。一括計算では近い行をまとめ、基準の行で累積和を左から順に計算する。各行の和を $$2^n$$ で割っておくと、行を一つ進めたときの差は $$-\binom nm/2^{n+1}$$ なので、基準の行との差だけを足し引きすればよい。
