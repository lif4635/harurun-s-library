# TreapSetの空き枠回収とIntervalMapの再構築

## 使い分け

大量に削除して小さい集合を使い続けるときは、`TreapSet.compact()`を一度呼べる。削除のたびには呼ばない。すぐに再挿入するなら既存の空き枠を残す方が速かった。通常の追加・削除・検索に判定やカウンタを増やしていない。

根から幅優先で生きたノードだけに新番号を割り当てる。子を見つけた時点で親子の新番号が決まるので、旧配列長Pに比例する変換表は使わない。木の形、優先度、要素への参照、部分木サイズ、乱数状態は維持する。空きなしならO(1)。N個を詰め直す時間と追加空間はO(N+1)、旧配列の解放まで含めた時間の上界はO(P+1)。列挙中は呼ばない。

`IntervalMap`は既存の回収条件（左端の配列長が区間数の2倍+64より大きい）を維持し、再挿入をこの操作に置き換えた。旧版は木を作り直すので、内部の形や乱数状態は新版と異なり得る。区間を管理する辞書は縮めない。RangeSet・OrderedMapに自動回収を追加していない。

## PyPyでの比較

2026-12-16、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16 / Python 3.10.14。CPU 0〜15、非専有。比較元は同一Unlicenseリポジトリの`61cfeb1672ed83309efb9bce32aa4c64ede81aca`。外部コード移植なし。旧libraryに同名の実装は見当たらなかった。

各5回の中央値、計100試行。単位はミリ秒。各試行は別processで直列、順序は固定seedでシャッフルし、両版とも同じ方法でModuleTypeに読み込む。対象操作中のJITは含める。事前の構築と削除、明示GC、結果照合は時間外。各条件の入力・出力hash一致に加え、期待する全要素または全区間・削除数・被覆長を照合した。[生データと比較source](../../verify/library_checker/benchmarks/comparisons/treap-compact.json)には実行順・全試行・環境・hashも収録。

整数をランダム順で挿入し、小さい順に削除した後の比較。「維持」は回収を行わない対照で、再追加しない条件では分岐・計時だけ。再挿入は旧版の`TreapSet(tree)`。

| 初期数、残数と計測対象 | 維持 | 再挿入 | compact |
| --- | ---: | ---: | ---: |
| 65536、32768 | 0.005 | 27.635 | 11.559 |
| 131072、1024 | 0.005 | 5.305 | 1.247 |
| 65536、0 | 0.013 | 0.046 | 0.075 |
| 65536、2048、回収直後に削除分を再追加 | 54.896 | 72.912 | 78.682 |

最後の条件でcompactは維持より約43%遅く、ピークRSSも約4.7 MiB増えた。空集合への回収は再挿入より約0.03ミリ秒遅い。131072枠から1024枠に縮めても、明示GC後のRSSは維持102.6 MiB、compact 108.5 MiB。配列長の削減をプロセス全体のメモリ削減とはみなさない。

IntervalMapは偶数座標から長さ1の区間を昇順に登録。先頭からの削除で回収を起こし、最後のeraseのみ計測した。RSSは入力と構築を含むprocess全体、単位KiB。ピークは計測直後、残留はその後に対象を生かして明示GCした時点なので前者を超えることがある。

| 条件 | 旧 ms | 新 ms | ピーク 旧 / 新 | 残留 旧 / 新 |
| --- | ---: | ---: | ---: | ---: |
| 65536枠、32736区間から1区間削除 | 28.860 | 9.416 | 105440 / 105416 | 102724 / 98180 |
| 65536区間から49152区間を一括削除 | 58.309 | 44.897 | 105444 / 105408 | 98300 / 98208 |
| 96枠、16区間から1区間削除 | 1.278 | 0.085 | 74624 / 74628 | 74792 / 74824 |
| 65536区間から16384区間削除、回収なし | 28.895 | 28.581 | 105248 / 105372 | 98300 / 98148 |

回収が発生する大きい2条件で約67%・23%短縮したので採用。回収なしの約1%差は改善とは扱わない。小さい条件の差にはJITの影響も含む。

## 再実行

対象版のリポジトリ直下で実行する。後の版から比較するときは比較scriptに`--revision`で対象commitを指定する。

```sh
pypy3 library_codex/benchmarks/compare_treap_compact.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/treap-compact.json
pypy3 -m pytest -q library_codex/verify/ordered_set/test_treap_set.py library_codex/verify/ordered_set/test_interval_map.py library_codex/verify/ordered_set/test_range_set.py library_codex/verify/ordered_set/test_ordered_map.py library_codex/verify/debug/test_debug_view.py
pypy3 library_codex/tools/check_library_checker.py test ordered_set --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py ordered_set --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```

Ordered Setは[公式37ケース](../../verify/library_checker/results/ordered_set.json)をローカルで通過し、[遅かった3ケース各5回](../../verify/library_checker/benchmarks/ordered_set.json)の最大中央値2.131秒、最大RSS 250244 KiB。提出用コードはcompactを含むが、この問題の解答は明示的に呼び出さない。公式入力での縮小の高速化、外部最速提出との比較、オンラインACを示すものではない。
