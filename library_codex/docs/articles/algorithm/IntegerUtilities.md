# 整数の n 乗根

非負整数 `N` と正整数 `n` に対し、次を満たす非負整数 `r` を求める。

$$
r^n \le N < (r+1)^n
$$

## 主な機能

`integer_nth_root(N, n)` は n 乗根の小数部分を切り捨てる。
例えば $$5^3 = 125 \le 215 < 216 = 6^3$$ なので、215 の整数立方根は 5。

## 使い方

```python
from library_codex.algorithm.IntegerUtilities import integer_nth_root

assert integer_nth_root(15, 2) == 3
assert integer_nth_root(215, 3) == 5
assert integer_nth_root(216, 3) == 6
assert integer_nth_root(10**30 - 1, 3) == 10**10 - 1
assert integer_nth_root(10**30, 3) == 10**10
```

## 注意点

- 0 の n 乗根は 0。1 乗根は元の整数。
- `N < 0` または `n <= 0` なら `ValueError`。

## 仕組み

64 ビット以内では定数時間。浮動小数点数で近似する場合も、最後は整数のべき乗で大小を判定する。
より大きな整数では平方根に `math.isqrt` を使い、一般の n 乗根には整数のニュートン法を使う。次数を固定すると、ビット長 B に対し多倍長整数演算は `O(log(B+2))` 回。
