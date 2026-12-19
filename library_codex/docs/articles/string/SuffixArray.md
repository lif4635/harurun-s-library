# 接尾辞配列と部分文字列の出現位置

## 主な機能

長さ $$N$$ の文字列 $$S$$ の各位置 $$i$$ を、そこから始まる接尾辞 `S[i:]` の辞書順に並べた配列を `sa` とする。

- `suffix_array(S)` — 配列だけが欲しいときに使う。英小文字なら `O(N)`。
- `SuffixArray(S)` — 同じ本文で繰り返し検索する。長さ $$M$$ の空でない文字列を探すときは `O(M log(N+2))`。
- `index.lcp_suffix(i, j)` — 2 つの接尾辞が先頭から何文字一致するかを求める。初回の前処理後は `O(1)`。

## 使い方

```python
from library_codex.string.SuffixArray import SuffixArray

index = SuffixArray("banana")
assert index.sa == [5, 3, 1, 0, 4, 2]
l, r = index.search("ana")
assert (l, r) == (1, 3)
assert index.sa[l:r] == [3, 1]
assert index.count("ana") == 2
assert index.occurrences("ana", True) == [1, 3]
```

- `[l, r)` は **接尾辞配列の区間**。出現回数は `r - l`。
- `sa[l:r]` は **本文中の開始位置**。`"ana"` が `"anana"` より前に並ぶので、位置 3 が位置 1 より先に来る。

### 本文の一部と同じ文字列を探す

```python
p = index.substring(1, 4)
assert index.search(p) == (1, 3)
assert index.lcp_suffix(1, 3) == 3
assert index.compare_substring(1, 4, 3, 6) == 0
```

`p` は本文の半開区間 `[1, 4)` を参照する。文字列のコピーは作らない。同じ本文なら既知の出現位置から検索でき、前後の接尾辞がどちらも一致しなければ `O(1)` で終わる。

## 注意点

- 見つからないときは辞書順での挿入位置を両端に返す。
- `sa` に空の接尾辞は含まれない。空文字列の検索結果は `[0, N)`。空の接尾辞も並べたいときは `index.with_empty()` を使う。
- 接尾辞間の共通接頭辞長を調べるための表は、必要になったときに一度だけ `O(N)` 時間・領域で作る。同じ本文の部分文字列の検索にも使い、構築後は `O(log(N+2))` で検索できる。
