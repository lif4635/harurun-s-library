# Mo のアルゴリズム

## 主な機能

長さ N の列 A と Q 個の半開区間が与えられる。各区間に対して次の値を求める。

$$
\mathrm{ans}_i = F(A[l_i:r_i]) \qquad (0 \le l_i \le r_i \le N)
$$

左右の端での要素の追加・削除に合わせて F の値を更新できるとする。`Mo(N, Q)` では区間の並べ替えに `O(Q log(Q+1))` 時間、端点の移動に `O(N√Q + Q)` 回の追加・削除を要する。

## 使い方

区間内の異なる値の個数を求める。`run` の初期区間は `[0, 0)`。追加・削除には要素の添字が渡される。

```python
from collections import Counter
from library_codex.algorithm.RangeQueries import Mo

a = [1, 2, 1, 3]
queries = [(1, 4), (0, 3), (2, 2)]
mo = Mo(len(a), len(queries))
for l, r in queries:
    mo.add_query(l, r)

cnt = Counter()

def add(i):
    cnt[a[i]] += 1

def remove(i):
    cnt[a[i]] -= 1
    if cnt[a[i]] == 0:
        del cnt[a[i]]

ans = mo.run(add, add, remove, remove, lambda: len(cnt))
assert ans == [3, 2, 0]
```

`ans[i]` は `i` 番目に登録した区間の答え。左右で操作が異なる場合は、左に追加、右に追加、左から削除、右から削除の順に関数を渡す。
