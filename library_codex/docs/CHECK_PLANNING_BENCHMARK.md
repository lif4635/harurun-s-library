# 差分検査の対象選択

`check_changed.py`が、変更fileから依存moduleと実行するtestを選ぶ時間を比較します。test実行、catalog検査、Git差分取得の時間は含みません。

## 変更内容

- source変更がない場合、全sourceのfile一覧を作らない。
- source変更がある場合、同じ一覧を依存関係と再帰監査の選択に使う。
- testのimportを一度解析し、カテゴリ全体の検査が必要かを判定するときにも使う。
- 再利用する情報は1回の`plan_for`内だけに保持する。次の呼出しではfileを読み直すため、編集・追加・削除の検出を永続cacheに依存しない。

検査対象、同期検査、実際に実行するtestは減らしていません。公開ライブラリのAPI、提出コード、サイト表示は変更していません。

## 再実行

```sh
pypy3 library_codex/benchmarks/compare_check_planning.py --repeat 3 --output verify/library_checker/benchmarks/comparisons/check-planning.json
pypy3 -m pytest -q library_codex/verify/test_changed_checks.py
```

比較元は`955a26b48c7f746944ffd600ca794a36753b390e`。新旧を通常のmodule名前空間へ読み込み、同じ作業treeに対する選択処理を新しいprocessで交互に3回ずつ実行します。importと検証は計時外です。

## 結果

2026-12-02、PyPy 7.3.19 / Python 3.11.11、WSL2、Ryzen 7 3700X。Windows側の作業treeを`/mnt/c`経由で読みます。時間は中央値、RSSはprocess全体の最大値です。

| 変更対象 | 変更前 | 変更後 | RSS 前→後 |
| --- | ---: | ---: | ---: |
| AGENTS.md | 4.7362秒 | 0.0199秒 | 89336→88020 KiB |
| API metadata | 4.8890秒 | 0.0196秒 | 90004→88028 KiB |
| LCS実装 | 15.9056秒 | 11.0303秒 | 112788→118332 KiB |
| SegTree・NTT998実装 | 15.5777秒 | 10.8573秒 | 118468→112732 KiB |

- source変更時の選択時間は約30%短縮。source変更がない場合は不要な走査を省けます。
- 単一moduleの例ではRSSが約5.4 MiB増えました。メモリ削減を保証する変更ではありません。
- 全検査が上の比率で速くなるわけではありません。テスト本体やcatalog生成は同じ処理です。
- `/mnt/c`のfileアクセス費用を含む結果です。Linux内のfile systemや別のCPUでは短縮幅が変わります。
- sourceとtestの内容hash、新旧選択結果の全field、各試行の時間・RSS・source hashはJSONへ保存します。測定前後で入力hashが変わった場合は失敗させます。

## 正しさの確認

- 測定した4種類の変更について、選ばれたtest、依存module、再帰監査対象、各検査flagが新旧で完全一致することを確認します。
- 100個のランダムな依存グラフで、循環を含む推移的な依存関係を独立したグラフ探索に照合します。
- source・testのimportを書き換えた後とsourceを削除した後に再選択し、前回の解析結果が残らないことを検査します。
- source走査が必要な場合は1回だけ行うこと、同じ選択処理でfileを重複解析しないこと、source変更がない場合は走査しないことを固定testで確認します。
