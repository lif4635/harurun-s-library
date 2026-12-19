# 整数の連続区間をまとめて追加・削除する

## 主な機能

整数集合 $$S$$ に半開区間 $$[l,r)$$ 内の整数を追加・削除する。重なる区間や接する区間は 1 本にまとめる。

- `count(l, r)`：$$l\le x<r$$ を満たす $$x\in S$$ の個数。
- `kth(i)`：$$S$$ の小さい方から $$i+1$$ 番目の整数。最小値は `kth(0)`。
- `mex(x)`：$$x$$ 以上で最初の空き番号。

## 使い方

```python
from library_codex.ordered_set.RangeSet import RangeSet

used = RangeSet()
added_first = used.add(2, 6)
added_second = used.add(5, 9)
merged = used.intervals()
removed = used.discard(4, 7)
remaining = used.intervals()
assert merged == [(2, 9)]
assert remaining == [(2, 4), (7, 9)]
assert (added_first, added_second, removed) == (4, 3, 3)
```

`add` と `discard` は実際に増減した個数を返す。2 回目の追加では 5 はすでにあるので、増えるのは 6, 7, 8 の 3 個。削除後は $$S=\{2,3,7,8\}$$。

```python
count = used.covered_length
pieces = len(used)
assert (count, pieces) == (4, 2)
assert used.count(3, 8) == 2
assert used.kth(2) == 7
```

- `covered_length` は集合全体の整数の個数、`len(used)` は区間の本数。
- $$[3,8)$$ に含まれるのは 3 と 7。右端の 8 は数えない。
- `kth(i)` は `i < 0` または `i >= used.covered_length` なら `IndexError`。

## 登録済みの番号を探す

```python
assert used.prev(5) == 3
assert used.next(5) == 7
assert used.mex(5) == 5
assert used.prev(7) == used.next(7) == 7
assert used.next(9) is None
next_free, has_right_end = used.mex(3), used.contains(9)
assert next_free == 4 and not has_right_end
assert used.covers(2, 4)
assert not used.covers(3, 8)
assert used.intersects(3, 8)
assert not used.intersects(4, 7)
```

`prev` と `next` は指定値自身を含めて探し、候補がなければ `None` を返す。`covers` は区間全体、`intersects` は少なくとも 1 個の整数が登録済みかを判定する。

## 初期区間と空区間

初期区間は順不同・重複可。`intervals()` は各半開区間の両端を左端の昇順に返す。

```python
initial = [(7, 9), (2, 5), (12, 13), (5, 8), (2, 4)]
booked = RangeSet(initial)
assert booked.intervals() == [(2, 9), (12, 13)]
assert booked.covered_length == 8
assert len(booked) == 2
assert booked.mex(3) == 9
assert booked.add(9, 12) == 3
assert booked.intervals() == [(2, 13)]

ranges = RangeSet([(-3, 0), (0, 2)])
joined, from_negative = ranges.intervals(), ranges.mex(-2)
empty_added = ranges.add(2, 2)
assert joined == [(-3, 2)]
assert from_negative == 2 and empty_added == 0
```

`left >= right` なら空区間として扱う。`add`・`discard`・`count` は 0、`covers` は `True`、`intersects` は `False` を返す。

## 計算量とメモリ

保持する区間の本数を $$I$$、更新で結合・削除・分割する区間の本数を $$K$$ とする。

- `count`・`kth`・前後の検索・包含判定は期待 $$O(\log(I+2))$$。`count` と `kth` は下記の初回構築を除く。
- 追加・削除は期待 $$O((K+1)\log(I+2))$$。
- `covered_length` と `len` は $$O(1)$$、`intervals()` は $$O(I)$$。

`count` の範囲が 3 本以上の区間と交わるか、初めて `kth` で要素を取り出すときに、部分木ごとの整数の個数を一度だけ計算する。構築には $$O(I)$$ 時間・領域を使い、以降は追加・削除と同時に個数を更新する。

削除した領域は次の追加で再利用するため、削除だけでは配列を縮めない。多数の区間を結合した後は `compact()` で残った区間に合わせて詰め直せる。

```python
ids = RangeSet((x, x + 1) for x in range(0, 20, 2))
ids.add(0, 19)
ids.compact()
reduced = ids.intervals()
assert reduced == [(0, 19)]
```
