# 両端を更新できる列の集約

列の左端・右端から要素を追加・削除しながら、全体の最小値や関数合成などを求める。

## 主な機能

- `SWAGDeque(op, identity)` — 空の列を作る。`op(left, right)` は左側の列と右側の列の集約値を結合する演算、`identity` は空の列の集約値。
- `appendleft`・`append` で左端・右端へ追加し、`popleft`・`pop` で左端・右端を取り除く。削除は取り除いた要素を返す。
- `fold()` は現在の列を左から右へ集約する。演算の順序を保つため、行列積や関数合成にも使える。

`op` が O(1) なら追加・削除は償却 O(1)、全体の集約は O(1)。途中の要素の更新や、一部分だけの区間集約は扱わない。末尾追加・先頭削除だけなら `SWAGQueue` で足りる。

## 使い方

### 両端を変えながら最小値を求める

```python
from library_codex.sequence_structure.SWAGDeque import SWAGDeque

queue = SWAGDeque(min, float("inf"))
queue.append(5)
queue.append(2)
queue.appendleft(7)
values = queue.tolist()
minimum = queue.fold()
right = queue.pop()
after_pop = queue.fold()
left = queue.popleft()
remaining = queue.tolist()
```

- `values` は `[7, 5, 2]`。左端から右端の順に並ぶ。
- `minimum` は `2`。`fold()` は要素を取り除かない。
- `right` は右端から取り除いた `2`、`after_pop` は残った `[7, 5]` の最小値 `5`。
- `left` は左端から取り除いた `7`、`remaining` は `[5]`。

### 一次関数を左から順に適用する

要素 `(a, b)` を一次関数として保持する。

$$
f(x)=ax+b \pmod{998244353}
$$

左の関数を適用してから右の関数を適用するよう、`op` を定義する。

```python
mod = 998244353

def compose(left, right):
    a, b = left
    c, d = right
    return c * a % mod, (c * b + d) % mod

functions = SWAGDeque(compose, (1, 0))
functions.append((2, 1))
functions.append((3, 4))
functions.appendleft((5, 6))
combined = functions.fold()
a, b = combined
at_two = (a * 2 + b) % mod
removed_right = functions.pop()
without_right = functions.fold()
removed_left = functions.popleft()
last_function = functions.fold()
```

- `combined` は `(30, 43)`。列 `[(5, 6), (2, 1), (3, 4)]` を左から順に適用した関数の係数。
- `at_two` は `103`。入力 `2` は順に `16`、`33`、`103` になる。
- `removed_right` は `(3, 4)`、`without_right` は残った2関数の合成 `(10, 13)`。
- `removed_left` は `(5, 6)`、`last_function` は残った1要素 `(2, 1)`。

## 仕組み

列を左右2つのstackに分け、それぞれに集約値を保持する。削除する側が空になったときだけ、反対側の要素をおよそ半分ずつに分け直す。

この再構築があるため、削除1回の最悪時間は O(N(1+T))、追加作業領域は O(N)。N は現在の要素数、T は `op` 1回の時間。空から始めた一連の追加・削除では償却 O(1+T) になる。`fold()` の `op` 呼び出しは高々1回。

## 注意点

- `op` は結合則を満たし、引数を書き換えないこと。交換則や逆演算は不要。
- 空の `fold()` は渡した `identity` を返す。空からの `popleft()`・`pop()` は `IndexError`。
- 要素が1個なら `fold()` はその要素をそのまま返す。追加済みの要素や、返された集約値の内容を書き換えない。
- `tolist()` は新しいlistを返すが、要素自体は共有する。表示・列挙は列の状態を変更しない。
- O(N) の保持領域は要素・集約値が O(1) サイズの場合。長い文字列の連結など、集約値自体が伸びる演算では時間とメモリが増える。
