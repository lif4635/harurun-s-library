# 文字列の出現位置を調べる

## 主な機能

長さ $$N$$ の本文から、長さ $$M$$ の文字列が始まる位置をすべて求める。重なる出現も数える。

- `kmp_search(text, pattern)` — 1 種類だけ探す。位置の昇順で `O(N+M)`。
- `StringSearch(text)` — 同じ本文で何種類も探す。接尾辞配列を一度作り、1 件あたり `O((M+1) log(N+2))` で出現回数を求める。

## 使い方

```python
from library_codex.string.StringSearch import StringSearch, kmp_search

assert kmp_search("banana", "ana") == [1, 3]
s = StringSearch("banana")
assert s.count("ana") == 2
assert s.occurrences("ana") == [3, 1]
assert s.occurrences("ana", sort_positions=True) == [1, 3]
assert s.lcp(1, 3) == 3
```

- `occurrences` は接尾辞の辞書順。`"ana"` が `"anana"` より先に来る。
- `lcp(1, 3)` は位置 1 と 3 から読み始めて一致する文字数。共通部分は `"ana"`。

## 注意点

- 空文字列を探すと、`kmp_search` は末尾を含む $$N+1$$ 個の位置を返す。
- KMP 法の表だけが必要なら `PrefixFunction` の `prefix_function(pattern)` を使う。
- `StringSearch` は空の接尾辞を除いた $$N$$ 個の位置だけを対象とする。
