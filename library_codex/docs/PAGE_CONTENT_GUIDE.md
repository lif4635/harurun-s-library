# ライブラリページの作成ルール

この文書は、ライブラリの追加やサイト改修で、これまでの会話から決まった読みやすさを維持するための基準です。`library_codex`のsource・API説明・catalogを正本とし、Webサイトだけに説明を足す運用には戻しません。

## 現在の標準構成

競技プログラミングの知識を前提に、[nachia の一点更新列の辞書順比較](https://nachiavivias.github.io/cp-library/cpp/array/point-update-lex-sort.html)のように、最初に入力と求めるものを定義する。「置換群」「生成元」「位数」などの標準的な用語を使う。

例えば集合列を扱う場合は、集合の番号とクエリの意味を示す。

> $$N$$ 個の集合 $$S_0,\ldots,S_{N-1}$$ が与えられる。各クエリ $$(i,j)$$ に対し、$$\lvert S_i\cap S_j\rvert$$ を求める。

問題文にない人物や物を例として持ち込まない。見出しは疑問文にせず、数式や数列をそのまま使った最小例にする。返り値からさらに計算が必要なら、その式まで例に含める。計算量の導出や実装上の工夫は使い方の後に置く。

新しいページも既存ページの書き直しも、まず次の順序へ揃えます。

1. 冒頭の一文と`主な機能`で、何を入力し、何を求めたり管理したりできるかを示す。
2. `使い方`に、競技中にそのまま書ける最小のcodeと返り値の読み方を置く。
3. 必要な場合だけ`仕組み`、構造化した`返り値`、箇条書きの`注意点`を置く。
4. sourceとmetadataから、各function・class・methodのArguments、Returns、Complexityを生成する。
5. Importとstandalone Codeを、ページ下部の近い位置から利用できるようにする。

一覧の要約だけを読んで、似た候補を選び分けられるようにします。実装名や内部表現を並べず、更新できるものと取得できる結果を書きます。例えばFastSetなら「指定値以上の最小値」、RangeSetなら「区間ごとの更新と最初の空き番号」。向きや重複の扱いなど、使い分けに直結する条件を優先します。

一覧では機能が多いほど、代表的な操作を短く並べます。例えば「上位・下位k個の和・k番目の値・kの変更」。同じ内容を記事の見出しと冒頭で繰り返さず、詳細ページの主な機能は操作ごとに一項目ずつ書きます。境界条件は使い方とAPI、実装の工夫は例の後に置きます。

記事内で複数の公開APIを紹介するときは、signatureを先頭へ揃え、種別が自明なら省きます。

```markdown
- `tree_centroid(tree)` — 木全体の重心を求めるfunction。計算量は`O(N)`。
- `CentroidDecomposition(tree)` — 重心分解木を構築するclass。構築は`O(N log N)`。
```

`function `や`class `をsignatureの前へ置きません。inline codeのpaddingが行ごとにずれて、API名を縦に追いにくくなるためです。名前と種別だけで構造が分かる場合は、「同じclassのmethodではない」のような否定形の説明も足しません。

Argumentsではsignatureから自明な名前やdefault値を繰り返さず、意味を知らないと呼べない情報だけを書きます。`vertex: 頂点番号`のような説明は原則省き、区間の包含関係、配列要素の形式、callbackの引数順、`None`で変わる動作などは省きません。短い引数はWebサイトで同じbaselineの一行に並べ、内容が長い場合だけ自然に折り返します。

Returnsには型名だけでなく、返る値を次のcodeでどう読めるかを書きます。listなら長さ・順序・`result[i]`、dictならkeyとvalue、tupleなら各要素、instanceなら作成後に使える主要操作を示します。Complexityはmodule全体への参照で済ませず、各function・constructor・methodに置きます。

構築・前計算の計算量はconstructorへまとめ、各methodにはその呼び出し自体の計算量だけを書きます。module全体の「構築 O(N)、query O(log N)」をmethodへ転記しません。ただし、method内で遅延して行う前計算や再構築は省かず、初回・償却・最悪などの条件を明記します。

## 情報の置き場所

- 利用者が最初に読む「主な機能」「使い方」「仕組み」「注意点」は`docs/articles/<category>/<Module>.md`へ置く。
- sourceから分かるsignature、公開API、import、依存関係、source code、standalone codeは生成する。
- sourceだけでは分からない意味は`tools/api_metadata.py`へ置く。
- class作成後にできることは`CLASS_DETAILS_BY_SYMBOL.constructorCreates`へ書く。
- 同名methodを区別する説明、引数固有の意味、返り値の構造は`API_DETAILS_BY_SYMBOL`へ書く。
- Webサイトは`library-catalog.json`を表示する。moduleごとの例外説明や検索語をサイト側へ複製しない。

記事はmodule pageの本文、生成APIはその下のreferenceです。記事にAPI表を複製せず、API表だけから記事らしい文章を自動生成しません。既存moduleは段階的に記事へ移し、新規moduleは最初から記事を用意します。

## ページを読んだ人が最初に分かること

各moduleの冒頭だけで、次を判断できるようにします。

1. 何を求めたり管理したりできるか。
2. どのような入力を渡すか。
3. 代表的な操作と計算量。
4. 似たmoduleと何が違うか。違いがないなら説明を増やさない。

実装技法の名前だけを目的の説明にしません。「64-bit確率的分解」のような内部方式は、必要なら補足へ回します。

## 書かない説明

次の文は、利用者が判断できる情報へ置き換えます。

- 「処理を実行する」「値を求める」のようにAPI名を言い換えただけの文。
- 「用途欄を参照」「APIの説明を参照」「包含関係は説明を参照」のように別の場所へ逃がす文。
- 「初期化した`ClassName` object」のように、作成後の操作が分からない文。
- 同じ意味の日本語と英語の併記。
- library全体の規約を各引数で繰り返すだけの「0始まり」「0-indexed」。添字は原則0-indexedなので、1-indexed入力、切替option、返り値との番号対応など、例外や判断材料になる場合だけ書く。
- 正式な関連性を確認していない`Related modules`。

境界は参照先へ逃がさず、その場で「含む」「含まない」または式で明記します。たとえば`lower`と`upper`だけでは足りない場合、`$\mathrm{lower}_i \le x_i < \mathrm{upper}_i$`と書きます。

## 引数

- 配列は、各要素が何を表すか、長さ、並び順を必要に応じて書く。
- 区間は閉区間・開区間・半開区間をその場で明記する。
- callbackは呼出し形式、引数順、返す値、単位元を説明する。
- `op`と`composition`は非可換の場合も分かるように、新旧の値を渡す順序を書く。
- `None`や省略値は、どの動作へ切り替わるかを書く。
- 単に「入力」「値」「対象」とするのは、具体化できないかsourceをもう一度確認してからにする。

引数固有の説明は`API_DETAILS_BY_SYMBOL.argumentDescriptions`へ、引数名をkeyとして書けます。存在しない引数名はcatalog検査で失敗させます。

## 返り値

- `list`: `result[i]`が何か、長さ、順序を説明する。
- `dict`: keyとvalueの意味を分ける。
- `tuple`: `returnParts`で各要素の名前・型・意味を分ける。
- iterator: 1回にyieldする値と順序を説明する。
- class instance: `constructorCreates`で保持する状態と利用できる主要操作を書く。
- `None`: 返さないことだけでなく、どの状態が変わるかを書く。
- 複数の返り値やtuple・listの構成要素を説明するときは、一つの長い段落にせず`名前: 意味`の箇条書きにする。

型を見れば分かる内容を繰り返すより、利用者が次に書くコードを決められる情報を優先します。

## 使用例と注意点

- 短い配列・辺list・隣接listは一行で示す。横幅に収まらない例だけ意味のまとまりごとに改行する。
- 配列を一要素ずつ縦へ並べ、説明より多くの高さを使わない。
- `## 注意点`は一項目一判断の箇条書きにする。適用条件、例外、境界値、別moduleとの違いを分ける。
- 注意点がない場合は、見出しだけを作らない。
- 同じmoduleに複数のAPIがあるときは、独立したfunction、別々のclass、同じclassのmethod、継承・内部保持の関係を明記する。
- APIを並べる箇所ではsignatureを同じ位置から始め、function・classなどの種別はsignatureの後ろへ置く。種別とinline codeのpaddingが交互に並ぶ書式は避ける。
- API名と種別だけで構造が分かる場合、「同じclassのmethodではない」のような否定形の補足を重ねない。
- 「複数の入口」「三つの機能」のような表現だけで済ませず、利用者がimportと呼出し方を判断できる名前を使う。

## Markdownと数式

catalogの説明文は`markdown+tex`です。API名・引数名・短いcodeはbacktick、数式はTeXを使います。

- 行内数式: `$x_0 \le x_1 \le \cdots \le x_{N-1}$`
- 独立した数式: `$$\sum_{i=0}^{N-1} a_i$$`
- code: `` `query(left, right)` ``

変数の包含関係、漸化式、返り値の対応、変換式は数式にすると読みやすい場合にTeXで書きます。短い型名、method名、通常の文章まで数式にしません。計算量は検索・コピーのしやすさを優先し、通常は`O(N log N)`のままで構いません。

特に、返り値を式で一意に定められるAPIでは「計算後の列」「指定範囲の集計結果」で済ませず、添字との対応まで書きます。たとえば区間和は`$\sum_{i=\mathrm{left}}^{\mathrm{right}-1}a_i$`、min-plus畳み込みは`$c_k=\min_{i+j=k}(a_i+b_j)$`のようにします。式の前後には、その式が返り値全体・`result[k]`・条件のどれを表すかを短い文章で添えます。

Webサイトはraw HTMLを説明から実行せず、MarkdownとTeXだけを描画します。GitHubの生成APIリファレンスにも同じ原文を載せます。

Webサイトの数式はMathMLと`STIX Two Math`で表示します。本文へ溶け込みすぎず、Computer Modernほど古典的にならない字形を基準とし、moduleごとに数式フォントを変えません。数式の見た目を変更するときは、英字だけでなく添字、分数、総和、括弧も同じ式で確認します。

## 見た目と言葉

- 本文は読みやすい日本語を使い、`Functions`、`Arguments`、`Returns`、`Complexity`、`Code`など短いUI labelは英語でよい。
- 「日本語 / English」のような冗長な二重labelは作らない。
- 本文文字を細く・小さくしすぎない。薄い灰色だけで重要な説明を置かない。
- 1行ごとの説明位置を揃え、signature・説明・計算量の対応を崩さない。
- moduleごとに別デザインを足さず、難しい内容も共通のsection構造で説明する。
- 強いgradient、装飾的な英語、意味のないbadgeを増やさず、コードを探す速度を優先する。
- Importとそのまま使えるstandalone codeへ近い導線を用意する。bundleは内部wrapperではなく普通のPythonコードとして見せる。
- ページ遷移で不要なscroll animationを入れない。

## 分類とページの大きさ

- 1ページへ目的の違うmoduleをまとめない。
- 通常畳み込み、FPS、GCD/LCM畳み込み、bitwise畳み込みのように入力・代数・用途が違うものは分ける。
- データ構造も操作体系が違えば小カテゴリへ分ける。
- 1カテゴリへmoduleが集中したら、利用目的が名前から分かる単位へ分割する。

## 追加・変更時の確認

1. sourceと`api_metadata.py`を更新する。
2. 新規moduleでは`tools/create_module_article.py`で記事を作り、placeholderを具体化する。既存moduleを移行したらlegacy一覧から削除する。
3. APIリファレンスと`library-catalog.json`を生成する。
4. `--audit-descriptions`で曖昧な定型文が増えていないか確認する。
5. 変更moduleのページで、記事、引数、返り値、計算量、数式、Codeがcatalogだけから表示されることをtestする。
6. 差分検査を通し、まとまったcheckpointでサイトのJSONと配布ZIPを同期する。

## ページ内容チェックリスト

- [ ] 冒頭に「なにができるか」が具体的にある。
- [ ] 引数の範囲と包含関係を、そのAPI内で判断できる。
- [ ] 自明な0-indexed注記を繰り返していない。
- [ ] `list`・`dict`・`tuple`・instanceの中身が分かる。
- [ ] methodごとのBig-Oがある。
- [ ] 式にしたほうが短く正確な条件はTeXになっている。
- [ ] サイトだけの説明上書きがない。
- [ ] Importとstandalone codeへ迷わず移動できる。
- [ ] 本文の日本語と短い英語UI labelが重複していない。
- [ ] 既存ページと同じ構造・文字サイズ・余白で読める。
