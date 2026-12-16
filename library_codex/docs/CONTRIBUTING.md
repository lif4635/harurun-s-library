# 実装を追加・変更するときの手引き

この文書は、今後moduleが増えても今回までに整えた品質を崩さないための作業手順です。判断に迷ったときは「提出コードへそのまま貼れて、API表だけを読んだ人が正しく使えるか」を基準にします。

ページの文章、数式、見た目、分類については[ライブラリページの作成ルール](PAGE_CONTENT_GUIDE.md)も正本として確認します。

## 1. 追加前に置き場所を決める

まず既存moduleを検索し、同じ目的・同じ内部表現の機能がないか確認します。

問題の解答を実装する途中で、ほかの問題でも使える処理が見つかった場合も同じ基準でライブラリへ切り出します。既存APIへ自然に追加できる場合はそちらへまとめ、問題固有の入出力・制約変換だけをdriverへ残します。切り出した機能には単純解との比較test、返り値と計算量の説明、使用例を用意します。

- 単独で選べる別のアルゴリズムやデータ構造は、目的が分かる名前の別fileに置く。
- 同じデータ表現を共有する基本操作、forward/inverse、min/maxのような同じfamilyは同じfileでよい。
- `Advanced*`、`Extras`、`Collections`のように中身を予測できない寄せ集めを作らない。
- 通常版、lazy版、dual版など、constructor・制約・計算量が異なるものは分ける。
- 版番号付きfileや、古い名前を残すだけのalias moduleで衝突を避けない。
- sourceの置き場所は「実装技法」ではなく、利用者が探す目的で決める。たとえば通常畳み込み、GCD/LCM畳み込み、bitwise畳み込み、FPSを同じ分類へ集めない。
- 1カテゴリが20 modulesを超える前に、用途の違いが分かるカテゴリへ分ける。カテゴリ定義は`tools/category_config.py`を正本とし、source・APIリファレンス・サイトの分類を同時に更新する。

詳しい境界の例は[モジュール境界の方針](MODULE_BOUNDARIES.md)を参照します。

## 2. 公開APIを決める

競技中に頻繁に書く名前は、短く標準的なものを優先します。長い説明的な名前しかない状態や、同じ処理の別名が複数ある状態を避けます。

- Pythonや競技プログラミングで一般的な`get`、`set`、`add`、`prod`、`sum`などを優先する。
- 元の`library`に広く使っていた自然な名前があれば、意味と引数順を確認したうえで優先する。たとえば組合せ表は`Comb`、二項係数は`C`とする。
- `library`の既存機能を整備するときは、その公開APIを基準にする。名前だけでなく、キーワード引数名、引数順、返り値の形式、探索失敗時の値、区間の境界、演算順を照合し、同じ呼出し方を回帰testへ残す。返り値は元と一致するだけで正しいと扱わず、定義・単純解でも検証する。変更が必要なら先に差と理由を示し、別名wrapperで隠さない。意図的に合意した仕様変更や元実装の不具合は無条件に戻さない。
- `lis`、`scc`、`msb_index`、`lsb_index`のように競技プログラミングで定着した略称は使ってよい。独自の頭字語は作らない。
- module名ですでに明らかな語を関数名で繰り返さない。入力形式など、呼び分けに必要な情報は残す。
- 既存APIと意味や引数順を揃える。違う場合は理由を明記する。
- `op`を受け取るAPIは、`op(current, value)`か`op(value, current)`かを明記する。
- 添字は原則0-indexed、区間は原則半開区間`[l, r)`とする。
- 互換性目的でaliasが本当に必要な場合は、期限と削除条件をissueまたは文書へ残す。

## 3. 実装する

- `library_codex`を正本として実装する。元の`library`は着想や便利な挙動を探す資料として使う。
- PyPyでの実行速度を意識し、hot loopの一時objectやmethod lookupを増やしすぎない。
- trie・平衡二分探索木は定数倍を特に重視する。ノード数、要素ごとのobject、一時配列、関数呼出し、削除後の領域再利用を確認する。変更前後をPyPyで計測し、時間とメモリを両方比較する。挿入・削除・検索の混在、重複、疎なキー、偏ったキーを含む再利用可能なbenchmarkを残す。モノイドなどの追加機能を使わない通常操作へ不要な負担を加えない。
- 頂点・辺・nodeなどを入力数に比例して保持する場合、class instanceや空listを要素ごとに作る前に、整数IDと平坦なlist・`bytearray`・CSR形式で表せないか検討する。親のclassから整数IDで十分に操作できる場合、要素ごとのclassやviewを追加しない。
- 原則として再帰を使わない。深い木・グラフでも入力サイズでstack overflowしない形にする。
- デバッグや説明だけのために、通常操作へ無視できない常駐メモリや更新時間を追加しない。
- 外部packageへ依存せず、標準libraryと`library_codex`内の明示的なimportで完結させる。

速さを理由に意味が変わる最適化は入れません。複数の実装方式が必要なら、適用条件をconstructorまたは別classとして明示します。

## 4. 利用者向けの記事を書く

READMEは現在の使い方と情報の置き場所を案内します。更新時には変更された使い方を直し、「何件追加した」「前回高速化した」といった報告を追記しません。APIの詳細は各モジュールの説明、測定条件・結果は比較記録へ置きます。比較記録は[索引](BENCHMARKS.md)から用途別に辿れるようにします。

モジュール概要の補足は`tools/api_metadata.py`の`MODULE_OVERVIEWS`へ置きます。API生成はREADMEの一覧表に依存しません。新規モジュールは冒頭のdocstringと記事を基本とし、概要を重複登録する必要はありません。

新しい公開moduleには、sourceと同じcategory・module名の記事を追加します。

```text
library_codex/category/Module.py
library_codex/docs/articles/category/Module.md
```

`pypy3 library_codex/tools/create_module_article.py category/Module`で雛形を作れます。先頭のH1はfile名ではなく利用者が探す目的を表し、`## 主な機能`で入力・処理できる問い・代表的な計算量を説明します。`## 使い方`には最小の実行例と返り値の読み方を書きます。複数の返り値と注意点は一項目ずつ箇条書きにし、短い配列例は一行に収めます。

既存moduleは`docs/articles/legacy_modules.txt`にある間だけ従来の自動生成overviewを使えます。記事へ移行したら対応する行を削除します。新しいmoduleをlegacy一覧へ足して記事作成を省略しません。記事・legacy指定の重複、どちらもないmodule、削除済みmoduleへの指定はcatalog生成で失敗します。

記事は「なぜ・いつ・どう使うか」を担当します。signature、全APIの引数表、source code、standalone codeはcatalogが自動生成するため、本文へ転記しません。詳しい形式は[記事directoryのREADME](articles/README.md)を確認してください。

## 5. API説明を書く

module冒頭では、実装方式の名前より先に「何ができるか」を説明します。各公開APIには次を揃えます。

1. 何をするか。method名を言い換えただけにしない。
2. 各引数の意味、添字・区間、許される値、演算順。
3. 返り値の型と形式。
4. methodごとの時間計算量。必要なら追加メモリも書く。

返り値は型名だけで終わらせません。

- `list[int]`: 何の順で並ぶ整数かを書く。
- `dict[int, int]`: keyとvalueがそれぞれ何を表すかを書く。
- `tuple[list[int], list[int]]`: tupleの第1・第2要素と各listの並びを書く。
- iterator: 1回のiterationで得られる値と順序を書く。
- `None`: 状態をどう変更するかを書く。

計算量は`O(log N)`、`O(N + M)`、期待`O(N)`のように、おおよその増え方が分かる形で示します。「Dinic」「64-bit確率的分解」のような実装名だけを計算量欄へ置きません。

同じmoduleの複数classに同名methodがある場合、異なる計算量は`COMPLEXITY_BY_MODULE`の`ClassName.method`で指定します。返り値・用途も`API_DETAILS_BY_SYMBOL`のclass名を区別し、片方の説明で他方を上書きしないようcatalogで検査します。

sourceだけで表せない説明は`library_codex/tools/api_metadata.py`へ追加し、次でAPIリファレンスを再生成します。

- classが保持する状態と作成後にできることは`CLASS_DETAILS_BY_SYMBOL`へ書く。
- 同名の`get`・`query`などを区別する説明は`API_DETAILS_BY_SYMBOL`へ、module path・class名・method名をkeyとして書く。
- `minimum_vertex_cover`を「最小・頂点・cover」のように単語ごとに直訳して連結しない。標準的な英語名をそのまま使うか、入力と得られる結果を説明する自然な日本語を書く。
- 引数ごとの包含関係や固有の意味は`argumentDescriptions`へ書く。全体規約で自明な0-indexed注記は繰り返さず、例外だけを明記する。
- tupleの各要素は`returnParts`で名前・型・意味を分ける。listはindex、dictはkey/value、iteratorはyieldする要素が分かる説明にする。
- 説明文はMarkdownとTeXを使える。codeはbacktick、行内数式は`$...$`、独立した数式は`$$...$$`で書く。

```sh
pypy3 library_codex/tools/build_api_reference.py
```

## 6. データ構造には論理内容の見え方を用意する

内容を有限時間・有限サイズで列挙できる構造には、直接取得する`tolist()`または`items()`と表示を用意します。

- `str(obj)`: 利用者から見える論理内容。
- `repr(obj)`: `TypeName(...)`の形で型名と論理内容。
- 密な列: index順のlist。
- 行列: 行・列順の2次元list。
- set: 昇順list。
- multiset: 重複を残した昇順list。
- map: key順の`items()`。
- Union-Find: 頂点順が安定した成分list。
- 巨大な疎構造: 全座標を展開せず、使用中のindexと値だけ。

Lazy構造では保留中の作用を反映した現在値を返します。表示を呼んだ後もquery結果や更新履歴が壊れないことをtestします。全形式と計算量は[デバッグ出力](DEBUG_OUTPUT.md)へ追記します。

## 7. testを書く

test fileはsourceのcategoryとmoduleに対応させます。たとえば`graph_flow/MaxFlow.py`は`verify/graph_flow/test_max_flow.py`、`optimization/ProjectSelection.py`は`verify/optimization/test_project_selection.py`で検査します。追加した時期だけを表す`test_ninth_batch.py`のようなfileへ新しいtestを足しません。

リポジトリ直下の`pytest.ini`は`importlib`方式でtestを読み込みます。別categoryの同名fileを区別し、`math`・`random`などのcategory名が標準moduleと衝突しないよう、設定を`verify`内へ移さないでください。

- 原則として1 implementation moduleにつき1 test fileを使う。
- 単純解との比較器と入力生成器は専用test fileへ残し、API追加時に再利用する。
- 別実装をoracleとして比較する場合も、主に検査するmoduleのtest fileへ置く。
- 複数moduleにまたがる統合testは、単体testでは検出できない契約を確認するときだけ作る。
- 既存のカテゴリ一括・追加batch testは、含まれるmoduleを変更するときに専用fileへ分離する。

最低限、次を組み合わせます。

- 小さい入力を単純解と比較するrandomized test。
- 空、要素1、重複、負数、上限付近、空区間など適用可能な境界値。
- 更新とqueryを混ぜた状態遷移。
- `op`を使う構造では文字列連結や行列などの非可換演算。
- 深い木・グラフで再帰に依存しないこと。
- `tolist()`、`items()`、`str`、`repr`の厳密な出力と、呼出し後の状態。
- bundleを単独processで実行し、package未installでも使えること。

反復中は差分検査を使います。Gitの未commit差分から、変更module、それをimportするmodule、対応test、API同期、変更fileだけの再帰監査を自動選択します。
Windows / WSL 間の改行形式だけの差分は検査対象に含めません。
検査対象の選択では、source変更がある場合だけ依存関係を走査します。同じ選択処理内のfile一覧とtestのimport解析は再利用しますが、次の呼出しには持ち越さず、編集・追加・削除を読み直します。検査の省略や永続cacheによる高速化ではありません。

```sh
pypy3 library_codex/tools/check_changed.py
```

直前のcommitを調べる場合は`--base HEAD~1`、実行せず選択内容だけを見る場合は`--list`を付けます。性能を触ったときだけ`--benchmarks`を追加します。

```sh
pypy3 library_codex/tools/check_changed.py --base HEAD~1 --list
pypy3 library_codex/tools/check_changed.py --benchmarks
```

機能がまとまったcheckpointではquick検査を行います。

```sh
pypy3 library_codex/tools/check_library.py
```

全検査は、共通基盤を横断する変更、大規模な性能変更、mainへmergeするrelease checkpointで行います。説明文、サイト表示、1moduleの局所変更のたびには実行しません。

```sh
pypy3 library_codex/tools/check_library.py --profile full
```

## 8. bundleと公開物を確認する

Library Checker の公式全ケースは[問題別解答と検査手順](../../verify/library_checker/README.md)で管理します。未対応問題は高速解法を調べ、汎用部分をライブラリへ追加してから問題用driverを書きます。`check_library_checker.py build` で依存込みの提出コードを更新し、`test` で公式生成器・checkerを実行します。通常検査では提出コードの同期だけを確認し、公式全件検査とオンラインACは区別します。

Library Checkerの上位提出と速度を比べる場合は、[比較手順と測定記録](LIBRARY_CHECKER_COMPARISON.md)を使います。外部sourceは取得後に確認してから実行し、同じ入力・実行環境で答え、時間、メモリを比較します。ランキングの確認だけで「最速実装との比較済み」とはしません。

PyPyの新旧比較では、sourceの読み込み方も揃えます。単独コードを別processで起動する方式を優先し、旧関数を取り出して`exec`する場合は通常のdictではなく`types.ModuleType`の名前空間を使います。通常のimportと最適化条件が違う測定から、アルゴリズムの速度比を主張しません。比較用scriptの時間・RSSと、単独提出コードの測定値は区別します。

Library Checkerの追加・高速化では、オンライン提出は行わず、公式全件検証とPyPyの反復ベンチマークを残します。`benchmarks/official_benchmark.py`で既定は遅かった公式3ケースを各5回測定し、`verify/library_checker/benchmarks/`へ各回の時間・RSS・CPU/OS/PyPy・sourceと入力のhashを保存します。全件を反復した場合以外は、全ケースを複数回測定済みとは扱いません。

新旧実装など独自形式の比較JSONは`verify/library_checker/benchmarks/comparisons/`へ置きます。親directoryのJSONは公式ベンチマーク一覧の生成対象なので、異なるschemaの記録を混ぜません。

bundleは選択moduleのsourceから、実際にimportする`library_codex`内依存だけを再帰的に展開します。生成物はpackage wrapperや動的な`bundle`関数ではなく、貼り付けて実行できる通常のPythonコードにします。

公開するときは次を同期します。細かい試行ごとに公開せず、確認しやすい変更のまとまりをcheckpointとして一度だけ公開して構いません。サイトのAPI dataは、既存JSONの`sourceRevision`から変更moduleとbundle依存先だけを差分更新します。

- sourceと生成済みAPIリファレンス。
- test数・再帰監査数などREADMEに載せる実績値。
- GitHub branchとpull request。
- サイトが読むAPI JSON。
- サイトから取得できる配布ZIP。

## 9. 共通catalogを同期する

`library_codex/library-catalog.json`は、Yura DeskとWebサイトが共通で読むライブラリ索引です。利用側でsourceを再解析したり、独自の検索語辞書を複製したりしません。

catalogのfunction・class・method、signature、説明、引数、返り値、計算量、依存、source、standalone codeは、source ASTと生成済みAPIリファレンスから自動取得します。人が書いたmodule記事は`docs/articles`から`article` fieldへ収録します。categoryは`tools/category_config.py`を正本とします。正式名や説明から推測できない通称だけを、`tools/api_metadata.py`の`SEARCH_TERMS_BY_MODULE`または`SEARCH_TERMS_BY_SYMBOL`へ追加してください。

```sh
pypy3 library_codex/tools/build_api_reference.py
pypy3 library_codex/tools/build_library_catalog.py
pypy3 library_codex/tools/build_library_catalog.py --check
pypy3 library_codex/tools/build_library_catalog.py --audit-descriptions
```

通常の生成は、既存catalogのmodule別fingerprintを使い、変更moduleとそのbundle依存先だけを再生成します。入力に変更がなければJSONを書き換えません。生成結果は一時fileへ完成させ、JSONとschemaを検証してから置き換えるため、途中で失敗しても直前の正常なcatalogは維持されます。

moduleの追加・削除・名前変更でも、未変更moduleの情報は再利用します。旧catalogの読込時は構造・module識別子の整合性を検査し、現在のsource一覧との一致は完成したcatalogの検査と`--check`で要求します。削除したmoduleは結果から除き、変更した依存を使うmoduleも再生成します。構造検査に失敗した旧catalogは再利用しません。生成器やcategory定義の変更、`--full`指定では全moduleを再生成します。ログの更新件数は削除した件数を含まず、実際に再解析したmodule数です。

`--audit-descriptions`はcatalogを書き換えず、「上記の処理結果」「指定した範囲の集計結果」など、利用方法を判断できない説明を一覧にします。1件でも見つかれば非0で終了し、`check_changed.py`と`check_library.py`も失敗します。metadataはmodule別fingerprintへ分離されているため、特定moduleの説明だけを変えた場合は全moduleを再解析しません。

`check_changed.py`と`check_library.py`はcatalog同期検査を含みます。source、API説明、category、検索語辞書を変更したら、catalogを再生成してから完了してください。

## 10. checkpointを一度に準備する

sourceを読む生成処理は`encoding="utf-8"`を明示します。Windowsの既定文字コードや`PYTHONUTF8`に依存させません。Library Checkerの提出用コード生成は`verify/test_library_checker_encoding.py`でUTF-8モード無効時の生成・単独実行も検査します。

生成順はOSに依存させません。Path自体を比較するとWindowsでは大文字・小文字の扱いが変わるため、module内の一覧はfile名、複数categoryの一覧は相対POSIX pathの文字列をkeyにしてsortします。API一覧とCodon索引は同じsourceからWindows・WSLのどちらで生成しても同じ順序になります。回帰検査は`verify/test_generation_order.py`です。

API説明の式は`build_api_reference.py`の`render_expression`で表示します。Python 3.10と3.12で異なる引数なしlambdaの空白とtupleの括弧を揃え、文字列の中身や式の意味は変えません。source・提出用bundleはこの表示処理で書き換えません。標準libraryの内部AST表示処理を利用するため、Python・PyPyを更新するときは`verify/test_api_reference.py`と`build_api_reference.py --check`を両方の処理系で実行してください。新しい版でも表示が一致するとは検証なしに仮定しません。

API referenceとcatalogの生成、変更範囲の検査、必要ならサイトへの差分同期までを一度に行えます。

```sh
pypy3 library_codex/tools/prepare_checkpoint.py
pypy3 library_codex/tools/prepare_checkpoint.py --site ../harurun-s-library-site
pypy3 library_codex/tools/prepare_checkpoint.py --profile quick --site ../harurun-s-library-site
pypy3 library_codex/tools/prepare_checkpoint.py --profile full --site ../harurun-s-library-site
```

通常の反復では既定の`changed`を使います。機能がまとまったときだけ`quick`、共通基盤の変更やrelease前だけ`full`を選びます。性能に触れない小さな説明変更では`--no-benchmarks`を付けられます。

このcommandは生成・検査・サイトdata同期までを担当し、commit、push、site deployは行いません。複数の小さな修正を1つのcheckpointへまとめ、内容を確認してから自然な単位でcommitしてください。

## 完了チェックリスト

Codon用の生成処理を変更するときは、[Codonの対象範囲と検証手順](CODON.md)に従います。元のPyPy実装を正本とし、Codonの都合でAPIや通常実装を変更しません。未対応moduleを検証なしに対応扱いにしないでください。

`library_codon/generated/`は`build_codon.py --build-library`で生成します。通常のcheckpointに生成、通常検査に`--check`が含まれます。`manifest.json`は全moduleの対応・未対応をsourceから列挙します。Codonの公式解答も`check_codon_library_checker.py build`で同期します。対応を増やしたときはCodon実機の比較テストを通し、生成済みファイルだけの追加で対応済みにしないでください。

- [ ] module名だけで主目的が分かる。
- [ ] 新規moduleの記事に、主な機能・使い方・返り値の読み方がある。
- [ ] よく使うAPI名が短く、冗長なaliasがない。
- [ ] moduleの目的、引数、返り値の形式、methodごとの計算量が読める。
- [ ] 非可換演算、境界値、randomized testを必要に応じて追加した。
- [ ] データ構造の論理内容を確認するAPIと表示を検討した。
- [ ] bundleが単独で動き、無関係な依存を含まない。
- [ ] APIリファレンスを再生成した。
- [ ] `library-catalog.json`を再生成し、検索語metadataの参照先が存在する。
- [ ] 反復中は差分検査を通し、checkpointではquick、release条件に該当するときだけfull検査を通した。
- [ ] GitHubとサイトの公開物を同期した。
