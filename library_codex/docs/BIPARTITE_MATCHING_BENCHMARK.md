# 二部グラフの最大独立集合と最小頂点被覆

[実装](../graph_matching/BipartiteMatching.py) · [使い方](articles/graph_matching/BipartiteMatching.md) · [比較コード](../benchmarks/compare_bipartite_matching.py) · [全測定値・入力とコードのハッシュ](../../verify/library_checker/benchmarks/comparisons/bipartite_matching.json)

## 同じ入力での比較

2026-12-31（日本時間）。Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。変更前は `8da73f739ec10ebaa1d4aac50873e0c573040540`。左右各 100,000 頂点、乱数シード 123101。順序を各回抽選し、新規プロセスで各 5 回、直列実行した。

| 入力 | 操作 | 変更前の中央値 (ms) | 変更後の中央値 (ms) | 最大 RSS (MiB) 前 / 後 |
| --- | --- | ---: | ---: | ---: |
| 一様乱択 20 万辺、重複可 | 最大独立集合 | 952.6 | 628.3 | 120.2 / 115.0 |
| 左右の番号を独立に並べ替えた閉路 20 万辺 | 最大独立集合 | 496.4 | 455.7 | 112.4 / 112.1 |
| すべての左頂点と右の 0 を結ぶ星 10 万辺 | 最大独立集合 | 109.1 | 31.9 | 116.4 / 101.4 |
| 一様乱択と同じ入力で `solve()` 実行済み | 最大独立集合と最小頂点被覆の合計 | 453.0 | 58.7 | 116.0 / 113.7 |

- 上 3 行はマッチングの計算を含む。グラフの構築、最終行の事前の `solve()`、検査は計時外。RSS は準備を含め、検査の直前までの最大値。
- 各回で、独立集合の中に辺がないこと、マッチングの辺が実在して端点を共有しないこと、独立集合の補集合の大きさとマッチングの本数が一致することを検査した。これにより独立集合の最大性も確認できる。
- 初回は逆向きの隣接リストを共有。左の次数がすべて 1 以下なら、そのリストも作らず直接マッチングを求める。星の結果はこの向きに限る。中心を左側に置くとこの分岐には入らない。
- 左側がすべてマッチした閉路は旧版でも再探索が少ない。5 組目は変更前 507 ms、変更後 540 ms と遅く、常に速くなるわけではない。
- 辺を追加するとマッチングの確定状態と交互路の到達結果を破棄する。毎回辺を追加する場合、繰り返し参照による短縮は得られない。到達結果を保持するコストは左右合わせて 1 頂点あたり 1 バイトと配列の管理領域。

## 公式入力での確認

[Library Checker 3fa0e47](https://github.com/yosupo06/library-checker-problems/tree/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/graph) の生成器・正解データ・チェッカーをローカルで使用。オンライン提出、順位の比較はしていない。全ケースでの初回判定の後、各問で遅かった 3 ケースをそれぞれ 5 回計測。こちらは起動・JIT・入出力込み。

| 問題 | 公式ケース | 反復測定で最も遅いケースの中央値 | 最大 RSS |
| --- | ---: | ---: | ---: |
| [最大独立集合](../../verify/library_checker/benchmarks/bipartite_independent_set.json) | [12 / 12](../../verify/library_checker/results/bipartite_independent_set.json) | `random_03` 0.941 秒 | 115.4 MiB |
| [二部マッチング](../../verify/library_checker/benchmarks/bipartitematching.json) | [46 / 46](../../verify/library_checker/results/bipartitematching.json) | `augmented_cycle_01` 1.797 秒 | 107.8 MiB |

## 再現

`official` は上記の公式リポジトリのルート。Git の履歴から変更前の実装を取得する。

```sh
pypy3 library_codex/benchmarks/compare_bipartite_matching.py --output verify/library_checker/benchmarks/comparisons/bipartite_matching.json
pypy3 library_codex/tools/check_library_checker.py test bipartite_independent_set bipartitematching --official "$official"
pypy3 library_codex/benchmarks/official_benchmark.py bipartite_independent_set bipartitematching --official "$official" --repeat 5 --slowest 3
```
