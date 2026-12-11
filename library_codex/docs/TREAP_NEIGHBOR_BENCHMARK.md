# TreapSetの前後検索

## 変更

`ge`・`gt`・`le`・`lt`で、順位を求めてから`kth`で再検索する処理を、候補を保持しながら根から1回だけ降りる処理へ置き換えた。部分木サイズの参照と2回目の探索を省く。比較演算の向きは以前の`bisect_left/right`と同じにし、比較可能な非整数のkeyも維持する。

signature、境界の包含関係、見つからない場合のdefault、期待O(log(N+2))の計算量は変更しない。木の形・乱数状態・保持する配列も変更しない。既存の`RangeSet`・`IntervalMap`からの呼出しにも適用される。

## 測定条件

- 2026-12-11、AMD Ryzen 7 3700X、WSL2 Ubuntu、PyPy 7.3.16 / Python 3.10.14。起動した実行ファイルと版は生データのexecutable・pythonに記録する。
- 旧版は`0ec83d1330b9942a96c9190f4611a41f25559ca1`。新旧ともModuleTypeの名前空間へsourceを読み込む。別processで直列実行し、各条件5回ずつ、実行順を固定seedで入れ替える。
- source・入力・出力・scriptのSHA-256、全試行、OS・CPU・PyPyの情報とcommandは[検索単体の生データ](../../verify/library_checker/benchmarks/comparisons/treap-neighbors.json)に保存。
- 各条件20万個の検索値に対して4メソッドを各1回、合計80万回問い合わせる。入力と木の構築は計測外、JITと結果listへの追加は計測内。RSSは入力・木・出力listを含むprocess全体で、出力hash計算前に取得する。
- 通常は65536個の偶数keyをshuffleして構築。`mixed`は各検索前に奇数keyを交互に追加・削除する。`small`は16要素、`empty`は0要素。
- 全試行で入力hash、結果全列・最終集合・乱数状態のhashを照合した。`wallSeconds`には起動と旧版のGit読込も含むため、速度比には使わない。
- 同じリポジトリの旧実装（Unlicense）との比較。外部コードの移植、上位提出との比較、オンライン提出は行っていない。

## 検索単体の結果

5回の中央値。RSSはMiB。

| 入力 | 旧版 秒 | 採用版 秒 | 旧版 RSS | 採用版 RSS |
| --- | ---: | ---: | ---: | ---: |
| 空集合 | 0.0514 | 0.0498 | 92.8 | 93.1 |
| 16要素・ランダムな隙間 | 0.2665 | 0.1487 | 103.6 | 99.1 |
| 登録済みの値をランダム検索 | 0.7665 | 0.3907 | 118.6 | 114.8 |
| 未登録の隙間をランダム検索 | 0.7163 | 0.3669 | 118.6 | 114.7 |
| 隙間を昇順で検索 | 0.5782 | 0.2945 | 119.6 | 114.8 |
| 最小未満・最大超を交互に検索 | 0.2808 | 0.1544 | 118.6 | 120.3 |
| 追加・削除と検索の混在 | 2.8761 | 1.7163 | 145.1 | 147.9 |

空集合を除き約40〜49%短縮したため採用する。空集合の約1.6ミリ秒差は改善と断定しない。範囲外検索と更新混在ではRSSが約1.8・2.9MiB増えており、メモリの一律削減は主張しない。最悪入力への保証や、構築を含む解法全体の速度比ではない。

## 利用先の比較と検証

既存のstorage比較scriptを同じ旧版に指定して再利用した。[利用先の生データ](../../verify/library_checker/benchmarks/comparisons/treap-neighbor-integration.json)は4条件・新旧各5回、計40回。構築・操作・JITを含み、入力生成・source読込・hashは含まない。削除領域再利用を導入した日の比較とは別の測定。

| 20万操作の条件 | 旧版 秒 | 採用版 秒 | 旧版 RSS MiB | 採用版 RSS MiB |
| --- | ---: | ---: | ---: | ---: |
| 疎なkeyの更新・順位・後続検索 | 0.6513 | 0.5933 | 105.6 | 105.3 |
| RangeSetの同一区間追加 | 0.0534 | 0.0471 | 73.9 | 73.6 |
| RangeSetの結合・中央削除 | 0.2899 | 0.2482 | 79.3 | 79.0 |
| IntervalMapの同一区間上書き | 0.1185 | 0.0954 | 75.4 | 74.9 |

利用先では約9〜20%短縮した。RSS差は1MiB未満で、保持する配列長も新旧で同じ。検索単体の約半減をそのまま利用先全体の改善率にはしない。

専用testは5万回のランダム操作を整列listと照合する。空集合、境界、非整数key、default、検索が木を変更しないこと、順位検索に依存しないこと、記事例とstandalone実行も確認する。

Ordered Setの公式37ケースはすべてローカル通過した。遅かった3ケースを各5回測り直し、最大中央値2.584秒、測定中の最大RSS243.2MiB。全37ケースを5回測ったわけではない。以前の7.3.19による公式記録とはPyPyの版も異なるため、この記録だけから旧版との速度比を出さない。[公式結果](../../verify/library_checker/results/ordered_set.json)と[反復測定](../../verify/library_checker/benchmarks/ordered_set.json)に保存した。

## 再実行

```sh
pypy3 library_codex/benchmarks/compare_treap_neighbors.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/treap-neighbors.json
pypy3 library_codex/benchmarks/compare_treap_storage.py --baseline 0ec83d1330b9942a96c9190f4611a41f25559ca1 --cases mixed_sparse range_repeat range_split interval_map --repeat 5 --output verify/library_checker/benchmarks/comparisons/treap-neighbor-integration.json
PYTHONPATH=../../outputs/check-deps pypy3 -m pytest -q library_codex/verify/ordered_set/test_treap_set.py
pypy3 library_codex/tools/check_library_checker.py test ordered_set --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py ordered_set --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```
