# 整数分割の列挙

## 主な機能

非負整数 $$n$$ を正整数の和で表す。例えば $$7=4+2+1=2+4+1$$ は同じ分割として扱い、項を大きい順に並べた `(4, 2, 1)` だけを返す。

- `parts=k` を指定すると、ちょうど $$k$$ 項の分割だけを作る。
- 出力する項の総数を $$S$$ とすると、全列挙にかかる時間は $$O(1+S)$$。

## 使い方

```python
from library_codex.combinatorics.IntegerPartitions import iter_partitions, integer_partitions, integer_partitions_up_to

assert integer_partitions(7, parts=3) == [(5, 1, 1), (4, 2, 1), (3, 3, 1), (3, 2, 2)]
assert sum(p[0] for p in iter_partitions(7, parts=3)) == 15
assert integer_partitions_up_to(2) == [[()], [(1,)], [(2,), (1, 1)]]
```

- `integer_partitions`：分割のリストを辞書順の大きい方から返す。
- `iter_partitions`：同じ順で一つずつ取り出す。上の例では各分割の最大の項だけを足している。
- `integer_partitions_up_to`：添字 $$i$$ の位置に $$i$$ の分割一覧を格納する。

## 注意点

- $$0$$ の分割は空タプル `()` の 1 通り。指定した項数で分けられないときは 0 通り。
- 逐次列挙の作業領域は項数を指定すれば $$O(k+1)$$、指定しなければ最大 $$O(n+1)$$。
- 分割数だけを求める場合は `PartitionNumbers` の `partition_numbers` を使うと、分割を列挙せずに済む。
