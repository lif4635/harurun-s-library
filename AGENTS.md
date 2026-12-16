# harurun's library 作業規約

このリポジトリを変更する前に、`library_codex/docs/CONTRIBUTING.md` を読むこと。`library_codex` が現在の実装の正本で、`library` は過去の実装を調べるための参照資料とする。

## 設計

- 既存実装の改善・高速化と新規追加のどちらでも、まず[qandori/cp-library](https://qandori.github.io/cp-library/)の該当分野を確認する。[比較記録](library_codex/docs/REFERENCE_EXPANSION.md)に沿って仕様と実装を照合し、既存APIの不足と未収録の機能を分ける。命名はこのリポジトリ、速度とメモリの判断はPyPyでの実測を優先する。
- 1モジュールは原則1目的とし、利用者が別々に選べる構造やアルゴリズムを寄せ集めない。
- よく使う公開APIには短く標準的な名前を選び、同じ処理を行う別名methodを増やさない。
- 互換aliasは原則として作らない。特別な理由で必要な場合だけ、理由・期限・削除条件をissueまたは保守文書へ残す。
- `v2` などの版番号を名前へ足して回避せず、置き換えるべき実装は自然な名前で置き換える。
- PyPyでの速度を優先し、原則として再帰を使わない。大きな前計算や常駐メモリを安易に増やさない。
- trie・平衡二分探索木は定数倍を特に重視する。ノード数、要素ごとのobject、一時配列、hot loop内の関数呼出しを確認し、軽量化はPyPyで時間とメモリを比較して採否を決める。モノイドなどの追加機能を使わない通常操作へ不要な負担を加えない。
- 二項演算`op`を受け取る構造では、非可換でも正しく動くように演算順を明記し、testする。
- 元の`library`からは有用な仕様や着想を拾ってよいが、実装は検証して`library_codex`の規約に合わせて書き直す。
- 元の`library`に対応する公開APIは、名前・キーワード引数・引数順を基準に揃える。返り値・境界・演算順は元との一致だけを正しさの根拠にせず、定義と単純解で検証する。曖昧な仕様や誤りをそのまま再現しない。高速な実装は維持し、互換wrapperを重ねない。合意済みの仕様変更と不具合修正は別扱いとし、異なる点を明記する。元と同じ呼出し方を回帰testに残す。

## API・ドキュメント

- READMEは後から使う人のための入口とする。コードの場所、使い方、検証範囲、必要な保守手順を優先し、作業ごとの追加報告や高速化の経緯を積み足さない。
- APIの詳細は各モジュールの説明、測定条件と結果は比較記録へ置く。READMEにAPI一覧や測定値を重複管理せず、用途が分かるリンクを置く。

- 新しい公開moduleには`library_codex/docs/articles/<category>/<Module>.md`を追加し、「主な機能」と実際の「使い方」を人が書く。新規moduleをlegacy一覧へ追加して省略しない。
- module冒頭に「何ができるか」を具体的に書く。
- 公開関数・class・methodごとに、用途、引数の意味、返り値の型と中身、計算量を確認できるようにする。
- `list`は要素の並び、`dict`はkeyとvalueの意味、tupleは各要素の意味まで記す。
- 計算量欄には通常のBig-Oを示す。アルゴリズム名だけで計算量の説明を済ませない。
- 「処理を実行します」のように名前を言い換えただけの説明や、同じ意味の日本語・英語の併記を避ける。
- APIを変えたら`library_codex/tools/api_metadata.py`も確認し、APIリファレンスを再生成する。
- ページの説明・数式・見た目を変える前に`library_codex/docs/PAGE_CONTENT_GUIDE.md`を読み、サイトだけの説明上書きを作らない。

## bundle

- bundleは、選択したmoduleと実際の依存だけを含む、単独実行できる普通のPythonコードにする。
- packageをインストールしていない環境で貼り付けて使えることを保つ。
- 無関係なclass、互換alias、疑似module wrapperを混ぜない。

## データ構造のデバッグ表示

- 有限の論理内容を無理なく列挙できる構造には、`tolist()`または`items()`と、内容を示す`__str__`・`__repr__`を用意する。
- 密な列はlist、2次元構造は2次元list、setは昇順list、multisetは重複を残す。疎で巨大な座標空間は使用中の`items`だけを返す。
- `__str__`は論理内容、`__repr__`は型名と同じ内容を表示する。遅延更新がある場合も現在の論理値を表示する。
- デバッグ表示だけのために提出時の通常操作へ大きな時間・メモリ負担を追加しない。
- 詳細な形式は`library_codex/docs/DEBUG_OUTPUT.md`に追記する。

## 検証と完了条件

- testは原則としてsource categoryを反映したdirectoryへ、1 implementation moduleにつき1 fileで置く。`test_seventh_batch.py`のような追加時期による寄せ集めを新設しない。
- 複数moduleを比較するtestは、主に検査するmoduleの専用fileへ置き、他moduleはoracleまたは依存としてimportする。既存のカテゴリ一括testは、そのmoduleを変更するときに専用fileへ分離する。
- 正解を単純解と比較するrandomized test、空・要素1・重複・境界値のtestを追加する。
- データ構造ではデバッグ表示の内容と、表示後も状態が壊れないことをtestする。
- 反復中は`pypy3 library_codex/tools/check_changed.py`を使い、変更module・依存先・対応testだけを検査する。
- まとまったcheckpointでは`pypy3 library_codex/tools/check_library.py`を通す。
- full検査`pypy3 library_codex/tools/check_library.py --profile full`は、共通基盤の横断変更、大規模な性能変更、mainへmergeするrelease checkpointでだけ実行する。説明、サイト表示、1moduleの局所変更のたびには繰り返さない。
- サイト公開は小さな変更ごとに義務化せず、確認しやすいまとまりで行う。API dataは前回revisionから差分更新する。
- APIリファレンス、GitHubの配布物、サイトのJSONとZIPをsourceと同期してから完了とする。
