# 整数の連続区間をまとめて追加・削除する

## 主な機能

`RangeSet`は、登録済みの整数を連続区間にまとめて保持するclass。たとえば使用中の番号を区間ごとに追加・削除し、指定した番号以上で最初に空いている番号を`mex`で求められる。10億個の連続した整数でも、1個ずつ登録する必要はない。

すべて半開区間`[left, right)`で、leftを含みrightを含まない。重なる区間だけでなく、端点が接する区間も結合する。値を重複して追加しても個数は増えない。

保持区間数をIとすると、包含判定とmexは期待O(log(I+2))。追加・削除は処理する区間数をKとして期待O((K+1) log(I+2))。区間幅には比例しないが、多くの区間をまとめる操作はO(log I)だけでは終わらない。

## 使い方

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

## 注意点

- 端点と検索値は整数を渡す。実数の区間集合や、同じ値を複数回数える多重集合ではない。
- `intervals()`は端点の組を並べた新しいlist。整数を全部展開したlistではない。
- `covered_length`を読むだけならO(1)、`intervals()`はO(I)。
- `starts`・`ends`・`covered_length`を直接書き換えない。更新には`add`・`discard`を使う。
- 現在の内部Treapは削除したノードの領域を再利用しない。追加・削除を繰り返すと、保持区間数が小さくても内部配列は増える。使用メモリは現在のIだけでなく、これまで作った区間開始点の累計にも依存する。
