# 一点更新と区間和

## 主な機能

配列の値を一つずつ変えながら、区間の合計を求める。要素がすべて非負なら、先頭から何個足すと指定の値に届くかもわかる。

## 使い方

```python
from library_codex.fenwick_tree.BIT import BIT

bit = BIT([2, 0, 3])
assert bit.sum0(2) == 2
assert bit.sum(1, 3) == 3
assert bit.bisect_left(2) == 1
assert bit.bisect_right(2) == 2
assert bit.bisect_left(6) == 4
```

先頭から 0 個、1 個、2 個、3 個取ったときの和は順に `[0, 2, 2, 5]`。

- `bisect_left(2)`：初めて 2 以上になるのは 1 個目。
- `bisect_right(2)`：2 以下に収まるのは 2 個まで。途中の 0 も数える。
- `bisect_left(6)`：全部足しても届かないので、長さに 1 を足した 4 を返す。

```python
bit.add(1, 4)
bit.set(2, -1)
assert bit.get(1) == 4
assert bit.tolist() == [2, 4, -1]
assert bit.sum(1, 3) == 3
```

## 注意点

- `BIT(n)` は長さ n のゼロ列を作る。`build(arr)` は同じ長さの列で全体を置き換える。
- `sum(l, r)` は半開区間 `[l, r)` の和。`sum0(r)` は `sum(0, r)` と同じ。空区間の和は 0。
- 負の添字、範囲外の位置や端点、`l > r` は `IndexError`。右端には n を指定できる。
- 負の要素があっても更新と区間和は使える。累積和の探索は全要素が非負のときに限る。
- `w <= 0` なら `bisect_left(w)` は 0。`bisect_right(w)` に負の値を渡すと `ValueError`。
- 元の配列の値を確認するには `tolist()` を使う。`data` は区間和を保存する内部配列。
