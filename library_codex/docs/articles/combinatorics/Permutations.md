# 辞書順で前後の順列に移動する・重複を除いて列挙する

## 主な機能

- `next_permutation(a)`：今のリストを辞書順で次の並びにする。
- `prev_permutation(a)`：逆向きに一つ戻す。
- `distinct_permutations(a, r)`：長さ $$r$$ の異なる並びを小さい順に列挙する。長さを省略すると全要素を使う。

前後への移動は長さ $$N$$ に対して最悪 $$O(N)$$ 時間、追加領域は $$O(1)$$。

## 使い方

```python
from library_codex.combinatorics.Permutations import next_permutation, prev_permutation, distinct_permutations

a = [1, 2, 1]
ok = next_permutation(a)
assert ok and a == [2, 1, 1]
ok = next_permutation(a)
assert not ok and a == [1, 1, 2]
ok = prev_permutation(a)
assert not ok and a == [2, 1, 1]

assert list(distinct_permutations(a, 2)) == [(1, 1), (1, 2), (2, 1)]
```

- 前後に移動できたら `True`。端を越えたら反対側に戻って `False`。並べ替えた結果は `a` に入る。
- `distinct_permutations` は入力を書き換えない。上の例では `2` が一つしかないので `(2, 2)` は出ない。

## 標準ライブラリとの使い分け

```python
from itertools import combinations, combinations_with_replacement, permutations, product

assert list(permutations("AB", 2)) == [("A", "B"), ("B", "A")]
assert list(combinations("AB", 2)) == [("A", "B")]
assert list(combinations_with_replacement("AB", 2)) == [("A", "A"), ("A", "B"), ("B", "B")]
assert list(product("AB", repeat=2)) == [("A", "A"), ("A", "B"), ("B", "A"), ("B", "B")]
```

[標準の itertools.permutations](https://docs.python.org/ja/3/library/itertools.html#itertools.permutations) は同じ値でも元の位置が違えば区別する。`"AAB"` では 6 件出る。値の並びだけを見るなら `distinct_permutations("AAB")` で `AAB`、`ABA`、`BAA` の 3 件になる。
