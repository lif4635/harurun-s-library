# 区間集合と整列済みキーの一括構築

初期区間が分かっているなら `RangeSet(intervals)` を使う。入力順で接するか重なる区間を先にまとめ、必要なときだけ左端でソートして再び結合する。全件ソートだけだと入れ子の10万本で逐次追加の約10倍かかったため採用しなかった。初期区間がなく、読み込むたびに照会する場合は従来どおり `RangeSet()` と `add` を使う。

## 測定条件

Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。旧版は `a409033b0b69078f33b9916be4e12ac2c28302ab`。入力と試行順の乱数種は 121719。方式ごとに別プロセスで直列に実行し、各回の順番をシャッフルした。表は各5回の中央値で **時間（ms） / ピークRSS（MiB）**。時間には構築と指定した操作を含め、入力生成・事前の GC・結果検査を含めない。RSS は入力・処理系・JIT を含む、結果検査前までのプロセスの最大値。

[実行スクリプト](../benchmarks/compare_interval_build.py)・[全140試行と比較したソース](../../verify/library_checker/benchmarks/comparisons/interval-build.json)・[参照元と採否](REFERENCE_EXPANSION.md)。各入力のハッシュと出力のハッシュは方式間・反復間で一致。C++ との速度比較ではない。

## RangeSet

| 初期区間 | 旧版で逐次追加 | 全件ソート案 | 採用版 |
|---|---:|---:|---:|
| 左端昇順・6万本 | 134.23 / 101.1 | 76.37 / 97.6 | 56.33 / 96.0 |
| 順不同・5万本 | 319.67 / 98.0 | 83.45 / 92.6 | 82.86 / 93.6 |
| 隣接・10万本 | 14.12 / 83.3 | 13.99 / 85.4 | 1.53 / 83.7 |
| 入れ子・10万本 | 8.10 / 86.0 | 81.58 / 86.5 | 1.63 / 86.5 |
| 順不同・2万本＋更新と照会 | 726.98 / 98.5 | 666.78 / 98.7 | 668.97 / 98.4 |
| 順不同・8本の構築を5000回 | 139.35 / 76.3 | 55.67 / 73.8 | 50.70 / 73.6 |

通常は互いに離れた `[3i, 3i+2)`。隣接は `[i, i+1)`、入れ子は 0 以上10万未満のランダムな i に対して `[-i, i+1)`。全件ソート案も採用版と同じ新しい TreapSet を使う。隣接・入れ子では逐次追加より RSS がわずかに多い。混合では構築後に2万回、乱数 x に対して `discard(x, x+1)`、`add(x+2, x+3)`、`mex(x)`、`prev(x)` を順に呼び、答えの保存も計時した。ここでは構築だけの差が小さくなり、全件ソート案とほぼ同じだった。

## TreapSet

| 入力 | 旧版 | 採用版 |
|---|---:|---:|
| 昇順・12万個 | 188.57 / 107.4 | 89.90 / 110.2 |
| 降順・12万個 | 153.72 / 106.8 | 94.29 / 110.3 |
| ランダム順・4.5万個 | 291.89 / 96.9 | 226.34 / 95.9 |
| 昇順・各12個ずつ重複、計12万個 | 64.06 / 78.6 | 20.57 / 77.2 |
| 昇順・8万個の末尾に −1 を追加 | 126.42 / 99.2 | 70.92 / 96.3 |

0 から始まる連続整数をイテレータで渡した。昇順と降順の構築が線形になり、重複や末尾での順序の逆転にも対応する。重複なしの昇順・降順で RSS は約3 MiB 増えた。ランダム順では早々に通常の追加に戻るので、この測定差を線形構築による効果とはみなさない。

## 提出形式の比較

[Ordered Set の公式37ケース](../../verify/library_checker/results/ordered_set.json) をローカルで検証し、[遅い3ケースを各5回](../../verify/library_checker/benchmarks/ordered_set.json) 測定した。最大の中央値は2.517秒、全15試行の最大RSSは270.6 MiB。

[同一の max_random_26 を交互に各5回](../../verify/library_checker/benchmarks/comparisons/interval-build-ordered-set.json) 測ると、起動・入出力込みの中央値は旧版2.385秒、採用版2.246秒。採用版は2.023〜2.795秒と変動し、RSSの中央値は243.7から271.4 MiBに増えた。全10試行で公式チェッカーを通過したが、提出全体での高速化は断定しない。オンライン提出はしていない。

## 再実行

リポジトリ直下で実行する。2本目は公式入力・正解・チェッカーがある環境で `--official` を指定する。

```sh
/home/harurun/.pyenv/versions/pypy3.10-7.3.16/bin/pypy3 library_codex/benchmarks/compare_interval_build.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/interval-build.json
/home/harurun/.pyenv/versions/pypy3.10-7.3.16/bin/pypy3 library_codex/benchmarks/compare_official_versions.py ordered_set --base a409033 --official /home/harurun/.cache/harurun-library-checker/problems --case max_random_26 --repeat 5 --output verify/library_checker/benchmarks/comparisons/interval-build-ordered-set.json
```
