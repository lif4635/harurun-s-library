# 親配列で与えられた木の部分木を区間で扱う

## 主な機能

各頂点の親が分かっていれば、隣接リストを作らずに部分木の和や最大値を区間クエリで扱える。頂点を深さ優先順に並べると、頂点 `v` とその子孫がひと続きになる。

`SubtreeIndex(parents)` の構築は `O(N)`。部分木の区間の取得と祖先判定はそれぞれ `O(1)`。LCA や距離が不要で、部分木だけを扱うときに使う。

## 使い方

頂点の値が変わらない場合は、深さ優先順に累積和を作っておくと、どの部分木の和も `O(1)` で求められる。

```python
from itertools import accumulate
from library_codex.tree_query.SubtreeIndex import SubtreeIndex

tree = SubtreeIndex([-1, 0, 0, 1, 1])
values = [10, 20, 30, 40, 50]
prefix = list(accumulate((values[v] for v in tree.order), initial=0))

l, r = tree.subtree(1)
assert tree.order[l:r] == [1, 3, 4]
assert prefix[r] - prefix[l] == 110
assert tree.subtree(1, edge=True) == (2, 4)
assert tree.is_ancestor(1, 4)
```

- `order`: 頂点番号を訪問順に並べた配列。この例では `[0, 1, 3, 4, 2]`。
- `tin[v]`: 頂点 `v` の位置。頂点の値を更新するときは、BIT やセグ木のこの位置を更新する。
- `tout[v]`: 部分木の直後の位置。`subtree(1)` が返す半開区間は `[1, 4)` で、頂点数は `r - l`。

辺の値は子の位置に置く。`edge=True` では、親から頂点 `1` へ入る辺を除き、部分木の中の辺 `1→3` と `1→4` に対応する半開区間 `[2, 4)` が得られる。葉なら空区間になる。

## 仕組み

構築中は `tin` に最初の子、`tout` に次の兄弟を記録する。子へ降りたら親配列を使って戻れるので、再帰やスタックは不要。各頂点に入るときと出るときに、使い終えた記録を区間の左端と右端で上書きする。

## 注意点

- `parents[v]` は頂点 `v` の親。各根には `-1` を指定する。親の番号が子より大きくてもよい。
- 空配列や根が複数ある森も扱える。根どうし、同じ親を持つ子どうしはそれぞれ頂点番号の昇順に訪れる。
- 自分自身も祖先に含める。別の木の頂点どうしは祖先関係にない。
- 親番号が範囲外の場合や、親をたどって閉路ができる場合は `ValueError`。

## 参考

[qandori/cp-library の SubtreeIndex](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/tree/subtree_index.hpp)
