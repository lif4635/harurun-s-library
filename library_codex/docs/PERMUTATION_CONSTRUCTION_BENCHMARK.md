# 条件を指定する順列構築

[実装](../combinatorics/PermutationConstruction.py)・[比較器](../benchmarks/compare_permutation_construction.py)・[各回の時間、RSS、入出力情報、ソースのハッシュ](../../verify/library_checker/benchmarks/comparisons/permutation-construction.json)。

長さ30万で同じ条件を与え、辞書順最小の順列を作る2通りの線形時間の方法を比較した。時間は5回の中央値、RSS は各プロセスのピークの最大値。既存関数の変更前後や他言語との比較ではない。

| 条件 | 引数（長さを除く） | 左から走査 ms | 採用版 ms | 走査 KiB | 採用版 KiB |
|---|---|---:|---:|---:|---:|
| 2個ずつ反転 | 150000, 2 | 14.27 | 3.29 | 89612 | 76988 |
| 最大600個 | 501, 600 | 9.97 | 3.30 | 94220 | 76932 |
| ほぼ全体を反転 | 2, 299999 | 1.67 | 2.66 | 76912 | 76908 |
| 末尾の2個だけ反転 | 299999, 2 | 16.66 | 1.63 | 92392 | 76984 |
| 転倒数1 | 1 | 17.31 | 2.76 | 96608 | 79300 |
| 最大転倒数の3分の1 | 14999950000 | 6.67 | 3.84 | 86960 | 80864 |
| 最大転倒数より1少ない | 44999849999 | 1.81 | 1.76 | 76904 | 77136 |

- LIS・LDS 指定：左から各区間の最小幅を求めて `extend` する方法と、昇順のリストの末尾から必要な区間だけ反転する方法を比較。2区間しかない場合は長い `range` を一度に追加する前者が約1 ms 速い。区間の多い場合の時間とメモリを優先して後者を採用した。
- 転倒数指定：左から1個ずつ末尾の容量を調べる方法と、整数平方根で先頭の昇順部分の長さを決める方法を比較。後者では浮動小数点を使わずに境界を決定できる。最大値に近い条件では時間差が小さく、最大 RSS は232 KiB 増えた。
- 各回の出力全体のハッシュを照合した。[専用テスト](../verify/combinatorics/test_permutation_construction.py)では長さ0～8の全順列から条件ごとの辞書順最小を独立に求め、解がない場合も検査した。

## 再実行

2026-12-29（日本時間）、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。実行順を入れ替え、各回新しいプロセスで直列に測定した。時間は JIT を含む関数呼び出しのみ。最大 RSS は処理系を含め、出力のハッシュ計算前に取得した。オンライン提出はしていない。

```sh
pypy3 -m pytest -q library_codex/verify/combinatorics/test_permutation_construction.py
pypy3 library_codex/benchmarks/compare_permutation_construction.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/permutation-construction.json
```
