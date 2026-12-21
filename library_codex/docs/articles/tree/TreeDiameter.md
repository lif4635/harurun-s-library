# 木の直径と経路・各頂点からの最遠点・木の中心

## 主な機能

- `tree_farthest(tree)`：各頂点から最も遠い頂点と、そこまでの距離をまとめて求める。
- `tree_diameter(tree)`：木全体で最も遠い 2 頂点を結ぶ経路と長さを返す。長さだけなら `diameter(tree)`。
- `tree_center(tree)`：どの頂点へもなるべく少ない辺数で行ける頂点を求める。
- `tree_metric_center(tree)`：重みを距離とし、辺の途中にも中心を置けるときの半径と位置を求める。

## 使い方

頂点 1 に 0, 2, 3 をつないだ木を考える。0 から最も遠いのは 2 と 3 の両方。距離が同じなら番号が小さい 2 を返す。

```python
from library_codex.tree.TreeDiameter import (
    tree_diameter,
    diameter,
    tree_farthest,
    tree_center,
    tree_metric_center,
)

tree = [[1], [0, 2, 3], [1], [1]]
dist, to = tree_farthest(tree)
assert dist == [2, 1, 2, 2]
assert to == [2, 0, 0, 0]
length, path = tree_diameter(tree)
assert length == diameter(tree) == 2
assert path[1] == 1

weighted = [[(1, 2)], [(0, 2), (2, 4)], [(1, 4)]]
assert tree_center(weighted) == [1]
assert tree_metric_center(weighted) == (3, (1, 2, 1))
```

- `dist[v]` は頂点 `v` からの最大距離、`to[v]` はその距離にある頂点のうち番号が最小のもの。
- `weighted` の中心は辺数で見ると頂点 1。重みで見ると、頂点 1 から 2 へ長さ 1 だけ進んだ地点で、両端までの距離がともに 3 になる。

## 注意点

- 各辺は両方向に入れる。行き先だけを書いた辺の重みは 1。
- 負の重みがあるときも `tree_farthest` は単純パス上の重みの和を比較する。自分自身への長さ 0 の経路も含む。直径と半径を求める関数は非負の重みが前提。
- 頂点数を $$N$$ とすると各関数は $$O(N)$$ 時間、追加領域は $$O(N)$$。
