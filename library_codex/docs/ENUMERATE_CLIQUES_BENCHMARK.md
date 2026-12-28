# クリーク列挙の候補集合と重みの積

[比較器](../benchmarks/compare_enumerate_cliques.py)・[各回の時間、RSS、入力と実装のハッシュ](../../verify/library_checker/benchmarks/comparisons/enumerate-cliques.json)。旧版は [40754c4](https://github.com/lif4635/harurun-s-library/blob/40754c4aa6aee4021c8e2ba416813c73460a414b/library_codex/graph_enumeration/EnumerateCliques.py)。各行の時間は5回の中央値、RSS は5回のピークの最大値で、入力と処理系を含む。

## 関数の比較

旧版は全頂点の隣接先と各クリークを整数で表し、毎回ビットを取り出して頂点リストに戻す。新版は探索中の頂点列を保持し、63頂点までは整数、64頂点からは番号の大きい隣接先の集合で候補を絞る。頂点番号が大きくても、辺の少ないグラフで長い整数を頂点ごとに保持しなくてよい。

| 入力 | 頂点数 | 辺数 | 列挙数 | 旧 ms | 新 ms | 旧 KiB | 新 KiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| パス | 12000 | 11999 | 23999 | 94.14 | 35.98 | 85004 | 79276 |
| 星（中心0） | 12000 | 11999 | 23999 | 107.21 | 29.37 | 87108 | 77176 |
| 星（中心6000） | 12000 | 11999 | 23999 | 126.03 | 43.29 | 92996 | 78020 |
| ランダム | 12000 | 24000 | 36014 | 226.99 | 85.01 | 92712 | 80508 |
| 6頂点の完全グラフを連結 | 3001 | 9000 | 37201 | 106.06 | 73.32 | 76036 | 76332 |
| 完全グラフ | 16 | 120 | 65535 | 49.77 | 28.65 | 75104 | 75228 |
| 完全二部グラフ | 300 | 22500 | 22800 | 44.68 | 17.20 | 75488 | 75444 |

- パスは連番。ランダムは自己ループと重複辺を除いて隣接順をシャッフル。6頂点の完全グラフは600個を一列に並べ隣同士で1頂点を共有。二部グラフは前半150頂点と後半150頂点。
- 同じプロセス内で入力生成後に計測を開始。隣接先の前処理、JIT、各リストの長さと頂点番号の和を順番に集計するコールバックを含む。起動と入力生成は除く。入力ハッシュ・件数・集計値の一致を確認。小規模の正しさは[全探索テスト](../verify/graph_enumeration/test_enumerate_cliques.py)でも比較した。
- 完全グラフの連結と16頂点の完全グラフでは最大 RSS がそれぞれ296、124 KiB 増えた。番号順に探索するため、小さい番号に高次数頂点が集中すると候補集合が大きくなる。完全グラフで列挙数が指数的に増える点は変わらない。

## Library Checker

[公式入力での比較](../../verify/library_checker/benchmarks/comparisons/cliques-official.json)。提出コード全体を起動し、入出力を含めて測った。旧版は各クリークの重みの積を先頭から計算。新版は長さ別に直近の積を残し、末尾の1頂点だけを掛ける。関数と問題側の処理を合わせた差であり、個別の効果は切り分けていない。

| 入力 | 旧 ms | 新 ms | 旧 KiB | 新 KiB |
|---|---:|---:|---:|---:|
| max_complete_00 | 131.97 | 129.99 | 61068 | 61068 |
| large_sparse_00 | 117.04 | 111.15 | 61040 | 61132 |
| star_00 | 87.68 | 98.27 | 59808 | 59824 |
| example_00 | 99.32 | 107.65 | 59816 | 59776 |

[公式の制約](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/graph/enumerate_cliques/info.toml)は頂点・辺ともに100以下。星と入力例では起動込みの中央値が約11、8 ms 増えた。全ケースでの短縮は確認していない。[全23件](../../verify/library_checker/results/enumerate_cliques.json)をローカルで通過し、別に[時間のかかった3件](../../verify/library_checker/benchmarks/enumerate_cliques.json)を各5回測定。オンライン提出や上位提出との比較は行っていない。

## 再実行

2026-12-29（日本時間）、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。新旧の実行順を入れ替え、各回別プロセスで直列に測定。公式問題は 1814c4e。公式比較には 40754c4 の `verify/library_checker/solutions/enumerate_cliques.py` を `before.py`、比較 JSON の `snapshot` を `snapshot.json` として用意する。

```sh
pypy3 library_codex/benchmarks/compare_enumerate_cliques.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/enumerate-cliques.json
pypy3 library_codex/benchmarks/official_comparison.py --snapshot snapshot.json --problem /home/harurun/.cache/harurun-library-checker/problems/graph/enumerate_cliques --cases max_complete_00 large_sparse_00 star_00 example_00 --repeat 5 --variant before=before.py --variant after=verify/library_checker/solutions/enumerate_cliques.py --output verify/library_checker/benchmarks/comparisons/cliques-official.json
pypy3 library_codex/tools/check_library_checker.py test enumerate_cliques --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py enumerate_cliques --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```
