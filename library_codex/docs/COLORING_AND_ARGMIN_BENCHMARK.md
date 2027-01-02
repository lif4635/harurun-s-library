# 彩色数の探索と一次式加算後の最小位置

2027-01-01（日本時間）。Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。基準は `040642e5021f4f328c7e17f6f9400417b3e4868c`。彩色数は入力を固定し、新旧を交互に各 5 回、毎回新しいプロセスで直列実行した。関数比較は起動と入力生成・検算を除き JIT 込み。最大 RSS は準備を含むプロセス全体の値。実行中のほかのアプリの負荷は固定していない。

## 彩色数

[比較コード](https://github.com/lif4635/harurun-s-library/blob/0a575c66474d492b22272fa171d8552ae6e33831/library_codex/benchmarks/compare_chromatic_number.py) · [各試行の値とハッシュ](../../verify/library_checker/benchmarks/comparisons/chromatic-number.json) · [専用テスト](../verify/graph_enumeration/test_chromatic_number.py)

関節点で分ける変更は[別の比較](CHROMATIC_BLOCKS_BENCHMARK.md)に記録した。下記の再実行には、変更前の [`0a575c6`](https://github.com/lif4635/harurun-s-library/tree/0a575c66474d492b22272fa171d8552ae6e33831) を使う。

`chromatic_number(graph, exact=True)` の中央値。乱数の種は 123101。上の 4 行は各 20 頂点の固定した 1 グラフ、最後の行は 8 頂点の別々の 1,000 グラフ。全試行の出力を、頂点を次数順に独立集合へ分ける別実装で検算した。

| 入力 | 基準 (ms) | 採用版 (ms) | 最大 RSS (MiB) 基準 / 採用版 |
| --- | ---: | ---: | ---: |
| 20 頂点、辺確率 0.5 | 49.919 | 0.526 | 82.320 / 73.527 |
| 20 頂点、辺確率 0.8 | 51.176 | 0.305 | 81.707 / 73.578 |
| 完全グラフを 1 頂点ずつ共有して連結 | 61.273 | 0.221 | 81.688 / 73.500 |
| 長さ 5 の閉路 4 個の結合 | 56.914 | 0.305 | 81.641 / 73.500 |
| 8 頂点、辺確率 0.5、1,000 回合計 | 45.505 | 51.625 | 75.492 / 74.996 |

20 頂点では全部分集合の表を作らずに解けた。これらは関数単体の時間で、プロセス起動を含む提出コードや、任意の 20 頂点のグラフで同じ速度になるとは限らない。

小さいグラフをすべて探索する案は、8 頂点の 1,000 回で予備測定の中央値が約 52 ms から約 69 ms に伸びた。8 頂点以下で色数だけを求める場合は従来の厳密な部分集合 DP に戻したが、上の比較でも旧版より約 6 ms 遅い。9～22 頂点で色数だけなら、一つの部分問題で 4,096 回目の色の割当を試す前に全体の部分集合 DP に切り替える。この回数は性能上の目安で、最適性の保証とは無関係。

`minimum_vertex_coloring` はこの打ち切りを使わない。色番号そのものは一意でないため、全辺の両端の色が異なること、使用色が 0 から連続し、個数が単純解に一致することを確認した。

## 一次式を加えた後の最小位置

[比較コード](https://github.com/lif4635/harurun-s-library/blob/c32495a4195d9b17e3e840c38ba33792bddf0f68/library_codex/benchmarks/compare_range_argmin.py) · [専用テスト](../verify/segment_tree/test_range_linear_add_range_min.py)

長さ 32,768、乱数の種は 10127。区間加算を 1 回、問い合わせを 4 回の順で 1,000 組実行する。最初の 250 組は同じ値を二つずつ並べて偶数の境界で区切り、定数を足す。残りは任意の半開区間で正負の傾きを使う。

- 値の取得は新旧の `query` を比較する。
- 位置の取得は旧 `query` と二分探索の組み合わせに対し、新しい `argmin` は最小値と添字を対で比較する。最悪計算量はそれぞれ $$O(\log^3 N)$$ と $$O(\log^2 N)$$。同値では元の列の最も左の添字を選ぶ。
- すべての問い合わせを、配列に直接加算して区間の最小値と最初の出現位置を探した結果と照合する。

新旧を交互に各 5 回実行し、構築・更新込みの時間と 4,000 回の照会部分の合計を分けた。時間は中央値。[各試行の値とハッシュ](../../verify/library_checker/benchmarks/comparisons/range-argmin.json)。

| 操作 | 全体 (ms) | 照会 (ms) | 最大 RSS (MiB) |
| --- | ---: | ---: | ---: |
| 旧 query | 287.1 | 74.6 | 84.0 |
| 新 query | 307.9 | 83.2 | 83.9 |
| 旧 query の二分探索 | 404.5 | 205.1 | 86.3 |
| argmin | 279.6 | 79.4 | 85.1 |

位置を求める場合は照会時間が約 61% 短くなった。一方、値だけを取る場合は全体で約 7% 長くなった。後者の原因を JIT や負荷の揺れと切り分ける測定はしていない。

## 公式ケース

[彩色数 28 件](https://github.com/lif4635/harurun-s-library/blob/c32495a4195d9b17e3e840c38ba33792bddf0f68/verify/library_checker/results/chromatic_number.json)と[区間最小値 29 件](https://github.com/lif4635/harurun-s-library/blob/c32495a4195d9b17e3e840c38ba33792bddf0f68/verify/library_checker/results/range_linear_add_range_min.json)は、Library Checker `3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8` の生成器と公式チェッカーを使い、PyPy の単独提出コードで全件ローカル通過。オンライン提出はしていない。

- 彩色数では、マッチングとパスの追加ケースも通った。全件を 1 回ずつ走らせた際の最大は `clique_cycle_00` の 0.211 秒。
- 区間最小値では、加算の傾きを反転させる `kinetic_segtree_killer_00` が 4.629 秒、最大は更新の多い `almost_t0_02` の 8.708 秒。どちらも初回の値であり、新旧の比較ではない。
- 公式問題は色の割当や最小位置を要求しないため、これらの返り値は専用テストで検査した。

全件検証で遅かった各 3 ケースを 5 回ずつ実行し、全 30 回を公式チェッカーで検算した。プロセス起動・入出力・JIT 込み。[彩色数](https://github.com/lif4635/harurun-s-library/blob/c32495a4195d9b17e3e840c38ba33792bddf0f68/verify/library_checker/benchmarks/chromatic_number.json) · [区間最小値](https://github.com/lif4635/harurun-s-library/blob/c32495a4195d9b17e3e840c38ba33792bddf0f68/verify/library_checker/benchmarks/range_linear_add_range_min.json)。

| 入力 | 中央値 (秒) | 最大 RSS (MiB) |
| --- | ---: | ---: |
| `clique_cycle_00` | 0.180 | 68.3 |
| `example_00` | 0.093 | 58.4 |
| `random_07` | 0.090 | 58.4 |
| `almost_t0_02` | 5.857 | 88.6 |
| `almost_t0_01` | 5.859 | 88.2 |
| `almost_t0_00` | 5.944 | 88.3 |

## 再実行

当時の実装・比較コードは [`c32495a`](https://github.com/lif4635/harurun-s-library/blob/c32495a4195d9b17e3e840c38ba33792bddf0f68/library_codex/segment_tree/RangeLinearAddRangeMin.py) を使う。現行の比較は[一次式加算後の最小値と最小位置](RANGE_LINEAR_MIN_BENCHMARK.md)を参照。Linux の PyPy と上記の公式リポジトリを用意し、`$OFFICIAL` にそのルートを指定する。ライブラリのルートから順番に実行する。

```sh
pypy3 -m pytest -q library_codex/verify/graph_enumeration/test_chromatic_number.py library_codex/verify/segment_tree/test_range_linear_add_range_min.py
pypy3 library_codex/benchmarks/compare_chromatic_number.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/chromatic-number.json
pypy3 library_codex/benchmarks/compare_range_argmin.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/range-argmin.json
pypy3 library_codex/tools/check_library_checker.py test chromatic_number range_linear_add_range_min --official "$OFFICIAL"
pypy3 library_codex/benchmarks/official_benchmark.py chromatic_number range_linear_add_range_min --official "$OFFICIAL" --repeat 5 --slowest 3
```
