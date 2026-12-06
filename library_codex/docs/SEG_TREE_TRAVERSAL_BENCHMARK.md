# 子孫参照セグメント木・Keyboardの比較

## 区間分割のbit長計算を1回にする（2026-12-07）

`SegTreeTraversal.prod`で各ノードを選ぶ際のbit長計算を2回から1回にした。正の整数ではbit長が単調非減少なので、2つのbit長の最小値を取る代わりに、小さい整数を先に選んでそのbit長だけを求める。選択するノード、呼出し順、`merge`の回数は変わらない。

$$B(\min(a,b))=\min(B(a),B(b))\quad(a,b>0)$$

ここでBは整数のbit長。ループ内では右端のlowbitと未処理区間長がともに正となる。空区間ではこの計算を行わない。公開API・計算量・構築・更新・保存形式は変更せず、追加配列やノードobjectも作らない。外部実装の新たな移植ではなく、既存の式の同値変形。

### 汎用classの区間取得

基準版はmain `3ef3902ce106b772b8b5baf2dd1d4c9ca1d5b438`。PyPy 7.3.19 / Python 3.11.11、WSL2、Ryzen 7 3700X。同じ読み込み方法の新旧classを別processで各5回実行し、順序を交互にする。warmup・CPU固定・OS負荷の隔離なし。

`compare_traversal_queries.py`はN=262144の整数列に20万回の取得を行う。全回答を独立した累積和と比較する。構築と取得を別々に測り、以下は取得部分のみの中央値。起動・source読込・入力生成・正解計算・答え照合は時間に含めず、取得中のJITは含む。RSSは除外した処理も含む子process全体の最大値。

| 区間 | 変更前 | 変更後 | 変更前RSS | 変更後RSS |
|---|---:|---:|---:|---:|
| ランダムな半開区間 | 0.072388秒 | 0.054173秒 | 114936 KiB | 114880 KiB |
| 2の冪の長さ・整列した区間 | 0.019538秒 | 0.018314秒 | 114832 KiB | 114816 KiB |
| 1要素 | 0.021299秒 | 0.019775秒 | 115620 KiB | 115632 KiB |
| 列全体 | 0.013204秒 | 0.012276秒 | 126048 KiB | 126004 KiB |
| 空区間 | 0.002134秒 | 0.002334秒 | 115664 KiB | 115680 KiB |

ランダム区間の取得は約25%短縮。他の空でない区間は約6〜7%短縮した。空区間は変更行を通らないが、約0.2ミリ秒遅い中央値となった。絶対時間が短く実行時の揺れも含むため、全入力・すべての`merge`でこの比率になるとは扱わない。通常の区間和にこのclassを推奨する比較でもなく、走査部分の負担を分離するための軽い演算である。

### Keyboardの提出コード全体

800万文字・20万操作の6種類を、新旧の単独コードで各5回比較した。入力生成を除き、起動・JIT・入出力・終了を含む時間。更新と取得は半分ずつ。前日の数字数による冪表削減は両方に含まれ、今回の比較では変えていない。

| 入力 | 変更前 | 変更後 | 時間の変化 | 変更前RSS | 変更後RSS |
|---|---:|---:|---:|---:|---:|
| mixed | 1.613540秒 | 1.649688秒 | +2.2% | 342136 KiB | 342072 KiB |
| digits | 0.993269秒 | 0.910560秒 | -8.3% | 349636 KiB | 349576 KiB |
| cancellation | 2.037920秒 | 1.994125秒 | -2.1% | 341752 KiB | 341796 KiB |
| deletion_heavy | 0.752486秒 | 0.713690秒 | -5.2% | 315584 KiB | 315220 KiB |
| deletion_runs | 0.869701秒 | 0.825934秒 | -5.0% | 327268 KiB | 327128 KiB |
| all_backspace | 0.651322秒 | 0.635521秒 | -2.4% | 311296 KiB | 311212 KiB |

mixedは約2.2%遅く、残る5種類は約2.1〜8.3%短縮した。全入力での高速化ではない。RSS差はすべて1 MiB未満で、構造的なメモリ削減とは扱わない。

1000文字・2000操作も各5回比較した。

| 入力 | 変更前 | 変更後 | 変更前RSS | 変更後RSS |
|---|---:|---:|---:|---:|
| cancellation | 0.108959秒 | 0.122302秒 | 71528 KiB | 71276 KiB |
| all_backspace | 0.077855秒 | 0.089601秒 | 69968 KiB | 69976 KiB |

小入力は約12〜13ミリ秒、約12〜15%遅かった。これは前日の変更からさらに測った差で、以前の小入力悪化が解消したという結果ではない。JIT等を含む全体時間であり、差を特定の命令だけへ帰属させない。追加の分岐・状態を増やさず、大きい入力と汎用classの走査で改善が見られたため採用するが、小入力は引き続き課題。

### 記録・再実行

- 汎用class50回: `verify/library_checker/benchmarks/comparisons/traversal-single-bitlength-queries.json`。
- Keyboard大入力60回・小入力20回: `keyboard-single-bitlength-{case}.json`と`keyboard-single-bitlength-small-{case}.json`。
- 先行するcancellation各3回の試行6回: `keyboard-single-bitlength-probe.json`。中央値は1.961624 → 1.889323秒、RSS341696 → 341876 KiB。本比較へ混ぜて集計しない。
- 合計136回。基準Git版、実際のsource・入力・出力のhash、環境、各回の時間とRSSをJSONに保存した。

Keyboardの大入力の期待値はimport版で作るため独立oracleではない。独立な文字列処理、非可換な結合、境界条件は専用testで確認する。区間分解には標準の左右走査を使う比較器を追加し、正確なノード列が右から左の同じ順になることも確認した。公式全ケース、オンラインAC、C++上位提出との比較ではない。

```sh
pypy3 verify/atcoder/build_keyboard.py
pypy3 -m library_codex.benchmarks.compare_traversal_queries --base 3ef3902ce106b772b8b5baf2dd1d4c9ca1d5b438 --output verify/library_checker/benchmarks/comparisons/traversal-single-bitlength-queries.json
pypy3 -m verify.atcoder.benchmark_keyboard --base 3ef3902ce106b772b8b5baf2dd1d4c9ca1d5b438 --case cancellation --repeat 5 --output verify/library_checker/benchmarks/comparisons/keyboard-single-bitlength-cancellation.json
pypy3 -m verify.atcoder.benchmark_keyboard --base 3ef3902ce106b772b8b5baf2dd1d4c9ca1d5b438 --n 1000 --q 2000 --case cancellation --repeat 5 --output verify/library_checker/benchmarks/comparisons/keyboard-single-bitlength-small-cancellation.json
```

他の入力は`--case`と出力名を変える。比較器を変更した場合も専用testが差分検査へ選ばれる。全ライブラリのfull検査やCodon実機検証は今回の対象外。

通常の差分検査は349 passed、10 skipped。skipはCodon実機検証で、今回のPyPy比較ではない。API文書、catalog、単独コード、Codon配布manifestの同期と説明監査も成功した。catalogは変更した1件のみ再解析した。

## 数字の個数を使った冪表の削減（2026-12-06）

`Keyboard`の10の冪表を、文字列全長ではなく、初期列にある数字の個数に最大256項の余裕を加えた範囲で構築する。上限は文字列長。更新で数字が増え、表を超えるときだけ1項を追加する。`B`で削除した後の残存桁数ではなく、元の文字列に含まれる数字の個数を保持する。どの区間に残る数字もこの個数以下なので、全区間の結合に十分な表になる。

結合処理・区間走査・公開`SegTreeTraversal`は変更しない。数字数は`Keyboard`全体で整数1個を持つだけで、ノードごとのobjectは増やさない。表を縮めず、更新時の拡張は償却O(1)。`array.append`の再確保が起きる1回は表の長さに比例するため、Keyboard例の更新は償却O(log² N)。通常の`SegTreeTraversal.set`自体の計算量には影響しない。

256は初期表の直後への追加で再確保を起こしにくくするための余裕で、最適な値を探索した結果ではない。数字だけの入力では従来と同じ長さの表を用意する。

### 同条件比較

基準版はmain `51306ba7144dc5f56ca31f1fdba0efd871b9f171`のclass版。以前の3関数版ではない。`benchmark_keyboard.py --base`を追加し、指定したGit版の単独コードと作業中の単独コードを比較できるようにした。

PyPy 7.3.19 / Python 3.11.11、WSL2、Ryzen 7 3700X。各5回を新しいprocessで直列実行し、順序を交互にする。時間は起動・JIT・入出力・終了込み。入力生成は除外し、RSSは子processの最大常駐メモリ。CPU固定・warmup・OS負荷の隔離は行っていない。以下は時間とRSSの中央値。

大入力は800万文字・20万操作、更新と区間取得が半分ずつ。入力の6種類は既存の固定seed生成器と同じ。

| 入力 | 変更前 | 変更後 | 時間の変化 | 変更前RSS | 変更後RSS |
|---|---:|---:|---:|---:|---:|
| mixed | 1.574299秒 | 1.581378秒 | +0.4% | 351608 KiB | 342216 KiB |
| digits | 0.975634秒 | 0.951513秒 | -2.5% | 349184 KiB | 349592 KiB |
| cancellation | 1.980987秒 | 1.997882秒 | +0.9% | 352360 KiB | 341724 KiB |
| deletion_heavy | 0.736916秒 | 0.703934秒 | -4.5% | 343672 KiB | 315608 KiB |
| deletion_runs | 0.841333秒 | 0.810749秒 | -3.6% | 347636 KiB | 327280 KiB |
| all_backspace | 0.655823秒 | 0.632492秒 | -3.6% | 342524 KiB | 311320 KiB |

削除中心の3ケースは約3.6〜4.5%短縮し、RSS中央値は約20〜30 MiB減った。mixed・cancellationは約0.4〜0.9%遅く、digitsのRSSは約0.4 MiB増えた。細かい時間差は実行時の揺れを含む。全入力で速くなる変更ではなく、Bが多いときの表と前計算の削減を主な採用理由とする。

1000文字・2000操作の小入力も各5回測った。

| 入力 | 変更前 | 変更後 | 変更前RSS | 変更後RSS |
|---|---:|---:|---:|---:|
| cancellation | 0.103914秒 | 0.117953秒 | 71148 KiB | 71520 KiB |
| all_backspace | 0.076079秒 | 0.087519秒 | 70348 KiB | 70056 KiB |

小入力は約11〜14ミリ秒、約13.5〜15.0%遅かった。更新時の個数管理を含む変更全体の比較であり、遅くなった時間を特定の命令だけへ帰属させてはいない。小入力の負担を減らす余地は残る。

大入力60回・小入力20回すべてで全出力を照合した。大入力の期待値はimport版Keyboardで作るため、独立な正当性確認ではない。独立な文字列処理との比較は専用testで行う。公式全ケース・オンラインAC・上位提出との比較は今回行っていない。

生データは`verify/library_checker/benchmarks/comparisons/keyboard-digit-powers-{case}.json`、小入力は`keyboard-digit-powers-small-{case}.json`。実行環境、基準Git版、入力・全出力・sourceのhash、各回の時間とRSSを残した。

### 試して採用しなかった形

同じcancellationの最大入力を各3回、基準版と交互に測った。下表の時間・RSSはそれぞれの組の中央値。異なる組の絶対時間同士から優劣を計算しない。

| 案 | 基準版 | 候補 | 基準版RSS | 候補RSS |
|---|---:|---:|---:|---:|
| 空文字列の連結・0からの連結で剰余を省く | 1.886703秒 | 1.946938秒 | 352328 KiB | 352968 KiB |
| mergeごとに必要な指数を調べて冪表を伸ばす | 1.900062秒 | 2.005139秒 | 352324 KiB | 340440 KiB |
| 数字の個数を上限とするが初期の余裕を置かない | 2.052134秒 | 1.932856秒 | 352264 KiB | 351360 KiB |

最初の2案はこの比較で約3.2%、約5.5%遅く、不採用。3案目の方針は使うが、採用版には上記の余裕を加えた。余裕0と256を同じ組で直接比較したわけではなく、最適性は主張しない。

- [空の連結を省く案](../../verify/library_checker/benchmarks/comparisons/keyboard-empty-prefix-probe.json)
- [merge内で表を伸ばす案](../../verify/library_checker/benchmarks/comparisons/keyboard-lazy-powers-probe.json)
- [初期の余裕なし](../../verify/library_checker/benchmarks/comparisons/keyboard-digit-powers-probe.json)

各案の差分は`benchmarks/experiments/keyboard_{empty_prefix,lazy_powers,digit_powers}.patch`に残した。testでは基準版へ差分を適用し、変更後のsourceと依存のhashが各記録と一致することを検査する。今回の試行は合計98回で、いずれも全出力が一致した。

### 継続検証

全Bから数字だけの列へ更新し、その後全Bへ戻すtestを追加した。長さ0・1・7・257・513で、初期の余裕の境界、1項ずつの拡張、表を縮めないこと、不正な更新で状態が変わらないこと、列全体と各接頭区間の取得結果を確認する。保存済み単独コードとの同期検査も維持する。

Keyboardのdriver・生成器・比較器だけを変更した場合も、差分検査が専用testを選ぶようにした。基準Git版の取得と交互の実行順は小さい入力で検査する。Git履歴がない配布ZIPでは、基準版を必要とするtestだけをskipする。

`check_changed.py`は292 passed。catalogは記事を変更した1件だけ再生成し、単独コード・catalog・Codon配布物の同期と説明監査も成功した。公開API・Library Checkerの解答は変えていないため、その公式ケースは再実行していない。全ライブラリのfull検査とCodon実機検証も行っていない。

```sh
pypy3 verify/atcoder/build_keyboard.py
pypy3 -m pytest -q library_codex/verify/segment_tree/test_seg_tree_traversal.py library_codex/verify/test_keyboard_benchmark.py
pypy3 -m verify.atcoder.benchmark_keyboard --case deletion_heavy --base 51306ba7144dc5f56ca31f1fdba0efd871b9f171 --repeat 5 --output verify/library_checker/benchmarks/comparisons/keyboard-digit-powers-deletion_heavy.json
pypy3 -m verify.atcoder.benchmark_keyboard --n 1000 --q 2000 --case cancellation --base 51306ba7144dc5f56ca31f1fdba0efd871b9f171 --repeat 5 --output verify/library_checker/benchmarks/comparisons/keyboard-digit-powers-small-cancellation.json
```

他の入力は`--case`と出力名を変える。基準版はGitから取得し、比較対象側は作業中の提出コードを使うため、必ず先に`build_keyboard.py`を実行する。

## 削除中心入力の追加検証（2026-12-04）

前回の`cancellation`は数字のほうが多いため、削除中心の入力を3種類追加した。公開API・Keyboard・提出コードは変更していない。

- `deletion_heavy`: 初期文字と更新文字を、数字10%・B90%の分布から選ぶ。
- `deletion_runs`: 数字32個・B63個を繰り返す。更新文字は数字10%・B90%。
- `all_backspace`: 初期列はすべてB。更新では数字も10%含め、全削除状態からの復帰も調べる。
- `cancellation`: 以前と同じ数字63個・B32個の初期列、数字とBが半々の更新。同じ環境で再測定する対照入力。

各入力は固定seed、800万文字・20万操作で、更新と区間取得を半分ずつ含む。区間は空でない半開区間。小規模の専用testでは空区間も確認する。

PyPy 7.3.19 / Python 3.11.11、WSL2 Linux、Ryzen 7 3700X。新旧の単独提出コードを各5回、順番を交互に反転して直列実行する。起動・JIT・入出力・終了を含み、入力生成は含めない。事前warmupなし。今回もPyPyのCPU affinity APIがなくCPU固定はしていない。OS全体の負荷は隔離していないため、細かい差を普遍的な速度差とは扱わない。

旧版は下記の保存済み3関数版、現行版はmain `8a6187701c30c6b1fb7877ba3d861a7b29f1d7e4`のclass版。計測器・入力生成器には今回の変更があるため、実際のファイルSHA-256も各JSONへ記録する。最大入力の全出力を照合するが、その期待値は現行Keyboardで生成する。独立した正当性確認は、小さい入力の単純な文字列処理との比較が担当する。公式全ケース・オンライン提出・上位提出比較ではない。

生データは`verify/library_checker/benchmarks/comparisons/keyboard-{case}.json`。入力・出力・実行コード・入力生成器のSHA-256、各回の時間とRSS、実行環境を収録する。以前のPyPy 7.3.16の記録と混ぜて速度比を計算しない。

各5回の中央値。正の時間差はclass版のほうが遅い。

| 入力 | 旧版 | class版 | 時間の変化 | 旧版RSS | class版RSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| deletion_heavy | 0.712秒 | 0.775秒 | +8.8% | 335.08 MiB | 335.58 MiB |
| deletion_runs | 0.824秒 | 0.863秒 | +4.8% | 339.55 MiB | 339.44 MiB |
| all_backspace | 0.677秒 | 0.676秒 | -0.2% | 334.51 MiB | 334.56 MiB |
| cancellation | 2.006秒 | 2.136秒 | +6.5% | 342.80 MiB | 344.08 MiB |

削除中心の入力では、残る桁を探す前に全削除と判定できる結合が多い。今回の入力では数字が多い`cancellation`より速かったが、削除率だけで最悪時間を保証するものではない。新旧の差は最大約0.13秒、RSSの差は最大約1.28 MiB。class版が全面的に速いとは言えず、使いやすいAPIは維持したまま結合・更新の定数倍を改善する課題として残す。この検証では実装の置き換えや高速化の採用は行っていない。

追加した15組の状態遷移testでは、新旧両方を独立した文字列処理と比較する。更新中の全体集約、指定区間、最後の全半開区間（空区間を含む）を検査する。専用testは39件成功。通常の差分検査は関連する149件が成功し、catalog・Codon配布物・Library Checker提出コードの同期検査も成功した。全ライブラリのtestを再実行した結果ではない。

変更は計測器・test・比較記録だけで、公開source、API説明、catalog、配布コードは不変。サイトに反映する内容はないため、再生成・再公開は行わない。

再実行はリポジトリ直下で、次の比較を1種類ずつ行う。`--case`を上記4種類へ変更する。

```sh
pypy3 -m pytest -q library_codex/verify/segment_tree/test_seg_tree_traversal.py
pypy3 -m verify.atcoder.benchmark_keyboard --case deletion_heavy --compare --repeat 5 --output verify/library_checker/benchmarks/comparisons/keyboard-deletion_heavy.json
```

## 比較対象

- 旧版: `build`・`update`・`fold`を使うKeyboard。mainの`92129db27f2554b13747b6ea91a88d58ddb64db8`時点の単独提出コードを`benchmarks/experiments/keyboard_functions.py`へ保存した。
- class版: `SegTreeTraversal(merge, identity, values)`を内部に持つKeyboard。同じmergeを構築・更新・区間取得で使う。
- 両方ともノードごとのobjectを保持せず、32bit整数配列と10の冪の表を使う。class版のstorageは木全体に1個だけ作る。

## 測定条件

PyPy 7.3.16 / Python 3.10.14、WSL Linux、Ryzen 7 3700X。同じ環境で1 processずつ実行し、各回を新しいprocessにした。事前warmupなし。各組の実行順は交互に反転する。このPyPyは`os.sched_setaffinity`に対応しておらず、CPU固定は行えていない（記録のaffinityはnull）。OS全体の負荷も隔離していない。実行環境・ソースと入力のSHA-256・各回の値はJSONに保存している。

N=8,000,000、Q=200,000。更新と区間取得を半分ずつ含む固定seedの独自入力で、公式の全ケース検証やオンラインACではない。

- mixed: 数字とBを混ぜた初期列。
- digits: 初期列は数字のみ。操作列にはBへの更新もある。
- cancellation: 数字63個とB32個を繰り返す初期列。子孫へ降りる結合が多い。

全出力を期待値と比較し、新旧の出力SHA-256も一致した。独立した単純解との比較は小規模randomized testで行う。最大入力の期待値生成はclass版であり、それ自体を独立oracleとは扱わない。

## 提出コード全体

入力生成を除き、起動・JIT・標準入出力・終了を含む。各5回の中央値。RSSは子process自身の最大常駐メモリの中央値。

| 入力 | 旧版 | class版 | 時間の変化 | 旧版RSS | class版RSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| mixed | 2.078秒 | 1.940秒 | -6.6% | 334.3 MiB | 335.5 MiB |
| digits | 1.212秒 | 1.203秒 | -0.8% | 333.4 MiB | 333.6 MiB |
| cancellation | 2.056秒 | 2.175秒 | +5.8% | 335.6 MiB | 337.1 MiB |

class版は全入力で速くなるわけではない。cancellationでは約0.12秒遅く、RSSは最大約1.5 MiB増えた。測定値には実行ごとの揺れがあり、差のすべてをclassの呼出し費用とは断定しない。利用側の構築・更新管理と重複した結合処理を減らす代わりの、小さいがゼロではない費用として記録する。

記録は`benchmarks/results/keyboard_class_standalone_mixed.json`、`keyboard_class_standalone_digits.json`、`keyboard_class_standalone_cancellation.json`。

## 構築と操作の内訳

`benchmarks/results/seg_tree_traversal_class_large.json`は、入力生成後の構築と操作を別々に計測する。起動・入出力は時間に含めず、RSSには入力生成も含むため、上のRSSと直接比較しない。

同じ最大規模で各5回。合計時間の中央値は、旧版からclass版へmixedが1.506→1.538秒、digitsが0.887→0.941秒、cancellationが2.145→2.245秒。こちらでも全面的な高速化とはいえない。子孫参照が不要な結合は、先頭部分を探すループへ入らず保存済みの値を使う。

## 再測定

リポジトリ直下で実行する。1 processずつ測る。

```sh
pypy3 verify/atcoder/build_keyboard.py
pypy3 -m pytest -q library_codex/verify/segment_tree/test_seg_tree_traversal.py
pypy3 -m library_codex.benchmarks.seg_tree_traversal --n 8000000 --q 200000 --repeat 5 --output library_codex/benchmarks/results/seg_tree_traversal_class_large.json
pypy3 -m verify.atcoder.benchmark_keyboard --case mixed --compare --repeat 5 --output library_codex/benchmarks/results/keyboard_class_standalone_mixed.json
pypy3 -m verify.atcoder.benchmark_keyboard --case digits --compare --repeat 5 --output library_codex/benchmarks/results/keyboard_class_standalone_digits.json
pypy3 -m verify.atcoder.benchmark_keyboard --case cancellation --compare --repeat 5 --output library_codex/benchmarks/results/keyboard_class_standalone_cancellation.json
```

## class化前の測定記録

以下は3関数版を採用した時点の記録。現在のAPIや現在の測定結果とは区別する。

2026-10-25測定。共通関数は`segment_tree/SegTreeTraversal.py`、利用例は`verify/atcoder/abc434_g.py`。通常の`SegTree`は変更していない。

### 比較条件

- PyPy 7.3.16 / Python 3.10.14、WSL2 Linux、CPU 2へ固定して逐次実行。
- 各回を新しいprocessで実行し、事前warmupなし。JIT時間を含む。
- 小規模比較は20万文字・3万操作、更新と取得を交互に実施。各候補3回の中央値。
- `mixed`は数字とBをほぼ同数、`digits`は数字のみで構築後にBを含む更新、`cancellation`は63桁と32個のBの繰り返しから開始する。
- 時間は構築と全操作の合計。入力生成・Pythonの起動・標準入出力は除く。RSSは入力生成を含むprocess全体の最大値。
- 同じseed・入力hash・結果checksumを照合。小さいケースの正しさは別途、単純な末尾削除と比較する。
- OS全体の負荷は隔離していない。細かい差はJITと実行時の揺れも含む。

### 区間走査と保存形式

| 方式 | mixed | digits | cancellation |
| --- | ---: | ---: | ---: |
| 共通関数・右端から直接切り出す方式 | 0.160秒 | 0.110秒 | 0.188秒 |
| 同じ走査をKeyboard.prodへ直接記述 | 0.176秒 | 0.104秒 | 0.214秒 |
| 左側ノードを一時listへ積む方式 | 0.209秒 | 0.154秒 | 0.264秒 |
| 直接切り出す方式・保存配列をlist化 | 0.191秒 | 0.126秒 | 0.258秒 |

右端から最大の整列済み区間を切り出す方式を採用した。`fold`自体はO(1)追加メモリで、callbackへ渡すのは実在するノードの整数添字だけ。直接記述との差はこの測定では小さく、共通化による一貫した大幅な悪化は見られなかった。あらゆるcallbackで同じ速度になる保証ではない。

Keyboardでは`array("I")`に個数・長さ・値を別々に保存する。ノードごとのclassやtupleを避け、内部ノードには左から残った数値をキャッシュする。逆数の表と再帰呼出しを使わず、必要な先頭桁だけを一方の子へ降りて求める。

[比較の生データ](../benchmarks/results/seg_tree_traversal_comparison.json)には全36試行、RSS、入力・source hash、環境情報を保存した。初期の探索記録は`seg_tree_traversal.json`、採用直後の確認は`seg_tree_traversal_selected.json`に残している。初期記録の`shared`は一時list方式であり、採用後の`shared`とは異なる。

### 上限サイズと提出コード

800万文字・20万操作で共通版と直接記述版を1回ずつ比較した。構築と操作の合計は、繰り返し相殺入力で2.084秒 / 1.986秒、数字中心入力で1.066秒 / 1.086秒。これは反復平均ではなく1回の測定。[生データ](../benchmarks/results/seg_tree_traversal_large.json)

さらに、依存を展開した`abc434_g_standalone.py`を隔離processで3回実行した。

- 入力は800万文字・20万操作の独自の繰り返し相殺ケース。
- 起動・JIT・標準入力の解析・標準出力をすべて含む。
- 2.451 / 2.339 / 2.465秒、中央値2.451秒。
- 最大RSSは343696 KiB、約335.6 MiB。
- 出力全文をimport版と照合した。大規模ケースの比較相手は同じアルゴリズムであり、独立した正当性検査は小さい入力の単純解比較が担当する。

[提出コードの測定記録](../benchmarks/results/keyboard_standalone.json)

公式ケース全件・オンライン提出は未実施。この測定だけからAtCoderでのACや3秒以内を保証しない。

### 再実行

リポジトリ直下で実行する。ベンチマークはLinux/WSL向け。WSL内の別のcheckoutを更新する必要はない。

```sh
pypy3 verify/atcoder/build_keyboard.py
pypy3 -m pytest -q library_codex/verify/segment_tree/test_seg_tree_traversal.py
taskset -c 2 pypy3 -m library_codex.benchmarks.seg_tree_traversal --variants shared inline stack lists --output library_codex/benchmarks/results/seg_tree_traversal_comparison.json
taskset -c 2 pypy3 -m verify.atcoder.benchmark_keyboard --output library_codex/benchmarks/results/keyboard_standalone.json
```

`build_keyboard.py --check`で保存済み提出コードとsourceの同期を検査できる。この検査は専用pytestにも含まれる。
