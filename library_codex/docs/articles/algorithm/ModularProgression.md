# 等差数列の剰余列の分割

整数 `a, b`、非負整数 `n`、正整数 `m` に対し、次の数列を添字と値がともに等差数列となる部分列に分割する。

$$
A_i=(ai+b)\bmod m \qquad (0\le i<n)
$$

## 主な機能

`split_mod_progression(a, b, n, m)` は各部分列を `(x, y, dx, dy, length)` で表す。各添字はちょうど一度現れる。

$$
A_{x+t\,dx}=(y+t\,dy)\bmod m \qquad (0\le t<\mathrm{length})
$$

`dy` は部分列の公差と `m` の倍数だけ異なることがある。部分列の個数を `R` とすると、計算量は `O(sqrt(n) + R)`。

## 使い方

```python
from library_codex.algorithm.ModularProgression import split_mod_progression

values = [None] * 6
for x, y, dx, dy, length in split_mod_progression(4, 1, 6, 7):
    for t in range(length):
        values[x + t * dx] = (y + t * dy) % 7
assert values == [1, 5, 2, 6, 3, 0]
```

この例では添字の偶奇で分かれ、いずれも `dy=8` だが実際の公差は1。
