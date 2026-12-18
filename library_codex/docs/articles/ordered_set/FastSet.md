# 指定した番号の前後を探す

## 主な機能

0以上N未満の整数を重複なしで管理する。例えば使える座席の番号を登録しておけば、5番以降で最初に空いている席を `next(5)` で探し、予約したら `discard` で取り除ける。追加・削除・前後の検索はそれぞれ $$O(\log_{64}(N+2))$$ 時間。

## 使い方

```python
from library_codex.ordered_set.FastSet import FastSet

free = FastSet(10, [2, 5, 8])
seat = free.next(5)
free.discard(seat)
right = free.next(5)
left = free.prev(5)
missing = free.next(9)
```

- `seat` は5。`next` と `prev` は指定値自身も含める。
- 5を取り除いた後は `right` が8、`left` が2。
- `missing` は `-1`。9以上の席は登録されていない。

## 注意点

- xを含めたくなければ `next(x + 1)`、`prev(x - 1)` を使う。
- 空のときも `next` と `prev` は `-1` を返す。`min()` と `max()` は空なら `ValueError`。
- 登録数が少なくても範囲の大きさNに応じて領域を確保する。大きく離れた値を少数扱うならTreapSet、連続する番号をまとめて追加・削除するならRangeSetが向く。
