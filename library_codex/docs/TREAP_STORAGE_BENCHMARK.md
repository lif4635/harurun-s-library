# TreapSetの削除領域再利用

## 変更

削除済みノードの`parent`欄を空き領域の連結listとして使い、次の挿入で再利用する。追加の配列やノードobjectは作らず、空き領域の先頭IDだけを保持する。削除したkeyへの参照は解放する。挿入時には優先度を新しく生成するため、再利用しない版と乱数の消費順・論理的な木の形は変わらない。

配列長は累計挿入数ではなく、同時に存在した要素数の最大値に抑えられる。一度確保した配列自体は縮めない。探索、k番目、挿入・削除の期待計算量は変わらない。公開methodのsignatureと返り値も変更しない。内部配列のnode IDは削除後に再利用されるため、永続的な識別子として保持しない。

`RangeSet`・`OrderedMap`は依存するTreapを通じてこの変更を利用する。`IntervalMap`に既にある縮小時の再構築は残す。削除領域の再利用と、一度大きくなった配列の縮小は異なるため。

## 条件

- 2026-12-09、AMD Ryzen 7 3700X、WSL2 Ubuntu、PyPy 7.3.19 / Python 3.11.11。
- 比較前は`7fbf447ae4ac49a712e411206045dd886de2fe9a`。比較後のsource SHA-256、script SHA-256、全実測値は[JSON](../../verify/library_checker/benchmarks/comparisons/treap-storage.json)に保存。
- 各条件・各版5回、計80回。順序を固定seedで入れ替え、別processで直列実行。同じ入力と同じPyPyを使用する。
- 新旧ともsourceを`types.ModuleType`の名前空間で読み込む。時間は構築と操作、JITを含む。入力生成、source読込、起動、hashは除く。RSSはworker全体のピークで、入力保持も含む。
- JSONの`wallSeconds`には旧版の`git show`も含まれ、速度比較には使わない。
- 全試行の入力・出力hashを照合。直接Treapを使う条件では乱数状態も一致する。`IntervalMap`は旧版だけ定期再構築が起きるため、最終的な値とkeyを比較する。
- 外部実装やLibrary Checker最速提出との比較、オンライン提出は行っていない。対象の旧実装は同じリポジトリのsource（Unlicense）で、外部コードの移植はない。

## 結果

秒とRSSの中央値。RSSはMiBへ換算した値。

| 入力 | 変更前 秒 | 変更後 秒 | 変更前 RSS | 変更後 RSS | 配列長 前 → 後 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 空集合へ追加・削除20万回 | 0.1139 | 0.0240 | 147.4 | 110.4 | 200000 → 1 |
| 4096個を保持して最小を削除・末尾追加・k番目取得 | 0.3522 | 0.2816 | 130.0 | 100.4 | 200000 → 4096 |
| ランダム順に20万個追加のみ | 0.6285 | 0.5954 | 140.6 | 139.2 | 200000 → 200000 |
| ランダム順の20万個を構築後に全削除 | 1.2610 | 1.3294 | 140.7 | 141.2 | 200000 → 200000 |
| 疎なkeyの追加・削除・順位・後続検索20万操作 | 0.4787 | 0.4767 | 112.1 | 112.4 | 27033 → 4190 |
| RangeSetで同一区間を20万回追加 | 0.1345 | 0.0459 | 125.0 | 81.8 | 200000 → 1 |
| RangeSetで結合・中央削除20万回 | 0.5138 | 0.2650 | 220.1 | 85.9 | 600000 → 2 |
| IntervalMapで1区間を20万回上書き | 0.1201 | 0.1039 | 85.7 | 83.1 | 20 → 1 |

RangeSetの結合・分割では約48%短縮し、RSSは約134 MiB減った。保持数を制限したTreap更新でも約20%短縮したため採用する。一方、全削除では約5.4%遅くなり、確保済み配列も縮まない。疎な混在操作の時間はほぼ同等で、配列長が減ってもRSS差は小さい。追加のみの約5%差を、再利用による改善とは解釈しない。

## 再実行

```sh
pypy3 library_codex/benchmarks/compare_treap_storage.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/treap-storage.json
```

単体testは`verify/ordered_set/test_treap_set.py`。既存の5万操作の単純解照合を移し、親子関係・size・空き領域の網羅と非重複、比較可能な非整数key、key参照の解放、再挿入時の容量上限、独立processでのstandalone実行を検査する。RangeSetの分割・結合とOrderedMap・IntervalMapの利用も回帰検査する。

通常の差分検査はPyPyで266件成功・10件skip。全件testは繰り返していない。依存が変わったOrdered Setの提出コードは、公式37ケースをすべてローカル通過した。遅かった3ケースを各5回測定し、最大中央値1.968秒・測定中の最大RSS251.2 MiB。公式制限は10秒だが、メモリ制限は強制していない。以前の公式記録は別のPyPyなので、この数字から旧版との速度比は主張しない。

```sh
pypy3 library_codex/tools/check_library_checker.py test ordered_set --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py ordered_set --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```

全ケースの結果は[`results/ordered_set.json`](../../verify/library_checker/results/ordered_set.json)、反復測定は[`benchmarks/ordered_set.json`](../../verify/library_checker/benchmarks/ordered_set.json)に保存する。
