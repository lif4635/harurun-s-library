# 辺を連続した配列に格納する CSR グラフ

## 主な機能

辺列からグラフを $$O(V+E)$$ で作る。同じグラフで何度も探索する場合は、最初に 1 回だけ構築して使い回せる。

- `CSRGraph`：頂点ごとの行き先・重み・元の辺番号を取り出す。
- `topological_sort_csr`：すべての辺の始点が終点より前に来る順序を求める。
- `bfs_csr`、`zero_one_bfs_csr`、`dijkstra_csr`：始点からの距離と経路を求める。
- `CSRSCC`：有向グラフで互いに行き来できる頂点をまとめる。
- `CSRLowLink`：無向グラフで橋と関節点を求める。

## 使い方

```python
from library_codex.graph.CSRGraph import CSRGraph, topological_sort_csr, dijkstra_csr

g = CSRGraph(3, [(0, 2, 7), (0, 1, 2), (1, 2, 3)])
assert list(g.neighbors(0)) == [(2, 7, 0), (1, 2, 1)]
assert topological_sort_csr(g, check_unique=True) == ([0, 1, 2], True)
dist, prev = dijkstra_csr(g)
assert dist == [0, 2, 5]
assert prev == [-1, 0, 1]
```

- `g.neighbors(u)`：頂点 `u` から出る辺を `(行き先, 重み, 辺番号)` の順で返す。辺列で重みを省くと 1。
- `dist[v]`：頂点 `v` までの最短距離。例では 0 から 2 へ直接進むより、1 を経由すると短い。
- `prev[v]`：最短経路上で `v` の直前にある頂点。始点と未発見の頂点では -1。

## 目的地で探索を打ち切る

```python
from library_codex.graph.CSRGraph import CSRGraph, dijkstra_csr

g = CSRGraph(4, [(0, 1, 1), (0, 2, 9), (1, 2, 1), (2, 3, 1)])
dist, prev = dijkstra_csr(g, goal=1)
assert dist == [0, 1, 9, float("inf")]
assert prev == [-1, 0, 0, -1]
assert dijkstra_csr(g)[0] == [0, 1, 2, 3]
```

- `goal=1` では頂点 1 の距離が確定したところで止まる。頂点 2 の 9 は暫定値で、頂点 3 はまだ見つかっていない。
- 全頂点の最短距離が必要なら `goal` を省く。到達できない頂点の距離は `inf`。
- 既定では探索前にすべての辺を検査する。同じグラフで非負と確認済みなら、`check_nonnegative=False` でこの検査を省ける。

## 隣接リストと無向辺

```python
from library_codex.graph.CSRGraph import CSRGraph, CSRLowLink

g = CSRGraph.from_adjacency([[1, 1], [0, 0, 2], [1]], directed=False)
assert g.m == 3
assert CSRLowLink(g).bridges == [(1, 2)]
```

- `CSRGraph(n, edges, directed=False)` の辺列には無向辺を 1 本につき 1 回だけ書く。
- `from_adjacency` では逆向きの辺も同じ重みで同じ本数だけ書く。自己辺は 2 回書く。
- 上の例では 0 と 1 の間に辺が 2 本ある。片方を取り除いてもつながっているので、橋は 1 と 2 の間だけ。
