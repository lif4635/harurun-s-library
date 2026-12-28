# 部分文字列の回文判定

## 主な機能

- `PalindromeQuery(s)` は長さ $$N$$ の列を $$O(N)$$ 時間で前計算し、`is_palindrome(left, right)` で `s[left:right]` が回文かを $$O(1)$$ 時間で判定する。
- `longest()` は最長回文の半開区間、`count()` は空でない回文の出現総数を返す。各 $$O(N)$$ 時間。

## 使い方

```python
from library_codex.string.Manacher import PalindromeQuery

s = "abba"
p = PalindromeQuery(s)
assert p.is_palindrome(1, 3)
assert not p.is_palindrome(0, 3)
assert p.is_palindrome(4, 4)
l, r = p.longest()
assert s[l:r] == "abba"
assert p.count() == 6
assert p.tolist() == [1, 0, 1, 4, 1, 0, 1]
```

- `[1, 3)` は `"bb"`、`[0, 3)` は `"abb"`。右端は含まない。
- 1文字の4区間と `"bb"`、`"abba"` で計6区間。同じ文字列でも位置が違えば別に数える。
- 長さが同じ最長回文は左端が最小のものを選ぶ。

## 半径と長さ

`p.odd[i]` は文字を中心に、その文字を含めて片側に何文字あるか。最小値は1。`p.even[i]` は位置 $$i$$ の直前の隙間を中心に、片側に何文字あるか。`"abba"` では `p.even[2] == 2` なので長さは4。

`p.tolist()` は文字・隙間・文字の順に、各中心での最長回文の**長さ**を並べる。長さの列だけが必要なら `enumerate_palindrome_lengths(s)` でもよい。

## 注意点

- 空区間は回文。空列の最長回文は `(0, 0)`。
- 列が変わらない場合に使う。要素を更新しながら判定する場合は `DynamicRollingHash` を使える。
