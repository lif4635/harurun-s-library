# 区間最頻値と最初の出現位置

[実装](../range_query/StaticRangeMode.py)・[比較器](../benchmarks/compare_static_range_mode.py)・[各回の測定値と入出力のハッシュ](../../verify/library_checker/benchmarks/comparisons/static-range-mode.json)。

[変更前の b0dd9da](https://github.com/lif4635/harurun-s-library/blob/b0dd9daee81b55f3db8c747b7b29e3c5a3c23d9a/library_codex/range_query/StaticRangeMode.py) と比較。値の取得は新旧とも `mode`。位置の取得は旧版の `mode` で選んだ値の出現位置を `bisect_left` で検索する方法と、新版の `mode_index` を比較した。どちらも同率なら最初に現れる値を選ぶ。

## 構築と問い合わせ

配列長と問い合わせは各2万。全て異なる場合は順列、それ以外は指定した種類数から独立に抽選。両端を一様に選び両方を含む区間とした。最後の行のみ左端から長さ1～8で、配列末尾で打ち切る。乱数の種は配列が122919、区間が122920。各欄は5回の中央値（ms）/ 最大ピーク RSS（KiB）。

| 配列 | 値・旧 | 値・新 | 位置・旧 | 位置・新 |
|---|---:|---:|---:|---:|
| 2種類 | 122.39 / 78568 | 33.41 / 78620 | 144.28 / 79596 | 30.46 / 78616 |
| 全て異なる | 90.54 / 99488 | 16.14 / 82480 | 108.96 / 99444 | 16.14 / 82564 |
| 13種類 | 142.27 / 78552 | 143.47 / 78436 | 220.15 / 80804 | 143.55 / 78424 |
| 2,000種類 | 329.67 / 79572 | 317.21 / 79364 | 346.81 / 81748 | 320.46 / 79396 |
| 2,000種類、長さ1～8 | 50.71 / 78136 | 52.30 / 78124 | 65.10 / 79268 | 54.35 / 78176 |

- 値が2種類以下または全て異なる場合はブロックごとの表を省いた。2種類の値取得の RSS は52 KiB 増加した。全て異なる場合は約17,000 KiB 減った。
- 位置の取得は全条件で短縮した。値だけなら13種類で1.20 ms、短い区間で1.59 ms 遅かった。一般の配列では探索方法は同じで、`mode` は位置と回数を受け取ってから値を返す。
- 構築と全回答のリスト作成を計測し、入力生成とハッシュの計算を除いた。RSS は入力と回答を含む。`modes` の表を明示的に取り出す費用は含まない。全回答のハッシュを照合し、[専用テスト](../verify/range_query/test_static_range_mode.py) では長さ6以下の3種類の列の全区間を直接集計した。

## Library Checker

[Static Range Mode Query](https://judge.yosupo.jp/problem/static_range_mode_query) は値と回数を返す。[新旧の提出用コードを交互に測定した記録](../../verify/library_checker/benchmarks/comparisons/static-range-mode-official.json)。入出力と JIT を含み、各実行後に公式チェッカーで判定した。

| 公式入力 | 旧 ms / KiB | 新 ms / KiB |
|---|---:|---:|
| `random_05` | 1664.07 / 116556 | 1600.11 / 113960 |
| `random_04` | 879.56 / 91488 | 854.01 / 92216 |
| `random_02` | 667.75 / 93448 | 650.63 / 91104 |
| `small_q_00` | 142.65 / 78760 | 143.02 / 77544 |

`small_q_00` は約0.4 ms 遅く、`random_04` は最大 RSS が728 KiB 増えた。差が小さい条件では実行ごとのばらつきもある。[全11ケースの検査](../../verify/library_checker/results/static_range_mode_query.json) と [新版のみの再計測](../../verify/library_checker/benchmarks/static_range_mode_query.json) は別に実施。オンライン提出や上位提出との比較は行っていない。

## 再実行

2026-12-29（日本時間）、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。各方式を毎回別プロセスで実行し、順序を入れ替えて直列に測定した。リポジトリ直下で実行する。`problems` は公式問題集の 1814c4e5205517e368bb57a8d1127eb961cfeaae を指定する。

```sh
pypy3 -m pytest -q library_codex/verify/range_query/test_static_range_mode.py
pypy3 library_codex/benchmarks/compare_static_range_mode.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/static-range-mode.json
problems=/path/to/library-checker-problems
pypy3 library_codex/tools/check_library_checker.py test static_range_mode_query --official "$problems"
pypy3 library_codex/benchmarks/official_benchmark.py static_range_mode_query --official "$problems" --repeat 5 --slowest 3
tmpdir=$(mktemp -d)
git show b0dd9daee81b55f3db8c747b7b29e3c5a3c23d9a:verify/library_checker/solutions/static_range_mode_query.py > "$tmpdir/before.py"
printf '%s\n' '{"submissions":[],"problem":"static_range_mode_query","language":"pypy3","baseline":"b0dd9daee81b55f3db8c747b7b29e3c5a3c23d9a"}' > "$tmpdir/snapshot.json"
pypy3 library_codex/benchmarks/official_comparison.py --snapshot "$tmpdir"/snapshot.json --problem "$problems"/data_structure/static_range_mode_query --cases random_05 random_04 random_02 small_q_00 --repeat 5 --variant before="$tmpdir"/before.py --variant after=verify/library_checker/solutions/static_range_mode_query.py --output verify/library_checker/benchmarks/comparisons/static-range-mode-official.json
```
