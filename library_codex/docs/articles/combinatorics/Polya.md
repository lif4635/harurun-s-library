# 回転や裏返しで一致する塗り方をまとめて数える

## 主な機能

- `necklace(n, colors)` は、輪に並ぶ玉を塗るとき、回して一致する塗り方を1通りと数える。裏返しも許すなら `flip=True` を指定する。玉ごとの置換を作らず、約数を使って計算する。
- `Polya(group)` は、どの位置を入れ替えてよいかを自分で指定する。例えば、一直線に並ぶ玉の左右反転だけを許す場合に使う。色数を変えて繰り返し数えられる。

## 使い方

玉3個を3色で塗る。各色は何回使ってもよく、使わない色があってもよい。

```python
from library_codex.combinatorics.Polya import Polya, necklace

assert necklace(3, 3) == 11
assert necklace(3, 3, flip=True) == 10
assert necklace(3, 3, flip=True, mod=6) == 4

row = Polya([[0, 1, 2], [2, 1, 0]])
assert row.count(3) == 18
assert row.count(2) == 6
```

- 輪では、赤青緑と青緑赤は回して一致する。赤緑青は裏返しを許したときだけ同じになる。
- 直線では、何もしない置換と左右反転の2通りを渡す。3色で塗ると全部で27通りあり、左右の色が同じ9通りは反転しても変わらない。残る18通りを2つずつまとめるので、答えは `9 + 18 // 2 = 18`。

## 色に重みを付ける

直線の玉を白と黒で塗る。黒い玉1個ごとに重みを2倍にして、異なる塗り方の重みの合計を求める。

```python
from library_codex.combinatorics.Polya import Polya

row = Polya([[0, 1, 2], [2, 1, 0]])
assert row.cycle_index([3, 5, 9]) == 21
assert row.items() == [(((1, 3),), 1), (((1, 1), (2, 1)), 1)]
```

- `weights[i-1]` は、長さ i のサイクル全体を同じ色に塗るときの重みの和。白なら1、黒なら `2**i` なので、長さ1、2、3に対して `[3, 5, 9]` を渡す。
- `items()` は巡回型とその出現回数を初出順に返す。何もしない置換は長さ1が3個、左右反転は長さ1が1個と長さ2が1個。
- 置換ごとにサイクルの重みを掛け、平均を取る。この例では `(3**3 + 3 * 5) // 2 = 21`。任意の重みで平均が整数にならない場合は `Fraction` が返る。

## 注意点

- `group` には生成元だけでなく、何もしない置換を含めて群の全要素を1回ずつ渡す。置換 `p` の `p[i]` は位置 i の移動先。各列が置換かどうかは検査するが、全体が群をなすかは検査しない。
- `necklace` の玉は1個以上。色数は0以上の整数。`mod` を指定しないときは個数をそのまま返す。大きな答えの余りだけが必要なら `mod` に正の整数を指定する。群の大きさと互いに素でなくてもよい。
- `necklace` は試し割りを使い、約数の個数を D として `O(√n + D log(n+1))`。一般の置換群は位置数 N、置換数 G に対し `Polya` の構築が期待 `O(G(N+1))`。大きな整数の演算コストは別途かかる。

## 参考

[qandori/cp-library の PolyaEnumeration](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/math/polya.hpp)・[Burnside の補題](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/math/burnside.hpp)
