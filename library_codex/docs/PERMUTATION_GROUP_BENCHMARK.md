# 置換群の実装比較

2026-12-07測定。対象は`algorithm/PermutationGroup.py`の`simplify_permutation_subgroup`。

## 変更内容

旧版は生成元を検査するループと、生成元を取り込むループが分かれていた。1回だけ読めるiteratorを渡すと、検査で消費され、恒等置換だけの群を誤って返した。前回の記事ではlistに制限していた。

検査と取り込みを同じループへまとめた。generatorを直接渡せるようになり、全生成元を保存するためのO(K N)領域は不要になる。群の構築方式、list入力に対する代表の順序、signature、返り値は維持する。各置換は取り込み時にコピーし、入力listを変更しない。同じバッファを繰り返しyieldする入力も扱う。

不正な置換はその場で`ValueError`にする。iteratorはその置換まで消費され、巻き戻さない。各置換自体には長さNのlist・tupleなどの列を渡す。

## 比較条件

- 旧版: `e0c572870a5d83cb62fcd8135d6626d6873b23a2`。新版: この記録と同時に保存したsource。正確なsource hashは生データに含める。
- PyPy 7.3.19 / Python 3.11.11、WSL2 Linux、AMD Ryzen 7 3700X、CPU 2へ固定。
- 各条件5回、新しいprocessを直列に起動。旧・新とlist・streamの実行順を固定seedでシャッフルし、事前warmupはしない。
- 同じ入力生成器を使い、生成元の全内容と返却表のhashを照合。新旧とも`ModuleType`へsourceを読み込む。
- 時間は入力生成・必要なlist化・関数呼出しを含み、process起動・source取得・hash計算を除く。JITは含む。RSSはhash計算前までのprocess全体の最大値。
- 旧版へstreamを直接渡すと誤答になるため、streamの比較相手は旧版へ渡す前にlist化する正しい使い方。list条件は新旧ともlist化してから渡す。
- 外部の最速実装との比較やオンライン提出ではない。入力の生成・保持を含む比較で、群アルゴリズム自体の高速化率ではない。

## 時間とメモリ

各5回の中央値。時間は秒、RSSはMiB。

| 入力 | 旧list | 新list | 旧streamをlist化 | 新stream | 旧streamのRSS | 新streamのRSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| N=3、2生成元、500回呼出し | 0.0668 | 0.0661 | 0.0673 | 0.0652 | 81.9 | 81.9 |
| N=36、対称群の2生成元 | 0.1798 | 0.1763 | 0.1804 | 0.1760 | 83.6 | 83.5 |
| N=32、恒等置換10万個 | 0.1383 | 0.1162 | 0.1390 | 0.0817 | 115.4 | 81.2 |
| N=32、回転置換3万個 | 0.0723 | 0.0652 | 0.0712 | 0.0565 | 91.8 | 81.5 |

大量の生成元を順に読み込める場合は、入力の全件保持を避けられる。恒等置換10万個では、正しくlist化する旧版に対して約41%短縮・約34 MiB減。回転置換3万個では約21%短縮・約10 MiB減だった。

今回の4条件ではlist入力の中央値も悪化しなかった。ただし、小入力と生成元2個の差は数ミリ秒で、JITや測定の揺れを含む。対称群の新streamには0.219秒の試行があり、旧streamをlist化した5試行の最大0.189秒より遅かった。全試行・全入力で速くなる保証ではない。既にlistを持っている場合、その領域は解放されない。群構築が支配的な入力ではstream化による大きな効果を期待できず、保守的な計算量上界O(K N² + N⁶)も変わらない。

## 正しさと再実行

専用testではNが6以下のrandomな生成元について、list・iterator・generator、末尾省略の両設定を比較する。別のBFS全列挙で生成される群も照合する。空、N=1、不正な途中要素、再走査を拒否する入力、同じバッファをyieldする入力、記事の例、standalone codeも検査する。

```sh
PYTHONPATH=../../outputs/check-deps pypy3 -m pytest -q library_codex/verify/algorithm/test_permutation_group.py
taskset -c 2 pypy3 library_codex/benchmarks/compare_permutation_group.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/permutation-group-stream.json
```

[全80試行・環境・入力とsourceのhash](../../verify/library_checker/benchmarks/comparisons/permutation-group-stream.json)。より鋭い計算量評価と群構築本体の高速化は未実施。

## 作業配列の確保を減らす案

2026-12-08測定。生成元iterator対応後の`ee5b7d42a1b8114b3087f9157d9fd8f6849519e1`を基準に、内部の`insert`で逆置換計算に使う配列を変更した。公開実装へは採用しなかった。

- 遅延確保: 最初から`permutation[:]`を作らず、既存の代表と衝突して消去が必要になったときだけ配列を確保する。
- 共用: 関数の開始時に長さNの配列を1つ作り、全`insert`で再利用する。消去のたびに必要な先頭部分を上書きする。
- 対照: 同じ現行sourceをGit revisionと作業ファイルからそれぞれ読み込み、別processで測る。生データの`after_list`もこの時点では現行版と同一sourceで、新たな採用版ではない。

前節と同じPyPy・CPU・OSで、CPU 2固定、各条件5回、1 processずつ、事前warmupなし。入力生成・関数呼出し・JITを含み、source読込とhash計算を除く。すべてlist入力に揃えた。4方式・7入力の全140試行で、入力hashと返却表全体のhashが一致し、群の位数も各入力の既知の値と一致した。

各5回の時間中央値、単位は秒。

| 入力 | 現行版 | 同一sourceの対照 | 遅延確保 | 共用 |
| --- | ---: | ---: | ---: | ---: |
| N=3、500回呼出し | 0.1060 | 0.1209 | 0.0984 | 0.1002 |
| N=64、対称群の2生成元 | 4.9226 | 4.7528 | 4.6985 | 4.6706 |
| N=96、対称群の2生成元 | 46.7737 | 48.0693 | 47.9815 | 46.3884 |
| N=64、独立した32組の交換 | 0.0445 | 0.0455 | 0.0440 | 0.0456 |
| N=128、全体の回転1個 | 0.0306 | 0.0311 | 0.0316 | 0.0298 |
| N=32、恒等置換10万個 | 0.2044 | 0.2027 | 0.1908 | 0.2059 |
| N=32、回転置換3万個 | 0.1117 | 0.1155 | 0.1038 | 0.1112 |

共用はN=64の対称群で約5%短縮したが、N=96では1%弱に留まった。独立した交換と恒等置換多数では少し遅い。遅延確保は一部の入力で短縮したが、N=96の対称群と回転1個では遅くなった。同一sourceの対照にも数%から小入力で約14%の差があり、小さな差を安定した改善とは判断しない。RSS中央値の差はいずれも1 MiB未満だった。

この比較では、配列確保の変更だけで群構築の大きな負担を減らせないと判断し、実装を維持した。続けて、同じ代表の逆置換を衝突ごとに計算し直す箇所を調べた。保持領域が増えるため、速度とメモリの両方を比較した結果が次節。

```sh
taskset -c 2 pypy3 library_codex/benchmarks/compare_permutation_group.py --baseline ee5b7d42a1b8114b3087f9157d9fd8f6849519e1 --modes list --experiments lazy_scratch shared_scratch --cases small symmetric64 symmetric96 disjoint64 cyclic128 many_identity repeated_cycle --repeat 5 --output verify/library_checker/benchmarks/comparisons/permutation-group-scratch.json
```

[140試行の生データと候補sourceのhash](../../verify/library_checker/benchmarks/comparisons/permutation-group-scratch.json)。候補の生成方法は比較scriptへ残してある。N=96の各試行は約47秒かかるため、軽い確認では`--cases small symmetric64 disjoint64 cyclic128`に絞れる。前節とは測定日も実行時の揺れも異なるため、前節の時間と直接比較しない。

## 代表の逆置換を再利用する

2026-12-08に採用。比較元は`3f8bb0767cf1dd51ce0f17b5f2b36a878f7a9f3d`。旧版は、消去表の代表と衝突するたびにその逆置換を作り直していた。新版では代表を表へ入れるときに1回だけ計算し、同じ添字の別のlistへ保持する。次の段の表を作るときに逆置換の表も作り直し、過去の段のcacheは保持し続けない。

表に入れた代表は以後変更しないため、逆置換を再利用してよい。変化するのは消去中の候補だけで、その候補は入力置換のコピーか、新しく作った置換である。返却する代表の選択・順序・入力を変更しない性質・iterator対応・公開APIは維持する。保守的な時間上界O(K N² + N⁶)と追加領域O(N³)は変わらないが、保持する逆置換の分だけ領域の定数倍が増える。

PyPy 7.3.19 / Python 3.11.11、WSL2、Ryzen 7 3700X、CPU 2固定。新旧各5回を1 processずつ、固定seedで順序をシャッフルして実行。時間・RSSの測定範囲は前節と同じで、入力生成・JITを含み、source読込・hash計算を除く。7入力・全70試行で入力と返却表全体のhash、および既知の群の位数が一致した。

各5回の中央値。時間は秒、RSSはMiB。

| 入力 | 旧版 | 逆置換再利用 | 旧RSS | 新RSS |
| --- | ---: | ---: | ---: | ---: |
| N=3、500回呼出し | 0.0602 | 0.0623 | 82.4 | 83.0 |
| N=64、対称群の2生成元 | 3.1383 | 1.9338 | 101.7 | 103.5 |
| N=96、対称群の2生成元 | 30.3712 | 18.1739 | 105.4 | 107.8 |
| N=64、独立した32組の交換 | 0.0201 | 0.0216 | 82.0 | 81.9 |
| N=128、全体の回転1個 | 0.0157 | 0.0177 | 82.2 | 82.3 |
| N=32、恒等置換10万個 | 0.1142 | 0.1133 | 116.4 | 116.4 |
| N=32、回転置換3万個 | 0.0621 | 0.0587 | 91.9 | 91.9 |

対称群では約38〜40%短縮し、RSSは約1.9〜2.4 MiB増えた。一方、小さい群では逆置換を先に作る負担があり、独立した交換と回転1個は約7〜13%遅く、時間差は約1.5〜2.0ミリ秒だった。小さい入力での無条件な高速化や省メモリ化ではない。大きい対称群の改善を優先して採用したが、N=96でも約18秒かかり、大きなN全般へ使える実装になったわけではない。

専用testには、頂点をランダムに付け替えた独立交換群と3点対称群の直積を追加した。固定する点や段の長さが変わっても、BFS全列挙した群・軌道・代表の固定点と一致することを末尾省略の両設定で検査する。既存のNが7以下のrandom群、入力非破壊、1回だけ読める入力、不正入力、記事例、standalone codeのtestも使う。

```sh
PYTHONPATH=../../outputs/check-deps pypy3 -m pytest -q library_codex/verify/algorithm/test_permutation_group.py
taskset -c 2 pypy3 library_codex/benchmarks/compare_permutation_group.py --baseline 3f8bb0767cf1dd51ce0f17b5f2b36a878f7a9f3d --modes list --cases small symmetric64 symmetric96 disjoint64 cyclic128 many_identity repeated_cycle --repeat 5 --output verify/library_checker/benchmarks/comparisons/permutation-group-inverse.json
```

[全70試行・環境・入力とsourceのhash](../../verify/library_checker/benchmarks/comparisons/permutation-group-inverse.json)。前節の測定値とは直接比較せず、この節の同時期の新旧比較を使う。外部の最速実装との比較、オンライン提出、より鋭い計算量評価は未実施。

## 消去で固定済みの末尾を処理しない

2026-12-08に採用。逆置換再利用後の`8b794dd45c61b657dfea35faa9b424ea0c481d95`との比較。

消去は大きい添字から進める。添字pを処理するとき、候補と表の代表はどちらもpより大きい点を固定している。したがって、その逆置換も先頭p+1要素だけ保存すればよい。衝突時の合成は先頭p要素だけ計算し、p自身はpへ戻す。末尾はすでに正しい恒等写像なので書き直さない。置換であることから、先頭p+1要素の値がこの範囲を出ないことも保証される。

公開API、入力の非破壊、代表の選択と順序は維持する。返却する置換の長さは従来どおり`force_size_n`で決まり、内部cacheの省略とは独立。最悪計算量O(K N² + N⁶)時間・O(N³)領域は変わらない。

PyPy 7.3.19 / Python 3.11.11、WSL2、Ryzen 7 3700X、CPU 2固定。8入力、新旧各5回、計80試行を別processで直列に実行し、各組の順序は固定seedでシャッフルした。入力生成・呼出し・JITを計時し、process起動・source読込・hash計算は除く。RSSはhash計算前までのworker全体の最大値。全試行の入力・返却表のhashと既知の群の位数が一致した。

各5回の中央値。時間は秒、RSSはMiB。

| 入力 | 旧版 | 末尾省略 | 旧RSS | 新RSS |
| --- | ---: | ---: | ---: | ---: |
| N=3、500回呼出し | 0.0667 | 0.0632 | 83.4 | 82.8 |
| N=64、対称群の2生成元 | 1.9008 | 1.2331 | 104.4 | 103.6 |
| N=96、対称群の2生成元 | 17.7827 | 10.6139 | 108.0 | 107.8 |
| N=64、独立した32組の交換 | 0.0220 | 0.0204 | 82.3 | 82.2 |
| N=128、全体の回転1個 | 0.0166 | 0.0162 | 82.8 | 82.7 |
| N=32、恒等置換10万個 | 0.1108 | 0.1095 | 116.8 | 116.6 |
| N=32、回転置換3万個 | 0.0583 | 0.0576 | 92.4 | 92.3 |
| N=128、先頭32点だけの対称群 | 0.0810 | 0.0695 | 85.3 | 84.9 |

対称群N=64/96で約35〜40%短縮、先頭32点だけが動く入力で約14%短縮した。8入力の中央値では悪化はなかったが、恒等置換多数・回転置換多数の差は約1%であり、安定した改善とは断定しない。RSSの差も全入力で1 MiB未満で、大きな省メモリ化とは扱わない。前節の値と直接比較せず、今回の同条件の新旧を比較する。

専用testには、N=64で先頭4点の全置換だけを繰り返し与えるケースを追加した。独立のBFS全列挙と照合し、長い固定末尾、入力の非破壊、返却表の段ごとの大きさを`force_size_n`の両設定で検査する。既存のランダム群、付け替えた直積群、記事例とstandaloneの検査も維持する。

```sh
PYTHONPATH=../../outputs/check-deps pypy3 -m pytest -q library_codex/verify/algorithm/test_permutation_group.py
taskset -c 2 pypy3 library_codex/benchmarks/compare_permutation_group.py --baseline 8b794dd45c61b657dfea35faa9b424ea0c481d95 --modes list --cases small symmetric64 symmetric96 disjoint64 cyclic128 many_identity repeated_cycle prefix32_fixed128 --repeat 5 --output verify/library_checker/benchmarks/comparisons/permutation-group-prefix.json
```

[80試行の生データ・環境・hash](../../verify/library_checker/benchmarks/comparisons/permutation-group-prefix.json)。外部最速実装との比較、オンライン提出は行っていない。搬送する置換の組数や消去回数そのものは減らしておらず、大きなNへの適用限界は残る。
