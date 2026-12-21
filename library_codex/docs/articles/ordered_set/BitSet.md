# ビット列の区間更新・1 の個数・前後の探索

## 主な機能

長さ $$N$$ のビット列で、半開区間 $$[l,r)$$ の 1 を数える。位置 0 は整数の最下位ビット。

- `count(l, r)`：区間内の 1 の個数。引数なしなら全体。
- `set_range(l, r, value)`：区間をすべて 1 または 0 にする。`flip_range(l, r)` は区間内の各ビットを反転する。
- `find_next(i)`・`find_prev(i)`：位置 `i` を含めて右・左へ探し、最初に 1 がある位置を返す。なければ `-1`。

## 使い方

```python
from library_codex.ordered_set.BitSet import BitSet

s = BitSet(8, 0b10010110)
assert s.tolist() == [1, 2, 4, 7]
assert s.count(2, 7) == 2
assert s.find_next(3) == 4
assert s.find_prev(3) == 2

s.set_range(2, 5, False)
s.flip_range(5, 8)
assert s.tolist() == [1, 5, 6]

s.build_rank()
assert s.count(1, 6) == 2
s.set(3)
assert s.count(1, 6) == 3
```

最初の `count(2, 7)` で数えるのは位置 2 と 4。右端の 7 は含まない。

## 前計算

- 更新しながら数えるなら、そのまま `count` を使う。整数を一度に処理するビット数を $$W$$ とすると、短い区間でもシフトに最悪 $$O(1+N/W)$$ 時間かかる。
- 同じ列を何度も調べるときは `build_rank()` を一度呼ぶ。32 ビットごとに累積個数を作るので、前計算は $$O(1+N/32)$$ 時間・空間、その後の `count` は $$O(1)$$。
- 更新すると前計算は無効になる。直後も `count` は使える。再びまとめて数えるときだけ `build_rank()` を呼び直す。

## 注意点

- 一点の読み書きは $$0\le i<N$$、区間の指定は $$0\le l\le r\le N$$。範囲外なら `IndexError`。
- `find_next` と `find_prev` の開始位置は範囲外でもよい。例えば `find_prev(N)` で最後の 1 を探せる。
