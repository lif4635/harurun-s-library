# ビット位置・部分集合・上位集合の列挙

## 主な機能

非負整数 `mask` の第 i ビットが 1 であるような i の集合を S とする。最下位ビットを第 0 ビットとする。

- `bit_indices(mask)` は S の要素を昇順に列挙する。
- `submasks(mask)` は S の部分集合を表す整数を降順に列挙する。空集合を除くには `include_zero=False` を指定する。
- `supermasks(mask, n)` は S を含む集合を表す n ビット整数を昇順に列挙する。`mask` も n ビットに収まるものとする。

ビット演算を定数時間とすると、いずれも 1 個あたり `O(1)` 時間。

## 使い方

```python
from library_codex.algorithm.BitAlgorithms import bit_indices, submasks, supermasks

mask = 0b1010
assert list(bit_indices(mask)) == [1, 3]
assert list(submasks(mask)) == [0b1010, 0b1000, 0b0010, 0]
assert list(supermasks(mask, 4)) == [0b1010, 0b1011, 0b1110, 0b1111]
```
