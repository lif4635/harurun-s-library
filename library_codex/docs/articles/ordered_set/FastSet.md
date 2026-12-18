# 指定した番号の前後を探す

## 主な機能

使える座席の番号を、0以上N未満の整数で登録する。追加・削除・検索は各O(log_64(N+2))。

- `next(x)` — x番以降で最初の空席
- `prev(x)` — x番以前で最後の空席
- `discard(x)` で予約し、`add(x)` で空席に戻す。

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

## 最初の状態をまとめて渡す

```python
free_bits = FastSet.from_bits("0010010010")
all_free = FastSet(10, range(10))
```

- `free_bits` は2・5・8番が空席。左端が0番。改行を除いた `bytes` も渡せる。
- `all_free` は全席が空席。`range(N)` なら番号を1個ずつ登録せずO(1+N/64)で作れる。

## 注意点

- xを含めたくなければ `next(x + 1)`、`prev(x - 1)` を使う。
- 空のときも `next` と `prev` は `-1` を返す。`min()` と `max()` は空なら `ValueError`。
- 登録数が少なくても範囲の大きさNに応じて領域を確保する。大きく離れた値を少数扱うならTreapSet、連続する番号をまとめて追加・削除するならRangeSetが向く。
