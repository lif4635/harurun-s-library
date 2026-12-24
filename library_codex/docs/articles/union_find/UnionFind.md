# 成分の併合と連結判定

## 主な機能

無向グラフに辺を追加しながら、2 頂点が連結かどうかを調べる。

- `merge` で 2 頂点の成分を併合し、`same` で連結判定、`size` で成分の頂点数を取得する。各操作は償却 `O(α(N))`。
- `component_count`は現在の成分数。`groups()`は全成分の要素を`O(N)`時間で列挙する。
- 辺が追加される無向グラフの連結性や、Kruskal法での閉路判定に使える。

## 使い方

```python
from library_codex.union_find.UnionFind import UnionFind

uf = UnionFind(5)
assert uf.merge(4, 0) == 4
assert uf.find(0) == 4
uf.merge(3, 1)
assert uf.same(0, 4)
assert not uf.same(0, 1)
assert uf.size(0) == 2
assert uf.component_count == 3
assert uf.groups() == [[2], [1, 3], [0, 4]]
```

`groups()`の各listが一つの成分。内側は要素番号の昇順、外側は代表元の昇順なので、各成分の最小要素の順ではない。この例の代表元は`2, 3, 4`。

## 注意点

- 頂点番号は 0 以上 N 未満。範囲外なら `IndexError`。負の頂点数で作ると `ValueError`。
- `merge(a, b)` は大きい成分の代表元を返す。同じ大きさなら a 側を残す。辺の削除や成分の分割には対応しない。
- 代表元は成分内の最小要素とは限らず、併合で変わることがある。永続的な成分IDとして保存しない。
- `groups()`は新しい2次元listを返す。返り値の変更は内部状態に影響しない。`N=0`なら空list。
- 1 成分だけを列挙するなら `EnumerateUnionFind.members(v)` を使う。
