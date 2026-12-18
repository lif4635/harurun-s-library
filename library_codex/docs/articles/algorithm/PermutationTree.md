# 順列木

## 主な機能

順列 $$p$$ の空でない半開区間 $$[l,r)$$ のうち、値が連続する整数の集合をなすものを共通区間と呼ぶ。すなわち、

$$
\max_{l\le i<r} p_i-\min_{l\le i<r} p_i=r-l-1.
$$

順列木を構築し、共通区間の個数を求める。列挙もできる。

## 使い方

```python
from library_codex.algorithm.PermutationTree import PermutationTree

tree = PermutationTree([1, 3, 0, 2])
root = tree.root
assert tree.kind[root] == tree.PRIME
assert tree.children(root) == [0, 1, 2, 3]
assert tree.count_intervals() == 5
```

この例の共通区間は長さ 1 の 4 区間と全体の 5 個。`intervals()` で列挙すると、出力数は最悪で $$O(N^2)$$ になる。

## 節点の種類

`tree.kind[v]` は次のいずれかを表す整数。子は位置の昇順に並ぶ。

- `LEAF`：長さ 1 の区間。
- `LINEAR_ASC`、`LINEAR_DESC`：子の値域が昇順または降順に並ぶ。連続する子をいくつかまとめた区間も共通区間になる。
- `PRIME`：連続する子を 2 個以上まとめて共通区間になるのは、すべての子を選ぶ場合だけ。

## 節点の情報

- 節点 `v` の区間は `[tree.left[v], tree.right[v])`。値の最小値・最大値は `tree.minimum[v]`、`tree.maximum[v]`。
- `tree.parent[v]` は親の番号。根では `-1`。
- `tree.children(v)` は子の番号のリストを返す。返り値はコピーだが、木が保持する配列は変更しない。
