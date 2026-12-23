# 文字列の周期と各接頭辞の出現回数

## 主な機能

`ababa` は `ab` を繰り返し、最後の `b` を省いた文字列。周期は 2 だが、同じブロックに余りなく分けるなら長さ 5 が必要になる。

- `periods(s)`：重なる部分がすべて一致するずらし幅を、小さい順に返す。
- `min_period(s)`：最小の周期だけを返す。どちらも `exact=True` で、最後のブロックが途中で切れない周期に絞れる。
- `borders(s)`：先頭と末尾が一致する長さを、空列と列全体を除いて返す。
- `prefix_function(s)`：各接頭辞について、それ自身を除いて先頭と末尾が一致する最長の長さを返す。
- `prefix_counts(s)`：先頭の 1 文字、2 文字、… がそれぞれ何回現れるかをまとめて数える。別の本文も指定できる。

## 使い方

```python
from library_codex.string.PrefixFunction import prefix_function, periods, min_period, borders

s = "ababa"
assert prefix_function(s) == [0, 0, 1, 2, 3]
assert borders(s) == [1, 3]
assert periods(s) == [2, 4, 5]
assert min_period(s) == 2
assert min_period(s, exact=True) == 5

s = [1, 2, 1, 2, 1, 2]
assert periods(s, exact=True) == [2, 6]
p = min_period(s, exact=True)
assert s[:p] * (len(s) // p) == s
```

`ababa` を 2 文字ずらすと重なるのは `aba`。ずらした幅が周期の 2、重なった長さが `borders` の 3 に当たる。

## 接頭辞ごとの出現回数

```python
from library_codex.string.PrefixFunction import prefix_counts

assert prefix_counts("ababa") == [6, 3, 2, 2, 1, 1]
assert prefix_counts("aba", text="ababa") == [6, 3, 2, 2]
```

- `counts[k]` は `s[:k]` の出現回数。`text` を省くと `s` 自身の中で数える。
- `counts[3]` は 2。`aba` は本文の半開区間 $$[0,3)$$ と $$[2,5)$$ に現れ、重なっても両方数える。
- `counts[0]` は空列の出現回数。本文の両端と文字の間を合わせて 6 箇所。

## 注意点

- 長さ $$N$$ の列で先頭と末尾の $$k$$ 要素が一致するとき、$$0 < k < N$$ なら $$N-k$$ が周期になる。空でなければ $$N$$ も周期に含める。
- 空列では `min_period` は 0、`periods`、`borders`、`prefix_function` は空リスト。`prefix_counts("")` は `[1]`。
- すべての周期が最小周期の倍数になるとは限らない。例えば `aabaaabaa` の周期は `[4, 7, 8, 9]`。
- 各関数は $$O(N)$$ 時間・空間。長さ $$M$$ の別の本文を指定した `prefix_counts` は $$O(N+M)$$ 時間、返り値を含めて $$O(N+1)$$ 空間。
- 列の一部分で同じ並びが 2 回以上続く極大区間を探す場合は `RunEnumeration` の `run_enumerate` を使う。
