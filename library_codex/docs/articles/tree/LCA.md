# 最小共通祖先・経路の共通部分・部分木の区間

## 主な機能

`LCA(edge, root=0)` に木または森の隣接リストを渡します。構築は `O(N)`、次の問い合わせはそれぞれ `O(1)` です。

- 2頂点の最小共通祖先と、間にある辺の本数を求める。
- ある頂点が経路上にあるか判定し、2本の経路が重なる部分の両端を求める。
- 祖先かどうかを判定し、部分木を配列の一区間として取り出す。

## 使い方

```python
from library_codex.tree.LCA import LCA

edge = [[1, 2], [0, 3, 4], [0], [1], [1]]
tree = LCA(edge, root=0)
assert tree(3, 4) == 1
assert tree.dis(3, 2) == 3
assert tree.is_ancestor(1, 4)
assert tree.on_path(1, 3, 2)
a, b = tree.path_intersection(3, 2, 4, 0)
assert {a, b} == {0, 1}
```

経路 3→1→0→2 と 4→1→0 が重なるのは 1→0 の部分です。

- `path_intersection` は共通部分の両端を返します。順序は決まっていません。
- 共有する頂点が1つなら `(v, v)`、なければ `None` です。
- `on_path` は両端を含めて判定します。`is_ancestor(v, v)` も `True` です。

## 部分木の値を集計する

頂点を深さ優先探索で初めて訪れた順に、一度ずつ並べます。頂点 `v` の位置は `tree.subtree(v)[0]` です。

```python
values = [10, 20, 30, 40, 50]
ordered = [0] * len(edge)
for v, value in enumerate(values):
    ordered[tree.subtree(v)[0]] = value

l, r = tree.subtree(1)
assert sum(ordered[l:r]) == 110
assert tree.subtree(1, edge=True) == (2, 4)
```

- 頂点の順番は `[0, 1, 3, 4, 2]`、値の順番は `[10, 20, 40, 50, 30]` です。頂点1の部分木は半開区間 `[1, 4)` に収まります。
- 辺の値は子の位置に置きます。`edge=True` では親と頂点1を結ぶ辺を除いた `[2, 4)` が返り、辺 1–3 と 1–4 だけを集計できます。葉では空区間です。
- `sum(ordered[l:r])` は区間の長さに比例します。繰り返し集計するなら `ordered` で累積和や BIT を構築します。

## 注意点

- 子は隣接リストの順に訪れます。森では `root` の成分を先に訪れ、次は未訪問の最小番号の頂点を根にします。
- `EulerTour` の往復列では同じ頂点が複数回現れるため、`subtree` の区間をそのまま使えません。
- 異なる成分にまたがる問い合わせでは、最小共通祖先と距離は `-1`、祖先判定と経路上の判定は `False`、経路の共通部分は `None` です。
- `(行き先, 重み)` を渡しても、`dis` は辺の本数を返します。`parent` と `depth` は頂点番号で引きます。

## 参考

[qandori/cp-library の LCA](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/tree/lca.hpp)
