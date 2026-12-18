# 整数の n 乗根

非負整数 `N` と正整数 `n` に対し、次を満たす非負整数 `r` を求める。

$$
r^n \le N < (r+1)^n
$$

## 主な機能

`integer_nth_root(N, n)` は整数演算によるニュートン法で `r` を求める。
`N` のビット長を `B` とすると、`n` が定数のとき多倍長整数演算は `O(log(B+2))` 回。

## 使い方

```python
from library_codex.algorithm.IntegerUtilities import integer_nth_root

assert integer_nth_root(10**30 - 1, 3) == 10**10 - 1
assert integer_nth_root(10**30, 3) == 10**10
```
