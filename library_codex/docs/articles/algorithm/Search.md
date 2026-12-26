# 二分探索と k 番目に小さい値

## 主な機能

- `kth_element(a, k)` は $$0 \le k < N$$ で `sorted(a)[k]` と同じ値を返す。元の列は並べ替えず、重複も一つずつ数える。長さ $$N$$ に対して最悪 $$O(N \log N)$$。
- `binary_search_int` は条件を満たす最小または最大の整数を求める。両端の差が $$D$$ なら判定は $$O(\log(D+1))$$ 回。
- `binary_search_float` は条件が切り替わる位置を、条件を満たす側から近似する。判定は既定で 80 回。

## 使い方

### 2 番目に小さい値・大きい値

昇順に並べると `[1, 1, 3, 4]`。小さい方から 2 番目も `1` になる。大きい方から $$k$$ 番目を選ぶときは、$$1 \le k \le N$$ に対して `len(a) - k` を渡す。

```python
from library_codex.algorithm.Search import kth_element

a = [4, 1, 1, 3]
assert kth_element(a, 1) == 1
assert kth_element(a, len(a) - 2) == 3
assert a == [4, 1, 1, 3]
```

### 条件を満たす側の境界

判定が偽になる端点、真になる端点の順に渡す。両端の間で真偽が一度だけ切り替わることが前提。

```python
from library_codex.algorithm.Search import binary_search_int, binary_search_float

assert binary_search_int(lambda x: x * x >= 10, 0, 10) == 4
assert binary_search_int(lambda x: x * x <= 10, 10, 0) == 3
x = binary_search_float(lambda x: x * x >= 10, 0.0, 10.0)
assert 10 <= x * x < 10 + 1e-12
```

## 順位を一つだけ調べるとき

- 最小・最大だけなら `min(a)`・`max(a)` でもよい。既に昇順なら `a[k]` で取れる。
- 未整列の列で端に近い順位を選ぶ場合は、一部の要素を見て候補を絞る。例えば抜き出した中の 2 番目に小さい値が `7` なら、列全体の 2 番目も `7` 以下。同じ値が並んでもこの上限は使える。
- 同じ列で多くの順位を調べるなら、一度だけ `b = sorted(a)` を作って `b[k]` を読む。
