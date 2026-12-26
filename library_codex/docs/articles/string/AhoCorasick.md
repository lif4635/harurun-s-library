# 複数の語の出現回数と一致位置

## 主な機能

- `count_matches(text)` はすべての語の出現回数を合計する。$$O(T+1)$$。
- `count_by_pattern(text)` は登録順、`count_by_id(text)` は指定した ID ごとに回数を返す。$$O(T+P+1)$$。
- `finditer(text)` は一致を終わった順に列挙する。$$O(T+Z+1)$$。

本文の長さを $$T$$、登録数を $$P$$、重複を含む一致数を $$Z$$ とする。いずれも構築後の計算量。

## 使い方

### 重なる一致を数える

`"ababa"` には `"aba"` が位置 0 と 2 に、`"ba"` が位置 1 と 3 にある。この 2 語に同じ ID を付けると、合わせて 4 回と数えられる。

```python
from library_codex.string.AhoCorasick import AhoCorasick

ac = AhoCorasick("ab")
assert ac.add("aba", "x") == 0
assert ac.add("ba", "x") == 1
assert ac.add("bb", "y") == 2
ac.build()

assert ac.count_matches("ababa") == 4
assert ac.count_by_pattern("ababa") == [2, 2, 0]
assert ac.count_by_id("ababa") == {"x": 4, "y": 0}
assert ac.count_by_pattern("abba") == [0, 1, 1]
```

### 開始位置と終了位置

```python
assert ac.match_positions("ababa") == [[0, 2], [1, 3], []]
assert list(ac.finditer("ababa", internal=True)) == [(3, 0), (3, 1), (5, 0), (5, 1)]
```

- `match_positions` の各リストは登録順。中身は開始位置。
- `finditer` の最初の組 `(3, 0)` は、登録番号 0 の語が半開区間 $$[0,3)$$ で一致したことを表す。右端の 3 は含まない。
- `internal=True` を外すと、登録番号の代わりに指定した ID が入る。

## 辞書の作り方

- 使う文字が少ないときは `AhoCorasick("abc")` のように指定する。状態数を $$V$$、文字の種類を $$\sigma$$ とすると、遷移表は $$V\sigma$$ 個の整数を持つ。既定では表を埋めて 1 文字ずつ定数時間で進む。
- 種類が多い場合は `AhoCorasick()` とし、実際にある辺だけを辞書で持つ。辞書の操作は平均定数時間としている。
- 検索を始めると自動で構築され、それ以降は登録できない。空の語は本文の先頭と各文字の直後、計 $$T+1$$ 回一致する。
- API 表では登録語の長さの合計を $$L$$、最大長を $$H$$ とする。
