# 永続キュー

## 主な機能

- `append(x, v)` は版 `v` の末尾に `x` を追加した新しい版を返す。
- `popleft(v)` は先頭を取り除いた新しい版を返す。取り除く値は先に `front(v)` で読める。
- `get(i, v)` は版 `v` の先頭から添字 `i` の要素を返す。末尾だけなら `back(v)` でよい。

更新は償却 $$O(1)$$。全体で $$Q$$ 回更新しても、保存する領域は $$O(Q+1)$$。

## 使い方

### 同じ版から 2 通りに分岐する

```python
from library_codex.sequence_structure.PersistentQueue import PersistentQueue

q = PersistentQueue()
a = q.append(10)
b = q.append(20, a)
c = q.append(30, a)
assert q.tolist(b) == [10, 20]
assert q.tolist(c) == [10, 30]

x = q.front(b)
d = q.popleft(b)
assert x == 10 and q.front(d) == 20
assert q.get(1, c) == q.back(c) == 30
assert q.size(b) == 2 and len(q) == 1
```

- 最初は版 `0` が空。版を省略すると、最後に作った版を使う。
- `d` を作った後も `b` の先頭は `10` のまま。版番号は更新ごとに 1 ずつ増える。
- `q.tolist(v)` は先頭から順に並べたリスト。デバッグで `print(q)` と書くと最新版が表示される。

## 注意点

- `version` は負の添字も使える。例えば `-2` はひとつ前の版。存在しない版は `IndexError`。
- `get` の要素の添字は $$0 \le i < N$$。ここで $$N$$ は指定版の要素数。負の添字は使えない。
- 空の版での `front`、`back`、`popleft` は `IndexError`。
- 過去の版と要素を共有する。追加したリストなどの中身を書き換えると、同じ要素を持つ別の版にも見える。

## 先頭の探し方

末尾から直前の要素をたどると、$$N-1$$ 個前が先頭になる。各要素には直前の要素に加えて、何個か前に飛ぶための行き先を一つ持たせる。キューが空になってから同じ分岐で追加した回数を $$U$$ とすると、`get` と `front` は最悪 $$O(\log(U+2))$$。一度読んだ同じ版の先頭は $$O(1)$$ で再取得できる。
