# 二分探索と k 番目に小さい値

## 主な機能

偽となる端点 `f` と真となる端点 `t` の間で判定条件が単調なとき、真となる側の境界を求める。

- `binary_search_int` は `f < t` なら条件を満たす最小の整数、`t < f` なら最大の整数を返す。判定は `O(log(|t-f|+1))` 回。
- `binary_search_float` は指定回数の二分探索後に真の側の端点を返す。既定は 80 回。
- `kth_element(a, k)` は長さ `N` の列 `a` を変更せず、重複を含めて `sorted(a)[k]` を返す。`0 <= k < N`。最悪 `O(N log(N+1))` 時間。

## 使い方

```python
from library_codex.algorithm.Search import binary_search_int, binary_search_float, kth_element

assert binary_search_int(lambda x: x * x >= 10, 0, 10) == 4
assert binary_search_int(lambda x: x * x <= 10, 10, 0) == 3
x = binary_search_float(lambda x: x * x >= 10, 0.0, 10.0)
assert 10 <= x * x < 10 + 1e-12
assert kth_element([4, 1, 1, 3], 1) == 1
```
