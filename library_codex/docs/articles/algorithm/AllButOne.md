# 1 要素を除いた積

## 主な機能

モノイド上の長さ N の列 A に対し、各位置 i の要素を除いた積を元の順序で求める。

$$
B_i = (A_0 \cdots A_{i-1})(A_{i+1} \cdots A_{N-1})
\qquad (0 \le i < N)
$$

`all_but_one(A, op, identity)` は二項演算 `op` を 3N 回呼び、列 B を返す。空積は単位元 `identity` とする。可換性も逆元も必要ない。

## 使い方

```python
from operator import add, mul
from library_codex.algorithm.AllButOne import all_but_one

assert all_but_one(["a", "b", "c"], add, "") == ["bc", "ac", "ab"]
assert all_but_one([2, 0, 5], mul, 1) == [0, 10, 0]
assert all_but_one([7], mul, 1) == [1]
```
