# 各位置から先頭と一致する長さを求める

## 主な機能

`z_algorithm(s)` は、位置 $$i$$ から読み始めたときに先頭と何要素続けて一致するかを、すべての位置について求める。長さ $$N$$ の列で $$O(N)$$ 時間・空間。

## 使い方

```python
from library_codex.string.ZAlgorithm import z_algorithm

s = "ababa"
z = z_algorithm(s)
assert z == [5, 0, 3, 0, 1]
assert z[2] == len(s) - 2
```

- 位置 2 から末尾までの `aba` は先頭の 3 文字と一致するので、`z[2]` は 3。
- $$1 \le p < N$$ のとき、$$z[p] = N-p$$ なら $$p$$ は列全体の周期。周期だけが欲しいときは `PrefixFunction` の `periods` を使える。
- 空列では `[]`。それ以外では `z[0]` は列の長さ。
