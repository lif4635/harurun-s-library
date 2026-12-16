# 部分集合の XOR で作れる値を数える・探す

## 主な機能

非負整数の列から好きな要素を選び、XOR を取る。「4 以上で作れる最小値は？」「2 以上 7 未満の値は何種類？」といった問いに、すべての組み合わせを列挙せずに答えられる。何も選ばないときの 0 も含み、同じ値は一度だけ数える。

基底の本数を D とすると、作れる値は `2**D` 種類。整数の演算を定数時間とすると、N 個の値からの構築は `O(ND)`、1 個の追加や境界の検索は `O(D)`。

## 使い方

```python
from library_codex.linear_algebra.XorBasis import XorBasis

a = XorBasis([3, 5, 3])
assert a.contains(6)
assert a.count_less(4) == 2
assert a.lower_bound(4) == 5
assert a.predecessor(4) == 3
assert a.count_less(7) - a.count_less(2) == 3
```

作れる値は昇順に `[0, 3, 5, 6]`。6 は `3 ^ 5` で作れる。

- `count_less(4)` は 4 未満の個数。4 自体は作れないため `rank(4)` は `-1` になる。
- `lower_bound(4)` は 4 以上の最小値。`lower_bound(5)` でも 5 を返す。
- `predecessor(4)` は 4 未満の最大値。`predecessor(5)` でも 3 を返す。
- 半開区間 `[2, 7)` には 3、5、6 の 3 種類が入る。

## 最初に持っている値があるとき

`xor=2` を指定すると、各候補に 2 を XOR した後の集合 `[1, 2, 4, 7]` を検索する。返るのは変換後の値で、元の基底は変わらない。

```python
assert a.count_less(4, xor=2) == 2
assert a.lower_bound(4, xor=2) == 4
assert a.predecessor(4, xor=2) == 2
assert a.lower_bound(8, xor=2) == -1
```

## 2 つの列のどちらからでも作れる値

```python
b = XorBasis([6, 8])
common = a.intersection(b)
assert common.tolist() == [6]
assert len(common) == 1
assert [common.kth_smallest(i) for i in range(2)] == [0, 6]
assert common.rank(6) == 1
```

- `b` で作れる値は `[0, 6, 8, 14]`。共通部分は `[0, 6]`。
- `intersection` は新しい基底を返し、両方の入力を変更しない。基底の本数が D、E のとき `O((D+E)^2)`。
- `len(common)` は基底の本数。`tolist()` は基底だけを昇順に並べたコピーなので、0 は含まない。

## 注意点

- `insert(value)` は作れる値の集合が広がったときだけ `True` を返す。
- 条件を満たす値がない場合、`lower_bound` と `predecessor` は `-1` を返す。
- 検索の境界は負でもよい。`xor` には非負整数を指定する。
- 空の基底からも 0 は作れる。`xor` を指定した検索では、その値だけが候補になる。
- 大きな整数では、ビット幅を B、整数の 1 桁のビット数を w として、各演算に最大 `O(1 + ceil(B/w))` かかる。

## 参考

[qandori/cp-library の XorBasis](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/math/xor_basis.hpp)
