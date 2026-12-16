# 重みの合計が最大になる増加部分列

## 主な機能

左から順に花を選び、高さが増えていくようにしたい。各花に点数があるとき、合計点の最大値と、どの花を選ぶとよいかを求める。

長さを最大にする通常の LIS と違い、少ない本数で高得点になるならそちらを選ぶ。高さと点数の列を渡すと、次のどちらも要素数 N に対して期待 `O(N log(N+1))` 時間で求められる。

- `weighted_lis(values, weights)`: どこで終えてもよいときの最高点。
- `weighted_lis_values(values, weights)`: 各花を必ず最後に選ぶときの最高点の列。

## 使い方

```python
from library_codex.optimization.WeightedLIS import weighted_lis, weighted_lis_values

heights = [1, 4, 2, 2, 3, 5]
points = [3, 9, 5, 6, 2, 4]
score, indices, chosen = weighted_lis(heights, points, restore=True)
assert (score, indices, chosen) == (16, [0, 1, 5], [1, 4, 5])
assert weighted_lis(heights, points, strict=False) == 20
assert weighted_lis_values(heights, points) == [3, 12, 8, 9, 11, 16]
assert weighted_lis_values([1, 2, 3], [3, -2, 5]) == [3, 1, 8]
assert weighted_lis([1, 2], [-5, -2]) == 0
assert weighted_lis([1, 2], [-5, -2], allow_empty=False) == -2
```

`restore=True` なら次の3つを返す。省略すると合計点だけを返す。

- `score`: 選んだ花の合計点。例では `3 + 9 + 4 = 16`。
- `indices`: 選んだ花の元の添字。例では `[0, 1, 5]`。
- `chosen`: その順に並べた高さ。例では `[1, 4, 5]`。

高さ `[1, 2, 3, 5]` の4本を選べるが、最大でも15点。高さ4の花を残した3本のほうが1点高い。`strict=False` では同じ高さが続いてもよく、`[1, 2, 2, 3, 5]` で20点になる。

`weighted_lis_values` の結果の `i` 番目は「添字 `i` までの最高点」ではなく「添字 `i` の花で終わる最高点」。点数が `[3, -2, 5]` の例では、2本目で終わるには必ず2点を失うので1点。3本目で終わるときは2本目を飛ばして8点になる。

## 仕組み

高さを座標圧縮し、各高さで終わる部分列の最高点を BIT に保存する。左から花を1本ずつ見て、それより低い高さまでの最高点に今の点数を足す。`strict=False` なら同じ高さまでを調べる。

0点以下の花は途中から取り除いても順序を保てるので、BIT の更新は正の点数の花だけでよい。`weighted_lis` で合計だけを求める場合は、正の点数が付いた高さの種類数を U として追加空間は `O(U+1)`。選び方を復元する場合や各末尾の答えを求める場合は `O(N+1)` になる。

## 注意点

- `allow_empty=True` では全ての点数が0以下なら何も選ばない。`False` なら最も点数の高い花を1本選ぶ。
- 高さと点数の個数が違う場合や、空の入力で `allow_empty=False` を指定した場合は `ValueError`。
- 最高点になる選び方が複数ある場合はそのうち1つを返す。

## 参考

[qandori/cp-library の Weighted LIS](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/sequence/weighted_lis.hpp)
