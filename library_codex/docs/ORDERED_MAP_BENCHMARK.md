# OrderedMapの初期値生成と例外時の状態

## 修正内容

未登録keyへの`obj[key]`は`default_factory()`で値を作る。旧版はその前に木へkeyを追加していたため、factoryが例外を出すと木にだけkeyが残った。空のmapで失敗すると、`len(obj) == 1`なのに`key in obj`はFalseとなり、`items()`も失敗した。

値の生成に成功してからkeyを追加する順序へ変更した。factoryが同じmapを更新しないという条件で、factoryの例外による部分登録を防ぐ。一般の比較・hash関数の例外や再入可能なcallbackに対するtransaction保証ではない。

公開signature・通常時の返り値・乱数消費順・計算量は維持する。新規の外部実装は使っていない。新旧とも同じリポジトリのTreapSetを使う。

## 比較条件

- 比較元: `42e2883d5395cc94840fd6129ccf63dd5b29161e`。
- PyPy 7.3.16 / Python 3.10.14、WSL2 Linux、AMD Ryzen 7 3700X。
- 3条件、新旧各5回、合計30回。毎回別processで直列実行し、新旧の実行順は固定seedで入れ替える。
- 新旧のOrderedMapをともに`types.ModuleType`へ読み込む。TreapSetは共通。入力・出力・乱数状態・依存sourceのhashを照合する。
- 計測は問い合わせ・必要なら代入・checksum加算・JITを含む。構築、入力生成、source読込、最終items列挙とhashは含めない。
- RSSはprocess全体のピークで、入力を含む。最終items列挙の前に取得する。
- 例外を出す入力では正しさ自体が異なるため、速度比較せず回帰testで検査する。

## 結果

中央値。全試行・実行環境・source hashは[生データ](../../verify/library_checker/benchmarks/comparisons/ordered-map-defaults.json)に保存する。

| 入力 | 旧版 秒 | 修正版 秒 | 旧版 RSS KiB | 修正版 RSS KiB |
| --- | ---: | ---: | ---: | ---: |
| 登録済み32768 keysへの20万回の読み取り | 0.00763 | 0.00645 | 100104 | 100124 |
| 空から異なる5万keysを読み取り、0を生成 | 0.54160 | 0.47841 | 98348 | 98868 |
| 空から32768種類のkeyを20万回読み取り・加算 | 0.81813 | 0.79594 | 98828 | 98804 |

中央値では悪化しなかったが、改善率は主張しない。未登録keyの条件は旧版0.493〜0.829秒、修正版0.453〜0.671秒、混在条件は旧版0.805〜0.998秒、修正版0.644〜0.932秒で、試行間の揺れがある。同じ反復番号でも修正版の方が遅い試行を含む。登録済みの差は約1ミリ秒で、安定した高速化の根拠にはしない。未登録keyのRSS中央値は520KiB増えた。

採用理由は例外後の破損を防ぐことであり、最速実装との比較やオンラインACは実施していない。

## 検証と再実行

専用testは2万回の更新・照会を通常dictと整列listへ照合する。factory失敗後の状態と再利用、重複入力、空集合、負の添字、None、可変な値、tuple key、debug表示、記事例とpackage未installでのstandalone実行を含む。TreapSetと既存順序構造・debug表示を合わせ、PyPyで24件が通過した。

```sh
pypy3 -m pytest -q library_codex/verify/ordered_set/test_ordered_map.py library_codex/verify/ordered_set/test_treap_set.py library_codex/verify/data_structure/test_advanced_ordered.py library_codex/verify/data_structure/test_debug_output.py
pypy3 library_codex/benchmarks/compare_ordered_map_defaults.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/ordered-map-defaults.json
```
