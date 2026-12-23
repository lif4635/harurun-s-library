# 一次式を割った商の総和と余りの個数

## 主な機能

- `floor_sum(n, m, a, b)` は $$0\le i<n$$ について、$$ai+b$$ を $$m$$ で割った商を足す。商は負の無限大に向かって切り捨てる。
- `mod_affine_range_count` は、指定した範囲の整数 $$x$$ のうち、$$(ax+b)\bmod m$$ が指定区間に入るものを数える。

どちらも $$O(\log(m+1))$$ 回の整数演算で求める。

## 使い方

```python
from library_codex.number_theory.FloorSum import floor_sum, mod_affine_range_count

assert floor_sum(4, 5, 2, -1) == 0
assert mod_affine_range_count(2, 1, 5, 5, 4) == 4
assert mod_affine_range_count(2, 1, 5, 5, 4, x_start=-3, y_start=2) == 3
```

- `floor_sum`：商は `[-1, 0, 0, 1]`。最初の項は `-1 // 5` なので −1。
- 下限を省略：$$0\le x<5$$ で、余りが 4 未満になる整数は $$x=0,1,2,3$$。
- 下限を指定：$$-3\le x<5$$ で、余りが 2 以上 4 未満になる整数を数える。余りは順に `[0, 2, 4, 1, 3, 0, 2, 4]` で、該当するのは $$x=-2,1,3$$。

## 注意点

- `x_start` と `y_start` はそれぞれ省略すると 0。どちらの区間も左端を含み、右端を含まない。
- $$m>0$$ とし、余りの区間は $$[0,m)$$ の中に取る。空区間なら 0、左右が逆なら `ValueError`。
- $$a,b$$ と整数の範囲の両端は負でもよい。同じ余りが何度も出れば、その都度数える。
