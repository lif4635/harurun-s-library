# ErasableHeapの削除予約と自動再構築

2026-12-15、削除予約の個数が現在の要素数の8倍+64を超えたら、予約をまとめて除去する方式を採用した。最初に試したN+64では公式入力の一部が遅くなったため、再構築頻度を下げた。前日の先頭erase高速化とは別の変更。公開API、数値の比較・符号反転という条件は維持し、hashを必要とする通常操作は増やしていない。

## 比較した実装

- 変更前: `beff4ddedfb87946d8335a733023e91f214f0497`。先頭以外の削除を予約し、先頭に来るまで保持する。
- ソート方式: erase・pop後、予約が閾値を超えたときだけ2つの配列をsortする。予約を個数分だけ取り除き、残りを昇順のheapとして保持する。N+64は不採用、8N+64を採用した。
- 個数辞書方式（不採用）: 同じ閾値で、削除値の個数をdictに数えてから本体を走査し、残りをheapifyする。

ソート方式の再構築はO(H log(H+2))時間・O(H)追加領域。Hは予約を含む本体の要素数。発動時はHの半分以上が予約なので、一連の操作では償却対数時間を維持する。採用した8N+64では、操作後の本体が高々9N+64要素、予約が高々8N+64要素となる。

辞書方式は期待線形時間だが、今回のPyPy比較ではソート方式より遅い条件が多く、hashのない数値objectも扱えなくなる。従来tolistだけが要求していたhashを通常の削除へ持ち込まないためにも採用しなかった。

## 測定条件

- PyPy 7.3.16 / Python 3.10.14、WSL2 Linux 6.18.58.1、AMD Ryzen 7 3700X、CPU affinity 0–15。専用コア固定ではない。
- 最初の比較は8条件、3実装、各5回の計120試行。頻度調整後は同じ8条件で変更前と8N+64を各5回、計80試行。別processを直列起動し、各組の実行順をshuffle。seedは121511。
- 3実装とも同じ`types.ModuleType`へsourceを読込。TopKSumも同じ方法で読み込み、ErasableHeapだけ差し替える。
- 時間は構築・操作・JITを含む。process起動、source読込、入力準備、最終tolist、hash計算を除く。RSSは入力配列などを含むprocessピークで、最終tolist前に取得する。
- 生データに全試行、比較sourceそのものとSHA-256、TopKSumのhash、入力・出力hash、計測scriptのhashを保存。採用sourceが頻度調整後の記録のsorted8と完全一致することも確認した。
- 同じUnlicenseリポジトリの現行sourceと`library/data_structure/eraseble_heapq.py`を参照。外部最速実装との比較・オンライン提出は行っていない。

## 最初のN+64案の結果（不採用）

各5回の中央値。時間は秒、RSSはMiB。

| 条件 | 変更前 | ソート | 辞書 | RSS前 | RSSソート | RSS辞書 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20万個を最小からerase | 0.06560 | 0.06900 | 0.06880 | 83.35 | 83.32 | 83.21 |
| 20万個をランダム順でerase | 0.14205 | 0.08094 | 0.10137 | 95.27 | 90.45 | 100.05 |
| 0だけ残して199999個をerase | 0.02859 | 0.03145 | 0.05849 | 92.52 | 87.63 | 94.52 |
| 最小値0を保持し50万回追加・削除 | 0.04361 | 0.02420 | 0.04033 | 104.59 | 81.76 | 81.74 |
| 最大値0を保持し50万回追加・削除 | 0.04572 | 0.02489 | 0.03943 | 104.71 | 81.84 | 81.75 |
| 長さ16の構築・全eraseを2000回 | 0.04062 | 0.04139 | 0.04000 | 74.28 | 74.16 | 73.96 |
| 20万要素からpush・popを20万組 | 0.06005 | 0.05975 | 0.06278 | 83.35 | 83.34 | 83.32 |
| TopKSumで4096要素を保ち20万回更新 | 0.24666 | 0.24193 | 0.24180 | 106.54 | 94.45 | 94.46 |

- 通常の初期値は0から199999。ランダム条件はshuffleした列から構築し、同じ順にeraseする。先頭削除・ランダム削除では直前にtopも取得する。
- 0を保持する条件は、毎回i（最大値版は-i）を追加し、すぐ同じ値をeraseしてtopを読む。最後の論理個数は1。
- push・pop条件は200000から399999を順に追加し、そのつど最小値を取り除く。
- TopKSumは大きい方2048個の和。初期値0から4095、以後4096から204095を追加し、追加値-4096を削除して和を読む。
- 小入力の反復は呼び出し1回の時間ではない。JIT込みの測定で、TopKSumの約2%の時間差を確かな高速化とは扱わない。

終了時の本体・予約を合わせた配列要素数は、0を保持する50万回更新で1000001から101、0だけ残す一括削除で399999から63になった。TopKSumのrestは402048から4804要素。これは終了時の数で、ピークRSSとは異なる。

## 8N+64へ頻度を下げた結果（採用）

同じ条件で新旧各5回を再測定した。別の測定群の中央値を組み合わせて速度比を取らない。

| 条件 | 変更前 | 採用後 | RSS前 | RSS後 |
| --- | ---: | ---: | ---: | ---: |
| 最小から20万個erase | 0.06360 | 0.06333 | 83.32 | 83.35 |
| ランダム順で20万個erase | 0.15103 | 0.09498 | 95.32 | 95.21 |
| 0だけ残す一括削除 | 0.02878 | 0.03427 | 92.55 | 92.55 |
| 最小値0を保持し50万回更新 | 0.04170 | 0.02393 | 106.88 | 81.73 |
| 最大値0を保持し50万回更新 | 0.04074 | 0.02358 | 106.90 | 81.71 |
| 長さ16を2000回構築・削除 | 0.03692 | 0.03717 | 74.39 | 74.04 |
| push・popを20万組 | 0.06187 | 0.06083 | 83.39 | 83.35 |
| TopKSumで20万回更新 | 0.24660 | 0.25714 | 103.94 | 97.28 |

ランダム削除は約37%、0を保持する反復は約42〜43%短縮した。後者のRSSは約25MiB減った。終了時の配列要素数は50万回更新で1000001から47、0だけ残す一括削除で399999から43、TopKSumのrestで402048から7272。

不利な条件は、一括削除が約19%（約5.5ミリ秒）、TopKSumが約4.3%（約10.5ミリ秒）遅いこと。TopKSumのRSS削減も、N+64案の約12MiBから約7MiBへ小さくなった。すべての入力で速くなるとは扱わず、領域の増え続ける問題を解消する効果との交換条件とした。最小値だけの削除やpush/popの小さな時間差は確かな高速化とは主張しない。

## 公式入力での新旧比較

N+64案の公式反復で0.73秒の中央値が出たため、異なる日の記録とは比べず、同じ3入力で変更前・N+64・8N+64を各5回、計45回交互に実行した。起動・JIT・入出力込み、各出力を公式checkerで検証している。以下は秒の中央値。

| ケース | 変更前 | N+64 | 8N+64 |
| --- | ---: | ---: | ---: |
| random_n_max_q_max_many_pop_00 | 0.57474 | 0.60039 | 0.59414 |
| random_n_max_q_max_many_pop_01 | 0.55937 | 0.66367 | 0.53394 |
| random_n_max_q_max_small_value_00 | 0.47638 | 0.51329 | 0.48480 |

N+64の約19%の悪化を8N+64では避けられた。8N+64の新旧差は約-5〜+3%で試行にもばらつきがあり、公式入力を高速化したとは主張しない。最初のN+64案の公式15試行も別ファイルへ保存した。

再構築が発動する1回の遅延は残る。Pythonのlistを縮めても処理系がすぐOSへメモリを返すとは限らず、領域上界とプロセスRSSは区別する。閾値64の最適性や、すべてのTopKSum入力での改善は主張しない。

## 検証・再実行

専用testでは最小・最大、重複、既存値の再挿入、ランダムな状態遷移、hashなしの数値object、領域上界、記事例と独立bundleを確認する。不採用候補も単純解と比較する。

採用版はPyPyで関連21件、公式double_ended_priority_queue全18ケースが成功した。遅い3ケース各5回の再測定では最大中央値0.574秒、ピークRSS133008KiB。これは採用版だけの再検証であり、新旧の速度比は前節の交互測定を使う。

Windows CPython 3.12の通常差分検査は、同期・説明・再帰検査と関連303件が成功し、10件をskipした。全件検査は実施していない。

測定後、Windowsで候補の正しさを検査できるよう、比較scriptのresource importだけを計測worker内へ移した。記録のscript hashは移動前の版で、比較source・入力・計測区間は変えていない。メモリ計測自体は引き続きLinux用。

```sh
pypy3 -m pytest -q library_codex/verify/sequence_structure/test_erasable_heap.py library_codex/verify/data_structure/test_collections.py -k 'erasable or top'
pypy3 library_codex/benchmarks/compare_heap_compaction.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/heap-compaction.json
pypy3 library_codex/benchmarks/compare_heap_compaction.py --variants before sorted8 --repeat 5 --output verify/library_checker/benchmarks/comparisons/heap-compaction-threshold.json
pypy3 library_codex/benchmarks/compare_heap_compaction_official.py --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --output verify/library_checker/benchmarks/comparisons/heap-compaction-official.json
pypy3 library_codex/tools/check_library_checker.py test double_ended_priority_queue --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py double_ended_priority_queue --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```

[初期120試行](../../verify/library_checker/benchmarks/comparisons/heap-compaction.json)、[頻度調整後80試行](../../verify/library_checker/benchmarks/comparisons/heap-compaction-threshold.json)、[公式入力45試行](../../verify/library_checker/benchmarks/comparisons/heap-compaction-official.json)、[不採用N+64案の公式15試行](../../verify/library_checker/benchmarks/comparisons/heap-compaction-sorted1-official.json)を保存した。比較scriptは固定revisionを読み、保存した変換で候補を作る。TopKSumと公式driverは実行時のsourceを読むため、再現時はhashも確認する。普段使うWSL内コピーは更新せず、Windows側の作業先をWSLから検証する。
