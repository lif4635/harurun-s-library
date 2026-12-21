# 各頂点からの最遠点と距離

[使い方](articles/tree/TreeDiameter.md) · [測定スクリプト](../benchmarks/compare_tree_farthest.py) · [実装・全測定値](../../verify/library_checker/benchmarks/comparisons/tree-farthest.json)

[全方位木 DP（e35bfae）](https://github.com/lif4635/harurun-s-library/blob/e35bfae213dc21705f947494b7ffbf0a8ca4d86a/library_codex/tree/Rerooting.py) で組 `(距離, -頂点番号)`を比較する方法と、`tree_farthest` で距離と頂点番号を直接比較する方法を測った。どちらも各始点自身を含めて、最大距離とそれを達成する最小の頂点番号を返す。

| 木の形・重み | 全方位木 DP ms / MiB | tree_farthest ms / MiB | 時間比（全方位木 DP ÷ tree_farthest） |
| --- | ---: | ---: | ---: |
| ランダム木（64 頂点） | 0.984 / 72.9 | 0.207 / 72.8 | 4.75 |
| 一本道 | 181.851 / 125.7 | 23.182 / 92.4 | 7.84 |
| 星 | 156.587 / 125.3 | 17.648 / 92.2 | 8.87 |
| 重みがすべて 0 | 411.574 / 131.7 | 60.572 / 96.5 | 6.79 |
| 重みが 0 以上 50 以下 | 409.753 / 135.2 | 67.369 / 96.5 | 6.08 |
| 重みが −50 以上 50 以下 | 412.529 / 135.1 | 65.566 / 97.2 | 6.29 |

- 先頭以外は 10 万頂点。一本道と星は重みなし。ランダム木は各頂点をそれより小さい番号の頂点から一様に選んだ親につなぐ。64 頂点の重みは 0 以上 50 以下。乱数の種は 122102。
- 2026-12-21（日本時間）、Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。各条件で実行順を混ぜ、毎回別プロセスで 5 回ずつ直列に測定した中央値。時間は JIT と 2 本の配列への変換を含み、起動・入力生成・照合を除く。メモリは入力生成を含む処理直後までのピーク RSS。全試行で入力と出力のハッシュが一致した。
- 各子の部分木から最大の候補を一つずつ受け取り、上位 2 件を残す。子へ答えを渡すときに最遠点がその子の部分木にあれば、次点を使う。親側が次点に入る場合も更新する。両実装とも $$O(N)$$ 時間・空間だが、専用版は有向辺ごとの辞書や累積結果を作らない。
- 測定した 6 条件で専用版が遅いケースはなかった。64 頂点では差が 1 ms 未満で、メモリ差も小さい。辺の向きごとの結果や独自の集約が必要なら `Rerooting` を使う。非負の木で直径の長さだけを求める場合との比較はしていない。

## 再測定

リポジトリ直下で実行する。実装の版を指定する場合は `--revision` にコミットを渡す。

```sh
pypy3 library_codex/benchmarks/compare_tree_farthest.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/tree-farthest.json
pypy3 -m pytest -q library_codex/verify/tree/test_tree_diameter.py library_codex/verify/tree/test_tree_algorithms.py library_codex/verify/graph/test_graph_api_expansion.py library_codex/verify/tree/test_tree_isomorphism.py
```
