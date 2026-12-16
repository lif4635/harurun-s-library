# 固定した配列でしきい値を満たす位置を探す

## 主な機能

`StaticThresholdSearch` は、値の更新がない配列で「左から見て最初に7以上になる位置」「右から見て最後に3未満になる位置」などを探します。配列は未整列で構いません。構築はO(N)、検索は最悪O(log(N+2))、保持領域はO(N)です。

## 使い方

```python
from library_codex.range_query.StaticThresholdSearch import StaticThresholdSearch

a = [2, 7, 1, 7, 4]
high = StaticThresholdSearch(a)
assert high.next(2, 7) == 3
assert high.prev(3, 7) == 1
assert high.first(1, 4, 7) == 1
assert high.last(1, 4, 7) == 3
assert high.next(0, 7, strict=True) == len(a)

low = StaticThresholdSearch(a, smaller=True)
assert low.first(0, 4, 2) == 0
assert low.first(0, 4, 2, strict=True) == 2
```

- `next(l, x)` は `[l, N)` の最初、`prev(r, x)` は `[0, r)` の最後を探します。`prev(3, 7)` は添字3を含まないので、答えは1です。
- `first(l, r, x)` と `last(l, r, x)` は半開区間 `[l, r)` に限定します。
- 標準は「以上」、`smaller=True` で「以下」です。`strict=True` を指定すると、それぞれ「より大きい」「未満」になります。
- 返り値は値ではなく添字です。見つからない場合は、左右とも検索区間の端ではなく配列全体の長さ `N` を返します。

## 仕組み

16要素ずつのブロックに分け、各ブロックの最大値（`smaller=True` なら最小値）だけで木を作ります。開始位置を含むブロック内で見つからなければ、条件を満たす最寄りのブロックを木で探し、その中を調べます。

## 注意点

- 初期配列は浅くコピーします。値の更新も必要なら `SegTree` の `max_right`・`min_left` を使います。
- 要素としきい値は `<` で大小を比較でき、比較結果が変わらないことが必要です。NaNは使えません。

## 参考

- [qandoriのStatic Threshold Search](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/data_structure/static_threshold_search.hpp)
