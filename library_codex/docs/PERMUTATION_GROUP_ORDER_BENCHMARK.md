# 置換群の位数と代表元の表

[実装](../algorithm/PermutationGroup.py) · [使用例](articles/algorithm/PermutationGroup.md) · [全列挙との照合](../verify/algorithm/test_permutation_group.py)

## 位数だけを求める場合

2026-12-31（日本時間）。Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。旧版 `f5d697185510449a7f41ffe597dcd49845099ea8` で `simplify_permutation_subgroup(n, permutations, False)` の第 1 行以降の長さを掛けた場合と、新版の `permutation_group_order(n, permutations)` を比較。

入力を固定し、各回別プロセスで新旧の順序を交互に入れ替え、直列で 5 回ずつ実行した。時間は JIT 込み、入力の生成・起動・答えの照合は除外。RSS は準備を含むプロセスのピーク。各回の答えを既知の位数と照合した。[比較コード](../benchmarks/compare_permutation_group_order.py)・[全測定値とハッシュ](../../verify/library_checker/benchmarks/comparisons/permutation_group_order.json)。

| 入力 | 旧版の中央値 (ms) | 新版の中央値 (ms) | 最大 RSS (MiB) 旧 / 新 |
| --- | ---: | ---: | ---: |
| 3 点の対称群、500 回の合計 | 61.98 | 21.28 | 74.2 / 73.9 |
| 50 点の巡回置換 1 個 | 9.64 | 0.13 | 73.7 / 73.5 |
| 50 点の対称群、巡回置換と互換 | 349.73 | 4.65 | 83.6 / 73.5 |
| 40 点の交代群、3 点と 39 点の巡回置換 | 150.54 | 5.41 | 78.4 / 73.5 |
| 25 点ずつの 2 ブロックに同じ置換を適用 | 51.75 | 24.60 | 74.7 / 73.6 |
| 50 点、独立な互換 25 個 | 20.12 | 7.78 | 74.1 / 73.8 |
| 50 点、独立な互換 5 個を各 20 回入力 | 10.74 | 1.82 | 73.8 / 74.1 |

7 条件で中央値は短縮した。互換を繰り返し入力した場合は最大 RSS が約 0.3 MiB 増えた。巡回群などの短時間の値はプロセス全体の所要時間を示さない。対称群・交代群の打ち切りは点の番号付けや生成元の選び方に依存し、同じ位数でも使えない場合がある。

## 代表元をすべて求める場合

同じ新旧ソースで `simplify_permutation_subgroup` を比較。こちらはリストの生成を含み、各 3 回の中央値。`small` は 500 回の合計。[入力の定義](../benchmarks/compare_permutation_group.py)・[全測定値](../../verify/library_checker/benchmarks/comparisons/permutation_group_levels.json)。

| 入力 | 旧版 (ms) | 新版 (ms) | ピーク RSS の中央値 (MiB) 旧 / 新 |
| --- | ---: | ---: | ---: |
| `small` | 79.58 | 59.34 | 75.3 / 74.5 |
| `symmetric` | 135.77 | 26.37 | 77.1 / 73.8 |
| `repeated_cycle` | 68.13 | 60.29 | 86.6 / 86.3 |
| `disjoint64` | 25.12 | 8.66 | 73.9 / 72.9 |
| `prefix32_fixed128` | 83.60 | 28.04 | 76.6 / 74.0 |
| `cyclic128` | 19.08 | 4.39 | 74.0 / 73.3 |
| `many_identity` | 142.54 | 133.95 | 107.7 / 107.4 |

`symmetric` と `prefix32_fixed128` で表そのもののハッシュは変わった。各段の移り先が一致し、各代表元が固定条件を満たして対象の群に属すること、位数が正しいことを検査する。同じソースでの出力は引き続きハッシュで一致を確認する。

## 計算の省略条件

各置換を、それが動かす最大の点の行に入れる。同じ行で移り先も同じなら既存の逆置換を左から掛け、その点も固定する。各行には移り先ごとに高々一つを残す。

点 $$i$$ の軌道上で $$i$$ を $$u$$ に移す代表元を $$r_u$$ とする。各生成元 $$p$$ について $$r_{p(u)}^{-1} p r_u$$ を下の行に入れると、点 $$i$$ を固定する部分群が得られる。$$u=i$$ かつ $$p(i)=i$$ の場合は $$p$$ 自身であり、すでに下の行にあるので入れ直さない。

位数だけなら次の条件で残りの計算を省ける。

- 残る生成元が一つなら、そのサイクル長の最小公倍数。
- 第 1 行から第 $$i$$ 行まで空きがなければ、各段で点 $$j$$ をそれより小さい点に移せる。下の段が既に小さい点すべてを互いに移せるので、移り先は $$j+1$$ 通り。従って残りの位数は $$(i+1)!$$。
- 第 2 行に 3 サイクルがあり、そこから第 $$i$$ 行まで空きがなければ、同じ議論で位数は少なくとも $$(i+1)!/2$$。全生成元が偶置換ならこの上限にも一致する。

最悪時間の保守的な上界は $$O(Kn^2+n^6)$$。残り $$m$$ 点の段で候補は高々 $$O(m^3)$$ 個、消去は 1 個あたり $$O(m^2)$$。保持する置換は全段で $$O(n^2)$$ 個、追加領域は $$O(n^3)$$。

## Library Checker

[公式の 50 ケース](../../verify/library_checker/results/permutation_group_order.json) にローカルで全件正解。初回に遅かった 3 ケースを起動・入出力込みで各 5 回測り、最も遅い中央値は `structured_14` の 0.375 秒、最大 RSS は 62.1 MiB。[反復記録](../../verify/library_checker/benchmarks/permutation_group_order.json)。オンライン提出や最速提出との比較は行っていない。

## 再実行

`official` は [公式問題集 3fa0e47](https://github.com/yosupo06/library-checker-problems/tree/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8) のルート。

```sh
pypy3 -m pytest -q library_codex/verify/algorithm/test_permutation_group.py
pypy3 library_codex/benchmarks/compare_permutation_group_order.py --output verify/library_checker/benchmarks/comparisons/permutation_group_order.json
pypy3 library_codex/benchmarks/compare_permutation_group.py --baseline f5d697185510449a7f41ffe597dcd49845099ea8 --modes list --cases small symmetric repeated_cycle disjoint64 prefix32_fixed128 cyclic128 many_identity --repeat 3 --output verify/library_checker/benchmarks/comparisons/permutation_group_levels.json
pypy3 library_codex/tools/check_library_checker.py test permutation_group_order --official "$official"
pypy3 library_codex/benchmarks/official_benchmark.py permutation_group_order --official "$official" --repeat 5 --slowest 3
```
