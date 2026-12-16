# 頂点の区間どうしを結ぶ最短路

## 主な機能

「駅 2、3 のどちらからでも、駅 4、5、6 の好きな駅へ料金 5 で移動できる」のような条件を、区間どうしの有向辺として追加できます。各駅の組に辺を張る必要はありません。

元の頂点数を N とすると、構築は `O(N)`。点から点への辺は `O(1)`、片側または両側が区間の辺は `O(log N)` で追加できます。最短路は `g.graph` を通常の重み付き隣接リストとして探索します。

## 使い方

駅 0 から駅 1、2 へは料金 2。駅 6 まで行くには、駅 2 で乗り換えます。

```python
from library_codex.graph.RangeEdgeGraph import RangeEdgeGraph
from library_codex.graph.RestorePath import restore_path
from library_codex.shortest_path.Dijkstra import dijkstra

g = RangeEdgeGraph(7)
g.add_point_to_range(0, 1, 3, 2)
g.add_range_to_range(2, 4, 4, 7, 5)

dist, prev = dijkstra(g.graph, 0)
assert dist[:g.n] == [0, 2, 2, float("inf"), 7, 7, 7]
path = restore_path(prev, 6, 0)
assert g.original_path(path) == [0, 2, 6]
```

- `dist[:g.n]`: 元の駅番号順の最短距離。駅 3 には到達できません。
- `path`: 補助頂点を含む経路。始点を指定して復元すると、到達できない場合は空リストです。
- `g.original_path(path)`: 実際に通った駅だけを順番に並べたリスト。区間内の駅をすべて経由するわけではありません。

## 仕組み

始点側には子から親へ登る木、終点側には親から子へ降りる木を置き、元の頂点を両方の木の葉として共有します。木の辺の費用は 0 です。

区間をそれぞれ木の節点に分け、始点側から終点側へ移るときだけ費用を払います。両側とも複数の節点に分かれるときは、中継頂点を 1 個挟むので、追加する辺数は両側の節点数の和で済みます。

## 注意点

- 区間はすべて半開区間 `[left, right)` です。空区間には辺を追加しません。
- 辺は一方通行です。逆にも移動できる場合は、始点と終点を入れ替えてもう一度追加します。
- `len(g)` は補助頂点を含む頂点数です。元の頂点数には `g.n` を使います。
- Dijkstra 法を使う場合、追加する辺の重みは非負にしてください。

## 参考

[qandori/cp-library の RangeEdgeGraph](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/graph/range_edge_graph.hpp)
