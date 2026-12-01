# 個数制限付きナップサック

品物の重さ・価値・使える個数から、各総重量で達成できる最大価値を求めます。

## 主な機能

- `knapsack_bounded(weights, values, counts, capacity)` は、種類数をN、容量をWとして `O(N(W+1))` 時間・`O(W+1)` 空間で計算します。個数の合計には比例しません。
- 重さは非負整数、価値は負でも使えます。各品物を使わない選択もできます。
- 総重量をちょうど指定する問題と、容量以下で最大化する問題の両方に使えます。

## 使い方

```python
from library_codex.optimization.BoundedKnapsack import knapsack_bounded

dp = knapsack_bounded([2, 3], [3, 5], [2, 1], 7)
assert dp == [0, None, 3, 5, 6, 8, None, 11]
print(dp)
print(max(v for v in dp if v is not None))
```

- `dp`: `[0, None, 3, 5, 6, 8, None, 11]`。
- `dp[s]`: 重さがちょうどsとなる選び方の最大価値。作れない重さは`None`。
- 最後の行: 容量7以下の最大価値`11`。

## 仕組み

重さwで割った余りごとにDPを分け、使える個数に対応する窓の最大値を単調キューで管理します。品物を1個ずつ展開せず、各種類につきDP全体を一度処理します。

## 注意点

- 重さ0の品物は、価値が正なら全個、0以下なら0個使います。
- 返り値は価値の表です。使った品物の復元は行いません。
- 価値が負でも、重さをちょうど合わせるために必要な状態は捨てません。
- `weights`・`values`・`counts`の長さは揃えてください。負の重さ・個数・容量は`ValueError`です。

## 参考

[kemuniku/cplib のナップサック](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/utils/knapsack.nim)を機能選定の参考にしています。こちらは重さごとの厳密な到達状態を返す単調キュー実装です。
