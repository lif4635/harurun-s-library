# 並列二分探索

## 主な機能

共通の更新列の先頭 t 個を適用した後の判定を `P_i(t)` とする。各判定は t について単調で、`ok` 回で真、`ng` 回で偽とする。判定ごとに次の更新回数を求める。

$$
\mathrm{ans}_i =
\begin{cases}
\min \{t \mid \mathrm{ng} < t \le \mathrm{ok},\ P_i(t)\} & (\mathrm{ng} < \mathrm{ok}) \\
\max \{t \mid \mathrm{ok} \le t < \mathrm{ng},\ P_i(t)\} & (\mathrm{ok} < \mathrm{ng})
\end{cases}
$$

`U = max(ok, ng)`、判定数を `Q` とすると、二分探索の各段で初期化は 1 回、更新は高々 `U` 回、判定は高々 `Q` 回。段数は `O(log(|ok-ng|+1))`。

## 使い方

異なる値が `k[i]` 種類以上現れる最短の接頭辞の長さを求める。

```python
from library_codex.algorithm.ParallelBinarySearch import parallel_binary_search

a = [2, 3, 2, 1]
k = [1, 2, 3]
seen = set()

def update(t):
    seen.add(a[t])

def check(i):
    return len(seen) >= k[i]

ans = parallel_binary_search(len(k), len(a), 0, seen.clear, update, check)
assert ans == [1, 2, 4]
```

`update(t)` は `t` 回更新した状態に次の更新を加える。`ans[i]` は更新回数であり、最後に加えた要素の添字は `ans[i] - 1`。
