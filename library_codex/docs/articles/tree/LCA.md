# 最小共通祖先と木の距離

## 主な機能

`LCA(edge, root=0)`へ隣接リストを渡す。O(N)で前処理し、2頂点の最小共通祖先と辺数距離をO(1)で返す。森も扱える。

## 使い方

```python
tree = LCA(edge=[[1, 2], [0, 3], [0], [1]], root=0)
ancestor = tree(u=2, v=3)
distance = tree.dis(u=2, v=3)
```

- `ancestor`: 頂点0。
- `distance`: 3。経路2→0→1→3の辺数。

`on_path(vertex, first, second)`で経路に頂点が含まれるか判定できる。`path_intersection(first, second, third, fourth)`は2本の経路の共通部分を両端の頂点番号で返し、共通部分がなければNoneを返す。

## 注意点

- 異なる連結成分の頂点を渡すと、最小共通祖先・距離はどちらも-1。
- 辺の重みの合計ではなく、辺数を距離として扱う。
- 内部のRMQ配列は元の実装と異なる。`depth`・`parent`は頂点番号を添字に取る。
