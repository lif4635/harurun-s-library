# 凸多角形の内外判定・極点・接線・最小幅

## 主な機能

凸多角形の頂点を周に沿って与える。頂点数を $$N$$ とすると、構築と最小幅の計算はそれぞれ `O(N)`。点や方向を指定する検索は `O(log(N+2))`。

- `location(p)` — 点 $$p$$ が内部なら 1、境界上なら 0、外部なら -1。
- `support((a, b))` — $$ax+by$$ を最大にする頂点 $$(x,y)$$ を返す。
- `tangents(p)` — 外部の点 $$p$$ から引ける 2 本の接線の接点を返す。
- `min_width()` — 多角形を平行な 2 直線で挟むとき、間隔をどこまで狭くできるかを求める。

## 使い方

```python
from library_codex.geometry.ConvexPolygon import ConvexPolygon

poly = ConvexPolygon([(0, 0), (1, 0), (4, 0), (4, 3), (0, 3)])
assert poly.location((3, 0)) == 0
assert not poly.contains((3, 0), boundary=False)
x, y = poly.support((2, -1))
assert (x, y) == (4, 0)
assert 2*x - y == 8
```

底辺の途中に `(1, 0)` があっても、`(3, 0)` は同じ底辺の上にある。

### 右側の点から引いた接線

```python
p = (6, 1)
a, b = poly.tangents(p)
assert a == (4, 0)
assert b == (4, 3)
assert poly.tangents((2, 1)) is None
```

- `a` は、点 `p` から `a` に向かうと多角形が右側にある接点。
- `b` は、点 `p` から `b` に向かうと多角形が左側にある接点。

### 直角三角形の最小幅

底辺 4、高さ 3 の直角三角形では、斜辺に平行な 2 直線で挟むと最も狭い。斜辺の長さは 5、面積は 6 なので、幅は $$2 \times 6 / 5 = 2.4$$ になる。

```python
from fractions import Fraction

tri = ConvexPolygon([(0, 0), (4, 0), (0, 3)])
assert tri.min_width() == 2.4
assert tri.min_width2() == Fraction(144, 25)
```

- `min_width()` は小数を返す。整数座標で幅が 3 以下かを正確に判定するなら `tri.min_width2() <= 9` と書ける。
- 空・1 点・線分の幅は 0。点が一直線上に並ぶ場合は、先に `convex_hull(points)` で両端だけを残す。

## 注意点

- `support` の最大値が同じ頂点が複数あるときは、座標の辞書順で最小の頂点を返す。頂点がなければ `None`。
- `tangents` は点が内部・境界上にあるとき、または頂点がないときは `None`。接線が辺と重なる場合は手前の端点を返す。
- 1 点だけの入力や線分も扱える。外から見て接点が 1 つなら、同じ点を 2 回返す。
- 点の集合が周回順でない場合は、先に `convex_hull(points)` で凸包を作る。浮動小数点座標では、ほぼ平行な辺の判定などに丸め誤差が生じる。

## 仕組み

辺の途中の点を除いた頂点列を反時計回りにたどる。外部の点が辺の進行方向の右側にある辺は、周上で連続する。その区間の両端が接点になる。大きな多角形では、この区間に含まれる辺と含まれない辺を 1 本ずつ求め、そこから両端を二分探索する。
