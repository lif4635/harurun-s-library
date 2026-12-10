# 成分の併合と連結判定

要素をいくつかのグループに分け、グループ同士の併合と「同じグループにいるか」の問い合わせを処理する。

## 主な機能

- `merge`で2要素の成分をまとめ、`same`で連結判定、`size`で成分の要素数を取得する。各操作は償却`O(α(N))`。
- `component_count`は現在の成分数。`groups()`は全成分の要素を`O(N)`時間で列挙する。
- 辺が追加される無向グラフの連結性や、Kruskal法での閉路判定に使える。

## 使い方

```python
from library_codex.union_find.UnionFind import UnionFind

uf = UnionFind(5)
uf.merge(4, 0)
uf.merge(3, 1)
assert uf.same(0, 4)
assert not uf.same(0, 1)
assert uf.size(0) == 2
assert uf.component_count == 3
assert uf.groups() == [[2], [1, 3], [0, 4]]
```

`groups()`の各listが一つの成分。内側は要素番号の昇順、外側は代表元の昇順なので、各成分の最小要素の順ではない。この例の代表元は`2, 3, 4`。

## 注意点

- 要素番号は`0`以上`N`未満。要素・辺の削除や成分の分割には対応しない。
- 代表元は成分内の最小要素とは限らず、併合で変わることがある。永続的な成分IDとして保存しない。
- `groups()`は新しい2次元listを返す。返り値の変更は内部状態に影響しない。`N=0`なら空list。
- `groups()`は全要素を走査する。連結判定だけなら`same`を使う。
