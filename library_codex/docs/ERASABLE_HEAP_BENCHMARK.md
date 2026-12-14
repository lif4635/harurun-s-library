# ErasableHeapの先頭削除

2026-12-14に、現在の先頭と同じ値の`erase`は直接取り除くよう変更した。削除予約へのpushと、その予約を再度popする処理を省く。先頭以外の削除は従来どおり予約する。

構築後、push後、erase後、pop後の先頭は未削除の値である。この条件を保つため、先頭の直接削除後には予約を清掃する。topのたびの重複した清掃呼び出しは削除した。公開API・返り値・最大値優先・重複の扱いは変えていない。

## 比較条件

- 比較元は`a7eda033254510fcc27e28c45abf858b73964204`。新旧sourceと測定scriptのSHA-256を生データへ保存した。
- PyPy 7.3.16 / Python 3.10.14、WSL2 Linux 6.18.58.1、AMD Ryzen 7 3700X。CPU affinityは0–15で固定コア指定なし。
- 8条件、新旧各5回の計80回。別processを直列実行し、各組の順番をshuffleする。seedは121411。
- 時間は構築・操作とJITを含み、process起動、source読込、入力生成、hash計算を除く。RSSは入力配列を含むprocessピークで、最終tolist・hashの前に取得した。
- 比較元も変更後も`types.ModuleType`へsourceを読み込む。同じ入力hashと、checksum・残る個数・昇順listの出力hashが全試行で一致した。
- 参照は同じリポジトリの現行ErasableHeapと旧`library/data_structure/eraseble_heapq.py`。ライセンスはUnlicense。外部sourceの移植ではなく、最速提出との比較はしていない。

## 結果

各5回の中央値。時間は秒、RSSはMiB。

| 条件 | 変更前 | 変更後 | RSS前 | RSS後 |
| --- | ---: | ---: | ---: | ---: |
| 最小値から20万個をerase | 0.07438 | 0.06033 | 90.68 | 91.03 |
| 最大値から20万個をerase | 0.06523 | 0.05234 | 90.81 | 91.07 |
| 同じ値20万個をerase | 0.04241 | 0.03042 | 82.85 | 82.84 |
| 最小値0を残し、残り199999個をerase | 0.02881 | 0.02857 | 94.26 | 94.64 |
| 20万個をランダム順でerase | 0.13347 | 0.12667 | 95.67 | 96.64 |
| 20万要素を構築しtopを200万回 | 0.02160 | 0.02074 | 90.60 | 91.05 |
| 20万要素を構築しpush・popを20万組 | 0.05841 | 0.05721 | 90.64 | 91.09 |
| 長さ16の構築・全eraseを2000回 | 0.05506 | 0.03381 | 74.05 | 73.76 |

重複条件はすべて7、それ以外の初期値は0からN-1。eraseの各回は直前にtopも取得する。push・pop条件ではNから2N-1を順に追加し、そのつど最小値を取り除く。小入力の反復値は1回だけの呼び出し時間ではない。

先頭削除は約19〜20%、重複は約28%、小入力の反復は約39%短縮した。先頭以外の削除はほぼ同等で、top・push/popの数%差を単独の確かな高速化とは扱わない。RSSはランダム削除で約1MiB増え、他の多くの条件でも数百KiB増えた。これらはJIT・入力を含むピークであり、構造単体の追加領域の差ではない。

先頭を残して大きい値を削除し続けると内部領域が増える性質は未解消。今回、自動圧縮の追加やデータ表現の変更はしていない。記事では残る個数Nと、削除予約を含む内部要素数Hを区別した。

## 検証

- 専用testはPyPyで11件成功。長さ4までの小配列・全削除順、最小/最大ヒープ、重複、予約後の再挿入、空の例外、表示後の状態、既存1万回の単純解照合、記事例・独立bundle・catalogを含む。
- 依存するTopKSumのPyPy testも1件成功。Windows CPython 3.12のcheck_changed.pyは同期検査と305件が成功し、10件は環境条件によるskip。全件testは実行していない。
- `double_ended_priority_queue`は既存の公式18ケースを公式checkerで再検証し、すべて成功した。オンライン提出はしていない。
- そのうち時間がかかった3ケースを各5回測定。最大中央値は0.531秒、最大RSSは約130.0MiB。起動・JIT・入出力込みの提出全体の測定なので、上表の単体比較とは区別する。過去の別環境の記録と速度比は取っていない。

## 再実行

リポジトリ直下から実行する。PyPy検証用の公式cacheを使い、普段使うWSLのライブラリコピーは更新しない。

```sh
pypy3 -m pytest -q library_codex/verify/sequence_structure/test_erasable_heap.py
pypy3 library_codex/benchmarks/compare_erasable_heap.py --baseline a7eda033254510fcc27e28c45abf858b73964204 --repeat 5 --output verify/library_checker/benchmarks/comparisons/erasable-heap.json
pypy3 library_codex/tools/check_library_checker.py test double_ended_priority_queue --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py double_ended_priority_queue --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```

[新旧80試行](../../verify/library_checker/benchmarks/comparisons/erasable-heap.json)、[公式全件の結果](../../verify/library_checker/results/double_ended_priority_queue.json)、[公式3ケースの反復測定](../../verify/library_checker/benchmarks/double_ended_priority_queue.json)に入力・sourceのhash、環境、時間を保存している。比較scriptの変更後側は実行時のworking sourceを使うので、再現時はhashも確認する。
