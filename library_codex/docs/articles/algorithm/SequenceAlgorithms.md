# 最長増加部分列の長さと復元

## 主な機能

元の順序のまま要素を選び、値が増え続ける部分列を作る。連続した区間でなくてもよい。

- `lis(values)` で最長の長さを求める。`restore=True` なら、選んだ添字と値も分かる。
- `lis_lengths(values)` で、各位置を必ず末尾にする場合の最長の長さを求める。
- どちらも長さ N の入力に対して `O(N log(N+1))`。重みの合計を最大化したい場合は `weighted_lis` を使う。

## 使い方

```python
from library_codex.algorithm.SequenceAlgorithms import lis, lis_lengths

a = [1, 3, 2, 4, 0]
size, indices, seq = lis(a, restore=True)
assert size == 3
assert indices == [0, 2, 3]
assert seq == [1, 2, 4]
assert lis_lengths(a) == [1, 2, 2, 3, 1]
```

- `indices`: 元の配列のどの位置を使ったか。最長になる選び方のうち1つを返す。
- `seq`: その位置にある値を選んだ順に並べた列。
- `lis_lengths(a)[4]`: 最後の 0 を必ず使うので 1。先頭からそこまでの最長の長さ 3 とは違う。

## 山型の部分列

右からも同じ処理をすると、その位置から右に向かって減少する部分列の長さが分かる。左右を足して、頂点を二重に数えた分を引く。

```python
a = [1, 4, 2, 3, 2, 1]
up = lis_lengths(a)
down = lis_lengths(reversed(a))[::-1]
assert max(x + y - 1 for x, y in zip(up, down)) == 5
```

- 同じ値を続けて選ぶ場合は `strict=False`。例えば `lis([1, 1, 2], strict=False)` は 3。
- 空列の長さは 0。山型の例で左右とも1回以上の増減が必要なら、両側の長さが 2 以上の位置だけを候補にする。

## 転倒数・座標圧縮・区間併合

```python
from library_codex.algorithm.SequenceAlgorithms import coordinate_compress, inversion_count, merge_intervals

assert inversion_count([3, 1, 1]) == 2
keys, rank = coordinate_compress([50, 10, 50])
assert keys == [10, 50] and rank == {10: 0, 50: 1}
assert merge_intervals([(1, 3), (3, 5)]) == [(1, 5)]
```

- 転倒数では同じ値の組は数えない。座標圧縮では同じ値に同じ順位が付く。
- 区間は半開区間。例の `[1, 3)` と `[3, 5)` を分けたままにしたい場合は `merge_adjacent=False`。

## 参考

[qandori/cp-library の LIS](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/sequence/lis.hpp)
