# 0/1 ナップサックと部分和

## 主な機能

N 個の品物の重さ w、価値 v、容量 C が与えられる。重さと容量は非負整数とする。各品物を高々 1 回選び、総重量 t ごとに価値の総和の最大値を求める。

$$
D_t = \max_{\substack{S \subseteq \{0,\ldots,N-1\} \\ \sum_{i \in S} w_i = t}}
\sum_{i \in S} v_i
\qquad (0 \le t \le C)
$$

- `knapsack_01(w, v, C)` は総重量がちょうど t のときの最大値を t の昇順に返す。重さ t を作れない場合は `None`。
- `knapsack_01_max(w, v, C)` は重さの総和が C 以下での最大値を返す。

いずれも時間 `O(N(C+1))`、追加領域 `O(C+1)`。

## 使い方

```python
from library_codex.algorithm.DynamicProgramming import knapsack_01, knapsack_01_max

w = [2, 3, 4]
v = [3, 7, 5]
assert knapsack_01(w, v, 6) == [0, None, 3, 7, 5, 10, 8]
assert knapsack_01_max(w, v, 6) == 10
```

## 部分和

非負整数列 A から和が t となる部分集合を選ぶ。要素は添字で区別する。

- `subset_sum_possible(A, C)` は作れる和のうち C 以下のものを整数のビット列で返す。第 t ビットが 1 なら和 t を作れる。C を省略すると上限を設けない。
- `subset_sum_restore(A, t)` は和 t を作る添字列を 1 つ返す。作れない場合は `None`、t が 0 なら空列を返す。

```python
from library_codex.algorithm.DynamicProgramming import subset_sum_possible, subset_sum_restore

a = [2, 3, 4]
bits = subset_sum_possible(a, 6)
assert (bits >> 6) & 1
assert subset_sum_restore(a, 6) == [0, 2]
assert subset_sum_restore(a, 1) is None
```
