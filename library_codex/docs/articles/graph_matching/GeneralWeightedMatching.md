# 一般グラフの最大重みマッチング

## 主な機能

整数重みの無向グラフから、端点を共有しない辺を選んで重みの合計を最大にする。三角形などの奇閉路があってもよい。

- `add_edge(u, v, w)` で辺を 1 本ずつ登録する。1 本あたり O(1)。
- `run()` で各頂点の相手を求める。初回は O(N³)、同じ結果を取り直すときは O(N)。

## 使い方

```python
from library_codex.graph_matching.GeneralWeightedMatching import GeneralWeightedMatching

matching = GeneralWeightedMatching(4)
edges = [(0, 1, 9), (0, 2, 8), (1, 2, 10), (2, 3, 7)]
for u, v, weight in edges:
    matching.add_edge(u, v, weight)
mate = matching.run()
pairs = [(v, u) for v, u in enumerate(mate) if v < u]
assert pairs == [(0, 1), (2, 3)]
```

- `mate = [1, 0, 3, 2]`。頂点 0 の相手は 1、頂点 2 の相手は 3。相手がいない頂点には `-1` が入る。
- `v < u` で各辺を一度だけ取り出す。重み 10 の辺を選ぶとほかに選べないので、重み 9 と 7 の辺を選んだ合計 16 が最大。

## 注意点

- 辺数は最大化しない。完全マッチングが存在しても、全頂点を使うとは限らない。
- 自己ループと重み 0 以下の辺は無視する。多重辺は最大の重みだけを使う。
- すべての辺を登録してから `run()` を呼ぶ。実行後の辺追加には対応しない。
- 辺が少なくても重みは行列で持つため、構築に O(N²) の時間とメモリが必要。
- 最適解が複数あれば、そのうち一つを返す。
