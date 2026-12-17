# 整数の連続区間をまとめて追加・削除する

## 主な機能

`RangeSet`は、登録済みの整数を連続区間にまとめて保持するclass。たとえば使用中の番号を区間ごとに追加・削除し、指定した番号以上で最初に空いている番号を`mex`で求められる。10億個の連続した整数でも、1個ずつ登録する必要はない。

すべて半開区間`[left, right)`で、leftを含みrightを含まない。重なる区間だけでなく、端点が接する区間も結合する。値を重複して追加しても個数は増えない。

保持区間数をIとすると、包含判定とmexは期待O(log(I+2))。追加・削除は処理する区間数をKとして期待O((K+1) log(I+2))。区間幅には比例しないが、多くの区間をまとめる操作はO(log I)だけでは終わらない。

## 使い方

最初から使用中の区間が分かっているときは、順不同でまとめて渡せる。

```python
from library_codex.ordered_set.RangeSet import RangeSet

initial = [(7, 9), (2, 5), (12, 13), (5, 8), (2, 4)]
booked = RangeSet(initial)
assert booked.intervals() == [(2, 9), (12, 13)]
assert booked.covered_length == 8
assert len(booked) == 2
assert booked.mex(3) == 9
assert booked.add(9, 12) == 3
assert booked.intervals() == [(2, 13)]
```

最初の4本のうち、`[5, 8)` が `[2, 5)` と `[7, 9)` をつなぐ。`[2, 4)` はすでに含まれるので、登録されるのは2から8までと12の計8個。空きの `[9, 12)` を追加すると1本になる。

- 各要素は半開区間の両端。リストでもジェネレータでもよく、入力のリストは並べ替えない。
- `add` と同じく `left >= right` の組は無視する。
- 入力がM本なら期待O(M log(M+2))時間。左端が昇順ならソートが不要で期待O(M)時間。構築中は最大O(M)の作業領域を使う。

## 空集合から更新する

```python
from library_codex.ordered_set.RangeSet import RangeSet

used = RangeSet()
added_first = used.add(2, 6)
added_second = used.add(5, 9)
merged = used.intervals()
removed = used.discard(4, 7)
remaining = used.intervals()
count = used.covered_length
pieces = len(used)
next_free = used.mex(3)
has_right_end = used.contains(9)
```

- `added_first`は4。整数2・3・4・5を追加する。
- `added_second`は3。すでにある5は数えず、6・7・8だけが増える。
- `merged`は`[(2, 9)]`。要素の2値は半開区間`[2, 9)`の両端。
- `removed`は3。整数4・5・6を削除する。
- `remaining`は`[(2, 4), (7, 9)]`。半開区間`[2, 4)`と`[7, 9)`を左端の昇順に返す。
- `count`は4で、整数の個数。`pieces`は2で、区間の本数。
- `next_free`は4。指定した3以上で最初に登録されていない整数。
- `has_right_end`はFalse。右端9は含まれない。

## 登録済みの番号を探す

先ほどの `used` には 2, 3, 7, 8 が入っている。5 の近くで使用中の番号を探すなら `prev` と `next`、空き番号を探すなら `mex` を使う。

```python
assert used.prev(5) == 3
assert used.next(5) == 7
assert used.mex(5) == 5
assert used.prev(7) == used.next(7) == 7
assert used.next(9) is None
assert used.covers(2, 4)
assert not used.covers(3, 8)
assert used.intersects(3, 8)
assert not used.intersects(4, 7)
```

- `prev` と `next` は指定値自身も候補にし、見つからなければ `None` を返す。
- `covers` は区間内の全整数が登録済みか、`intersects` は1個でも登録済みかを返す。空区間なら順に `True` と `False`。
- どの検索も期待O(log(I+2))。区間内の整数を列挙しない。

## 接する区間と空区間

```python
ranges = RangeSet()
ranges.add(-3, 0)
ranges.add(0, 2)
joined = ranges.intervals()
from_negative = ranges.mex(-2)
empty_added = ranges.add(2, 2)
```

- `joined`は`[(-3, 2)]`で、半開区間`[-3, 2)`。整数の隙間がないため1区間になる。
- `from_negative`は2。mexの開始位置には負数も渡せる。
- `empty_added`は0。`left >= right`の追加・削除は何も変えず0を返す。

## 大量に結合したあとのメモリ

```python
ids = RangeSet()
for x in range(0, 20, 2):
    ids.add(x, x + 1)
ids.add(0, 19)
ids.compact()
reduced = ids.intervals()
```

10本が1本にまとまり、`reduced` は `[(0, 19)]` になる。`compact()` は残った区間に合わせて配列と辞書を詰め直す。すぐに区間が増えるなら、呼ばずに空き枠を再利用する方がよい。プロセスの使用メモリが必ず減るわけではない。

## 注意点

- 端点と検索値は整数を渡す。実数の区間集合や、同じ値を複数回数える多重集合ではない。
- `intervals()`は端点の組を並べた新しいlist。整数を全部展開したlistではない。
- `covered_length`を読むだけならO(1)、`intervals()`はO(I)。
- `starts`・`ends`・`covered_length`を直接書き換えない。更新には`add`・`discard`を使う。
- 内部Treapは削除したノードの領域を次の追加で再利用する。削除だけでは配列を縮めない。配列の長さは直近の`compact()`以降に同時に保持した区間数の最大値まで。
