# 派生Union-Findの既存union呼出し

## 原因と修正

`UnionFind.union`は基底classの`merge`への直接参照だった。派生classが`merge`を上書きしても、この参照先は変わらない。`EnumerateUnionFind`では成分の巡回list、`MonoidUnionFind`では集約値・辺数、`ContiguousUnionFind`では区間端点が更新されず、連結状態だけが変わっていた。

各派生classに既存の`union`の参照先を明記し、それぞれの`merge`へ揃えた。新しい呼出し名や互換wrapperは追加していない。推奨の呼出し名は引き続き`merge`。この既存名を将来削除する場合は基底classと派生classを同時に扱い、壊れた継承methodを残さない。

## 検証

- 比較前は`88c5e43`。同じPyPy・同じ固定seedの4テストすべてで不整合を再現した。
- 専用テストは`verify/union_find/test_enumerate_union_find.py`、`test_monoid_union_find.py`、`test_contiguous_union_find.py`。`merge`・`unite`・`union`を交互に呼び、単純な集合で作った連結成分と照合する。
- 自己ループ、重複併合、要素1、負の集約値、非可換な文字列連結、`set`後の併合、隣接区間の結合を含む。
- `test_union_find_bundles.py`は依存込みのコードを隔離processで実行する。ContiguousUnionFindでは`union`の後に`range_merge`を呼び、区間が正しく進むことも確認する。
- 処理本体・計算量は変えていない。誤った旧処理との速度比は測らず、高速化として扱わない。オンライン提出、最速実装比較、Codon対応範囲の拡張は行わない。外部コードの移植はない。

```sh
PYTHONPATH=../../outputs/check-deps pypy3 -m pytest -q library_codex/verify/union_find
```
