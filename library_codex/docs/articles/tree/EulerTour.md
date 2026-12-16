# 木の経路和と部分木和を往復列で求める

## 主な機能

`EulerTour(tree, root=0)` に木や森の隣接リストを渡すと、深さ優先探索で子へ進むたび、親へ戻るたびに訪れた頂点を記録します。構築は `O(N)`。経路和や部分木和に使う半開区間、最小共通祖先、辺数距離をそれぞれ `O(1)` で取得できます。

## 使い方

```python
from library_codex.tree.EulerTour import EulerTour

tree = [[1, 2], [0, 3, 4], [0], [1], [1]]
et = EulerTour(tree)
assert et.tour == [0, 1, 3, 1, 4, 1, 0, 2, 0]
assert et.idx(1) == (1, 6)
```

- `down[1] = 1`：初めて頂点1へ入る位置です。
- `up[1] = 6`：頂点1から親の0へ戻る位置です。部分木の区間 `[1, 6)` には含めません。
- `len(et)`：往復列の長さです。この例では頂点数が5、往復列の長さが9です。

## 経路上の頂点の和

頂点に入るときに値を足し、親に戻るときに同じ値を引きます。これで、途中で訪れて戻った枝の値が打ち消されます。

```python
def events(values):
    a = [0] * len(et)
    for v, x in enumerate(values):
        a[et.down[v]] = x
        if et.parent[v] != -1:
            a[et.up[v]] = -x
    return a

values = [1, 2, 4, 8, 16]
a = events(values)
intervals = et.node_intervals(4, 2)
assert intervals == [(0, 5), (1, 8)]
assert sum(sum(a[l:r]) for l, r in intervals) == 23
```

- `a` は `[1, 2, 8, -8, 16, -16, -2, 4, -4]`。頂点3の値は `8 - 8` で消えます。
- `[0, 5)` の和は 19（0→1→4）、`[1, 8)` の和は 4（0→2 のうち頂点2のみ）です。最小共通祖先の0は一度だけ数えます。
- 2区間は重なっていても別々に足します。`et.tour` をそのまま切り出しても経路順にはなりません。

## 辺の和と部分木の和

辺の重みは子の位置に置き、各根の値を0にします。`edge_intervals` は両方の区間で最小共通祖先の親辺を除きます。

```python
cost = events([0, 10, 20, 30, 40])
assert sum(sum(cost[l:r]) for l, r in et.edge_intervals(4, 2)) == 70
```

部分木の頂点和では、親に戻るときに引かず、最初に訪れる位置だけに値を置きます。

```python
entries = [0] * len(et)
for v, x in enumerate(values):
    entries[et.down[v]] = x
l, r = et.subtree_interval(1)
assert sum(entries[l:r]) == 26
```

## 注意点

- 各根の `up` はその成分の末尾の次です。次の成分の先頭や配列の範囲外になるので、根の戻りには何も書きません。
- 異なる成分を結ぶ経路はありません。経路用の区間は `[]`、最小共通祖先と距離は `-1` です。
- `sum(a[l:r])` は区間の長さに比例します。何度も集計するなら累積和、値を更新するなら BIT が使えます。
- 各頂点を一度だけ並べた配列で部分木を扱う場合は、`LCA.subtree` の区間を使います。
