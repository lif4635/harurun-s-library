# 整数キーの安定ソートと置換

## 主な機能

長さ N の非負整数列 K に対し、組の辞書順で次を満たす置換 P を求める。

$$
(K_{P_0}, P_0) < (K_{P_1}, P_1) < \cdots < (K_{P_{N-1}}, P_{N-1})
$$

- `bucket_sort_permutation(K)` は最大キーを M として `O(N+M)` 時間で P を求める。
- `permute(A, P)` は `A[P[i]]` を第 i 項とする列を `O(N)` 時間で返す。
- `permutation_power(P, k)` は置換 P の整数 k 乗を `O(N)` 時間で求める。k が −1 なら逆置換となる。

## 使い方

```python
from library_codex.algorithm.Sorting import bucket_sort_permutation, permutation_power, permute

p = bucket_sort_permutation([2, 0, 0, 1])
assert p == [1, 2, 3, 0]
a = ["a", "b", "c", "d"]
b = permute(a, p)
assert b == ["b", "c", "d", "a"]
assert permute(b, permutation_power(p, -1)) == a
```

最大値が大きい非負整数列の整列には基数ソートを使える。`bits` は全要素が収まるビット幅にする。

```python
from library_codex.algorithm.Sorting import radix_sort_nonnegative

assert radix_sort_nonnegative([10**12, 3, 0]) == [0, 3, 10**12]
```
