# トライの親と失敗リンク

## 主な機能

`"aba"` の末尾には `"ba"` と `"a"` がある。どちらも登録語の接頭辞なら、失敗リンクをたどると `"aba" → "ba" → "a" → ""` の順に得られる。

`aho_links(patterns)` は、合計長 $$L$$ の $$P$$ 語について、親・失敗リンク・各語の終点を期待 $$O(L+P+1)$$ 時間で求める。

## 使い方

```python
from library_codex.string.AhoCorasickLinks import aho_links

parent, failure, terminal = aho_links(["aba", "ba", "a"])
aba, ba, a = terminal
assert terminal == [3, 5, 1]
assert parent[aba] == 2
assert failure[aba] == ba
assert failure[ba] == a
assert failure[a] == 0
```

頂点は順に `["", "a", "ab", "aba", "b", "ba"]`。初めて現れた接頭辞に番号を振る。

- `parent[v]`：末尾を1文字除いた頂点。`"aba"` の親は `"ab"`。
- `failure[v]`：先頭を1文字ずつ削り、残りが初めてトライに現れたときの頂点。`"aba"` なら `"ba"`。登録語が `"aba"` だけなら `"ba"` はないので `"a"`。
- `terminal[i]`：入力の $$i$$ 番目の語の頂点。同じ語は同じ番号、空の語は 0。

## 注意点

- 根の親と失敗リンクはどちらも 0。リンクをたどるループは 0 で止める。`Trie.parent[0]` は -1。
- 本文中の出現回数や一致位置も求める場合は `AhoCorasick` を使う。
