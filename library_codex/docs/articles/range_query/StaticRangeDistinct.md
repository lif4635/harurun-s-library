# 区間を一つずつ指定して値の種類数を数える

## 主な機能

`count(l, r)` は `values[l:r]` に何種類の値が含まれるかを返す。前の答えを見てから次の区間を指定できる。

## 使い方

```python
from library_codex.range_query.StaticRangeDistinct import StaticRangeDistinct

query = StaticRangeDistinct([4, 1, 4, 2, 1, 3])

k = query.count(0, 3)
assert k == 2
assert query.count(k, 6) == 4
assert query.count(3, 3) == 0
```

- 最初の半開区間 `[0, 3)` は `[4, 1, 4]` なので 2 種類。
- 左端にその答えを使うと、次の区間 `[2, 6)` は `[4, 2, 1, 3]` なので 4 種類。

## 使い分け

- `StaticRangeDistinct` は各値の最終出現位置を右端ごとに永続セグ木に保存する。構築は期待 $$O(N\log(N+2))$$ 時間、同じオーダーの領域を使い、各問い合わせは $$O(\log(N+2))$$ 時間。
- 区間がすべて分かっているなら、`OfflineRangeDistinct` の `range_distinct(values, queries)` でまとめて数えると、追加領域は $$O(N+Q)$$ で済む。
- どちらも途中で列の要素は変更できない。
