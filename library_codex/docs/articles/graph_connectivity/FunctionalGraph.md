# 行き先が一つのグラフでの移動と合流

## 主な機能

各頂点 $$v$$ から $$\mathrm{to}[v]$$ へ辺が 1 本ずつ出ている。どの頂点から出発しても、しばらく進むと閉路を周回する。前計算は時間・空間ともに $$O(N)$$。

- `move(v, k)`：$$k$$ 歩後の頂点。閉路に着く前は $$O(\log N)$$、着いた後は $$O(1)$$。
- `dist(u, v)`：$$u$$ から $$v$$ へ行く最小歩数。行けなければ −1。$$O(1)$$。
- `meeting_vertex(u, v)`：同時に出発して毎秒 1 歩ずつ進み、初めて同じ頂点にいる時刻と頂点。$$O(\log N)$$。

## 使い方

```python
from library_codex.graph_connectivity.FunctionalGraph import FunctionalGraph

g = FunctionalGraph([1, 2, 0, 0, 3, 3, 1])
assert g.get_cycle(4) == [0, 1, 2]
assert g.move(4, 3) == 1
assert g.dist(4, 1) == 3
assert g.dist(1, 4) == -1
assert g.meeting_vertex(4, 5) == (1, 3)
assert g.meeting_vertex(4, 3) is None
```

4 と 5 は 1 歩でどちらも 3 に着く。4 と 3 は同じ道を 1 歩ずれて進み、長さ 3 の閉路に入っても追いつかない。

## 閉路に流れ込む木

閉路の辺を除くと、閉路上の各頂点を根とする木が残る。残った辺は子から親に向く。

```python
assert g.root(4) == 0
assert g.lca(4, 3) == 3
assert g.lca(4, 6) == -1
left, right = g.subtree(3)
assert sorted(g.vertex_at(i) for i in range(left, right)) == [3, 4, 5]
```

- `lca` は同時に到着する必要がない。最初に入る閉路の頂点が異なれば、同じ閉路でも −1。
- `subtree(v)` は $$v$$ 自身と、閉路の辺を使わずに $$v$$ へ行ける頂点の半開区間 $$[l,r)$$。頂点番号ではなく、木を行きがけ順に並べたときの位置を返す。
- `vertex_at(l)` は $$v$$。区間の長さ $$r-l$$ が部分木の頂点数になる。
