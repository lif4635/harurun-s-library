# 割当問題の速度とメモリ

[実装](../graph_matching/Hungarian.py)・[比較器](../benchmarks/compare_hungarian.py)・[入力別の生データ](../../verify/library_checker/benchmarks/comparisons/hungarian.json)・[公式入力での比較](../../verify/library_checker/benchmarks/comparisons/assignment-official.json)。

変更前は [c35ac00](https://github.com/lif4635/harurun-s-library/blob/c35ac00d3f59ad6979b7756d2e2e6534cf9852d5/library_codex/graph_matching/Hungarian.py)。各欄は5回の実行時間の中央値（ms）/ ピーク RSS の最大値（KiB）。各回新しい PyPy プロセスで実行順を入れ替えて直列に測った。

## 関数呼び出し

| 入力 | 行数×列数 | 変更前 | 新版・第2候補の補正なし | 採用版 |
|---|---:|---:|---:|---:|
| 小さい符号付き行列 | 8×8 | 0.153 / 75652 | 0.156 / 75612 | 0.156 / 75168 |
| 非負の乱数 | 500×500 | 121.707 / 80084 | 49.985 / 79416 | 42.053 / 79472 |
| 横長・最小 | 160×800 | 9.937 / 77588 | — | 6.720 / 77396 |
| 横長・最大 | 200×1400 | 18.133 / 80148 | — | 7.957 / 79908 |
| 0〜3 の同率 | 240×240 | 133.730 / 76052 | 7.328 / 76608 | 7.771 / 76096 |
| Monge | 240×240 | 103.315 / 76768 | 2.486 / 75948 | 2.523 / 76020 |
| 行・列を並べ替えた Monge | 240×240 | 127.868 / 76192 | 2.666 / 75992 | 3.096 / 75992 |
| 対角だけ 0 | 500×500 | 11.857 / 79440 | 4.327 / 79168 | 4.164 / 79212 |
| 同じ列に集中 | 240×240 | 100.293 / 76464 | 19.925 / 77260 | 21.805 / 77052 |

- 行列生成と検算を除き JIT を含む。RSS は入力と処理系を含む。同じ入力、異なる列の割当、合計の再計算、新旧の最適値、入力の不変性を確認。最適解が複数あるため、割当の完全一致は求めない。[専用テスト](../verify/graph_matching/test_hungarian.py) は小さい行列の全割当を調べる。
- 乱数の種は 123011。小さい行列・横長は絶対値100万以下、非負の乱数は0〜100万。Monge は $$(\lfloor i/2\rfloor-j)^2$$、列の競合は $$1024j+r$$ で $$r$$ は0〜31。横長の最大化のみ `hungarian_max`、ほかは `hungarian`。
- 正方行列では各列の最小値を使って部分割当を作る。割当済みの行では次に安い列との差だけ割当先の価格を下げ、別の列も同じ費用で選べるようにする。比較器の `no_transfer` はこの補正だけを無効にする。非負の乱数で約8 ms 短縮したため採用。同率が多い入力や同じ列に集中する入力では、それぞれ約0.4 ms、1.9 ms 遅かった。Monge 判定や初期割当だけで終わる場合は補正を呼ばない。
- 探索中は列の距離を保持し、確定した列だけ最後に価格を更新する。横長の最大化では符号反転した行列を作らず、追加領域を $$O(RC)$$ から $$O(R+C)$$ に抑えた。最大 RSS はこの入力で240 KiB 減。競合の強い入力では変更前より588 KiB 増えている。8行では旧版とほぼ差がない。

## Library Checker

[Assignment Problem](https://judge.yosupo.jp/problem/assignment) の同じ入力で、起動・JIT・入出力を含む提出用コードを比較。毎回、公式チェッカーで判定した。

| 公式入力 | 変更前 ms / KiB | 採用版 ms / KiB |
|---|---:|---:|
| `max_random_00` | 179.65 / 64196 | 114.78 / 64232 |
| `max_random_03` | 195.67 / 64020 | 114.58 / 64348 |
| `hand_plus_00` | 599.96 / 64792 | 70.32 / 63332 |
| `hand_minus_00` | 884.15 / 66360 | 74.13 / 63172 |
| `multiplication_table_00` | 673.97 / 65180 | 76.02 / 63292 |

加算表は行と列の寄与が独立で、乗算表は列順を反転すると Monge 条件を満たす。いずれも条件を全件確認して探索を省く。ランダム入力2件ではピーク RSS が36 KiB、328 KiB 増加。[公式14ケース](../../verify/library_checker/results/assignment.json) と、[新版単独の遅い3件の再計測](../../verify/library_checker/benchmarks/assignment.json) は別の実行。オンライン提出、上位提出や C++ との速度比較はしていない。

## 再実行

2026-12-30（日本時間）、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。公式問題集の版は 1814c4e5205517e368bb57a8d1127eb961cfeaae。リポジトリ直下で実行する。

```sh
pypy3 -m pytest -q library_codex/verify/graph_matching/test_hungarian.py
pypy3 library_codex/benchmarks/compare_hungarian.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/hungarian.json
problems=/path/to/library-checker-problems
pypy3 library_codex/tools/check_library_checker.py test assignment --official "$problems"
pypy3 library_codex/benchmarks/official_benchmark.py assignment --official "$problems" --repeat 5 --slowest 3
tmpdir=$(mktemp -d)
git show c35ac00d3f59ad6979b7756d2e2e6534cf9852d5:verify/library_checker/solutions/assignment.py > "$tmpdir/before.py"
printf '%s\n' '{"submissions":[],"problem":"assignment","language":"pypy3","baseline":"c35ac00d3f59ad6979b7756d2e2e6534cf9852d5"}' > "$tmpdir/snapshot.json"
pypy3 library_codex/benchmarks/official_comparison.py --snapshot "$tmpdir"/snapshot.json --problem "$problems"/graph/assignment --cases max_random_00 max_random_03 hand_plus_00 hand_minus_00 multiplication_table_00 --repeat 5 --variant before="$tmpdir"/before.py --variant after=verify/library_checker/solutions/assignment.py --output verify/library_checker/benchmarks/comparisons/assignment-official.json
```
