# 指定した連結成分の頂点を列挙する

## 主な機能

無向グラフに辺を追加しながら、指定した頂点から到達できる頂点をすべて求める。`members(v)` はその成分の頂点数に比例する時間で列挙できる。ほかの成分は走査しない。

## 使い方

```python
from library_codex.union_find.EnumerateUnionFind import EnumerateUnionFind

uf = EnumerateUnionFind(6)
uf.merge(1, 4)
uf.merge(1, 3)
assert uf.members(1) == [1, 3, 4]
assert uf.members(4) == [4, 1, 3]
assert uf.members(0) == [0]
```

- `members(v)` は v から順に同じ成分の頂点を 1 周して、新しいリストを返す。番号順に並べるなら `sorted(uf.members(v))` を使う。
- `same`、`find`、`size`、`groups` は `UnionFind` と同じ。全成分をまとめて列挙するなら `groups()` を使う。
- 負の頂点番号や頂点数以上の番号は `IndexError`。
