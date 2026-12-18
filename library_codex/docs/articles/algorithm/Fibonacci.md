# フィボナッチ数

非負整数 `n` に対し、次の数列の第 `n` 項を求める。

$$
F_0=0,\quad F_1=1,\quad F_{i+2}=F_{i+1}+F_i\quad(i\ge 0)
$$

## 主な機能

- `fibonacci(n)` は第 `n` 項を整数で返す。
- `fibonacci(n, m)` は第 `n` 項を正整数 `m` で割った余りを返す。

いずれも整数演算は `O(log(n+2))` 回。法を指定しない場合、答えのビット長は `n` に比例する。

## 使い方

```python
from library_codex.algorithm.Fibonacci import fibonacci

assert fibonacci(10) == 55
assert fibonacci(10, 7) == 6
```
