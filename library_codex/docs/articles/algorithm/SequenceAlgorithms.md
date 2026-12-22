# 最長増加部分列の長さ・個数・復元

## 主な機能

数列 $$a$$ に対し、次を満たす添字列の最大長 $$k$$ を求める。

$$
i_1<\cdots<i_k,\qquad a_{i_1}<\cdots<a_{i_k}
$$

- `lis(a, restore=True)` は長さ・添字列・値の列を返す。
- `lis_count(a)` は最大長と、その長さになる添字列の個数を返す。
- `lis_lengths(a)[i]` は末尾を `a[i]` に固定したときの最大長。
- `strict=False` では広義単調増加を許す。

いずれも長さ $$N$$ の列に対し、比較は $$O(N\log N)$$ 回。個数の集計にはさらに $$O(N)$$ 回の整数演算を使う。

## 使い方

### 同じ値が 2 回ある場合

```python
from library_codex.algorithm.SequenceAlgorithms import lis_count

a = [1, 2, 2, 3]
assert lis_count(a) == (3, 2)
assert lis_count(a, strict=False) == (4, 1)
assert lis_count(a, mod=2) == (3, 0)
```

- 狭義増加では、添字が `[0, 1, 3]` と `[0, 2, 3]` の 2 通り。どちらも値は `[1, 2, 3]`。
- `strict=False` なら 2 を両方選べるので、最長は 4 要素すべてを選ぶ 1 通り。
- `mod` に正の整数を渡すと、個数だけが余りになる。省略すると正確な個数を返す。桁数が大きいと整数演算に時間がかかる。
- 空列では何も選ばない 1 通り。`lis_count([])` は `(0, 1)`。

### 1 通り復元する

```python
from library_codex.algorithm.SequenceAlgorithms import lis, lis_lengths

a = [1, 3, 2, 4, 0]
size, indices, seq = lis(a, restore=True)
assert size == 3
assert indices == [0, 2, 3]
assert seq == [1, 2, 4]
assert lis_lengths(a) == [1, 2, 2, 3, 1]
```

## 山型の部分列

右からも同じ処理をすると、その位置から右に向かって減少する部分列の長さが分かる。左右を足して、頂点を二重に数えた分を引く。

```python
a = [1, 4, 2, 3, 2, 1]
up = lis_lengths(a)
down = lis_lengths(reversed(a))[::-1]
assert max(x + y - 1 for x, y in zip(up, down)) == 5
```

- 例えば `lis([1, 1, 2], strict=False)` は 3。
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

## 個数の求め方

各位置を、その位置で終わる最長の長さごとに分ける。同じ長さの位置を左から見ると、値は増えない。増えていれば、後の要素を前の部分列に付け足して、もっと長くできる。

長さ $$k$$ の位置について、長さ $$k-1$$ のグループから、それより左にあって値が小さい位置を探す。各位置で終わる最長部分列の個数を足せばよい。広義増加なら等しい値も含める。

左にある位置はグループの先頭側、値が小さい位置は末尾側にまとまる。両方を満たす範囲の両端は右にしか動かないので、範囲に入る分を足し、外れる分を引いて合計を更新する。

## 参考

[qandori/cp-library の LIS（長さと復元）](https://github.com/qandori/cp-library/blob/f3518fd4c80ba70badd091d2c0623edbb17c4bbe/sequence/lis.hpp)
