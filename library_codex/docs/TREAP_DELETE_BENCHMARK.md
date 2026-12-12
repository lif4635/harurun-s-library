# TreapSetの削除時の回転削減

## 変更

従来は削除対象を葉になるまで回転させていた。左右両方に子がある間だけ優先度の小さい子を回転し、子が片方以下になったら、その子を親へ直接つなぐ。根の削除では子を新しい根にする。

片側の部分木は内部の順序・優先度・sizeが変わらないので、回転もsizeの再計算も不要。つなぎ替えた親から上だけsizeを更新する。削除したノードの左右を空にして、既存の空き領域連結へ戻す。

公開API、期待O(log N)の削除、乱数の消費順、配列の本数は変えない。一度増えた内部配列を縮める変更ではない。RangeSet・OrderedMap・IntervalMapは内部のTreapSetを通じて利用する。外部コードの移植はなく、比較元は同じリポジトリのUnlicenseの実装。

## 測定条件

- 2026-12-13、AMD Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16 / Python 3.10.14。
- 比較元は`aa7b75ef91a5a26bd230169ff83d0e6edd716225`。新旧を同じ入力・処理系で各5回、別processで直列測定し、順序を固定seedで入れ替える。
- 新旧とも`types.ModuleType`でsourceを読み込む。起動、source読込、入力生成、hash計算は時間から除く。JITは含む。RSSは入力を含むprocess全体のピーク。
- 通常8条件は構築と操作を測る。追加の4条件は20万要素の構築後に削除だけを測るが、RSSには構築も含む。構築時のJIT状態を引き継ぐ。
- 各試行の入力・最終出力のhashを照合。直接Treapを使う条件では乱数状態も比較する。各操作の正しさは別途単純解・構造検査で照合する。
- CPU affinityは0〜15で、専有環境ではない。`wallSeconds`には旧版の`git show`も入るため速度比較には使わない。
- ソース・scriptのhash、入力条件、実行順、各回の秒数とRSSは[通常8条件](../../verify/library_checker/benchmarks/comparisons/treap-delete.json)と[削除だけの4条件](../../verify/library_checker/benchmarks/comparisons/treap-delete-isolated.json)に保存する。
- 通常8条件はscript拡張前に測定した。その版は比較元commitに含まれる。拡張後も既存8条件の処理は変更していない。
- 外部実装・最速提出との比較、オンライン提出は行っていない。

## 結果

各5回の中央値。時間は秒、RSSはMiB。通常8条件と削除のみ4条件、合計120試行。

| 条件 | 変更前 秒 | 変更後 秒 | 変更前 RSS | 変更後 RSS |
| --- | ---: | ---: | ---: | ---: |
| 空集合へ追加・削除20万回 | 0.0331 | 0.0313 | 99.2 | 99.7 |
| 4096個を保持して最小削除・末尾追加・k番目 | 0.4443 | 0.3935 | 93.0 | 92.0 |
| 20万個の追加のみ | 1.2955 | 1.4085 | 140.6 | 138.8 |
| 20万個の構築とランダム順の全削除 | 2.5908 | 2.6447 | 140.7 | 141.1 |
| 疎なkeyの追加・削除・順位・後続検索 | 0.7808 | 0.7243 | 106.0 | 106.0 |
| RangeSetの同一区間への追加 | 0.0607 | 0.0599 | 73.7 | 73.6 |
| RangeSetの結合・中央削除 | 0.3357 | 0.3106 | 78.7 | 78.7 |
| IntervalMapの上書き | 0.1398 | 0.1361 | 75.5 | 74.8 |
| ランダム順の削除のみ | 1.1921 | 1.1207 | 140.7 | 134.2 |
| 最小からの削除のみ | 0.2290 | 0.1531 | 140.5 | 137.7 |
| 最大からの削除のみ | 0.1951 | 0.1580 | 139.7 | 138.4 |
| 根を選び続ける削除のみ | 1.7330 | 1.5861 | 140.1 | 140.0 |

片側の子しか持たない最小・最大の削除では約33%・19%短縮し、4096個を保つ更新は約11%、RangeSetの結合・分割は約7%短縮したため採用する。ランダム順の削除だけでは約6%、根の削除は約8%短縮した。保持する配列長は全条件で同じ。

一方、構築込みの全削除は約2%遅かった。処理を変更していない追加だけでも約9%遅く、実行時間のばらつきがある。構築込み全削除の範囲は変更前2.44〜3.32秒、変更後2.35〜3.32秒。全入力が速くなるとは扱わない。空集合への反復ではRSSが約0.5MiB増えた。RSSはPythonの割当・JIT・GCも含むので、配列の縮小や確実なメモリ削減とは解釈しない。

## 再実行

```sh
pypy3 library_codex/benchmarks/compare_treap_storage.py --baseline aa7b75ef91a5a26bd230169ff83d0e6edd716225 --cases empty_churn window insert_only delete_only mixed_sparse range_repeat range_split interval_map --repeat 5 --output verify/library_checker/benchmarks/comparisons/treap-delete.json
pypy3 library_codex/benchmarks/compare_treap_storage.py --baseline aa7b75ef91a5a26bd230169ff83d0e6edd716225 --cases delete_random delete_min delete_max delete_root --repeat 5 --output verify/library_checker/benchmarks/comparisons/treap-delete-isolated.json
```

## 回帰検査

専用test`verify/ordered_set/test_treap_set.py`で、5要素の挿入順120通り×削除順120通りを全列挙する。各削除後に集合内容、親子関係、heap順、部分木size、空き領域の網羅・非重複、乱数状態を確認する。片側だけの鎖で根・途中・葉を削除する6条件では回転を禁止し、削除領域を再利用した後も検査する。既存の5万回ランダム操作・記事例・単独bundle検査も残す。

PyPyでTreapSet・OrderedMap・RangeSet・IntervalMap・DebugViewの関連47 testが成功。Library CheckerのOrdered Setも公式37ケースすべてをローカルで通過した。

遅かった公式3ケースを各5回測定し、最大中央値3.484秒、測定中の最大RSS243.7MiBだった。全37ケースを反復測定したわけではない。メモリ制限の強制やオンライン提出は行っていない。過去の公式記録とは測定条件が揃わないため、新旧の速度差は上記の同一条件比較で判断する。[公式結果](../../verify/library_checker/results/ordered_set.json)と[反復測定](../../verify/library_checker/benchmarks/ordered_set.json)に生データを残す。

Windows CPython 3.12の`check_changed.py`は310件成功・10件skip。API・catalog・Library Checker提出コード・Codon索引の同期、説明品質、再帰監査も通過した。skipはCodon実機がない検査。PyPyの通常検査には既知のCodon生成表記差があるため、通常検査はWindows、実装の照合と測定はPyPyで行った。全件testは繰り返していない。

```sh
pypy3 -m pytest -q library_codex/verify/ordered_set/test_treap_set.py library_codex/verify/ordered_set/test_ordered_map.py library_codex/verify/ordered_set/test_range_set.py library_codex/verify/ordered_set/test_interval_map.py library_codex/verify/debug/test_debug_view.py
pypy3 library_codex/tools/check_library_checker.py test ordered_set --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py ordered_set --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```
