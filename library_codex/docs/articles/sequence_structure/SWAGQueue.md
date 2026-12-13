# 先頭を削りながら列全体を集約する

## 主な機能

末尾へ値を追加し、先頭から値を取り除く列の全体を集約する。たとえば、長さKの窓を右へ動かしながらmin・gcd・行列積・関数合成を求めたいときに使う。削除する値の逆演算は不要。

`SWAGQueue(op, identity)`で空のキューを作り、`append`で末尾に追加、`popleft`で先頭から削除する。`fold()`は現在の全体を先頭から末尾の順でまとめた値を返す。途中の要素の書き換えや、任意の区間の取得は扱わない。

`op`1回の時間をTとすると、追加・削除は償却O(1+T)、全体の取得はO(1+T)。ただし削除1回だけを見ると最悪O(N(1+T))かかる。構築はO(1)、保持中の領域は要素と集約値がO(1)サイズならO(N)。Nは現在の要素数。

## 使い方

長さ3の各連続部分列の最小値を求める例。

```python
from library_codex.sequence_structure.SWAGQueue import SWAGQueue

queue = SWAGQueue(min, float("inf"))
minimums = []
for value in [3, 1, 4, 2, 5]:
    queue.append(value)
    if len(queue) > 3:
        queue.popleft()
    if len(queue) == 3:
        minimums.append(queue.fold())
remaining = queue.tolist()
```

- `minimums`は`[1, 1, 2]`。窓`[3, 1, 4]`、`[1, 4, 2]`、`[4, 2, 5]`の最小値。
- `remaining`は`[4, 2, 5]`。残っている要素の順序で、集約値の履歴ではない。
- `append`は値を返さない。`popleft`は削除した1要素を返す。
- 空の`fold`は渡した`identity`、空の`popleft`は`IndexError`。

minだけなら`SlidingWindowMinimum`の専用実装も使える。SWAGQueueは、結合則を満たす別の演算にも同じ操作を使える。

## 関数合成の順序

一次関数を係数の組`(a, b)`で表し、先頭の関数から順に適用する。`op(left, right)`は左の関数を適用した後で右の関数を適用するように定義する。

$$
f(x)=a_f x+b_f,\quad g(x)=a_g x+b_g,
\qquad (g\circ f)(x)=a_g a_f x+a_g b_f+b_g
$$

```python
def compose(left, right):
    a, b = left
    c, d = right
    return c * a, c * b + d

functions = SWAGQueue(compose, (1, 0))
functions.append((2, 1))
functions.append((3, 4))
combined = functions.fold()
at_five = combined[0] * 5 + combined[1]
removed = functions.popleft()
functions.append((5, 6))
next_combined = functions.fold()
```

- `combined`は`(6, 7)`、`at_five`は37。`2x+1`の後に`3x+4`を適用する。
- `removed`は`(2, 1)`。削除した関数の係数。
- `next_combined`は`(15, 26)`。残った`3x+4`の後に、新しく加えた`5x+6`を適用する。

## 計算量の意味

末尾側と先頭側の2本のstackに集約値を保持する。先頭側が空のときだけ末尾側の要素を移す。各要素の移動は高々1回なので、追加・削除を通した合計は操作数に比例する回数の`op`で済む。`fold`の`op`は高々1回で、全要素を走査しない。

これは`op`が何をしても定数時間という意味ではない。大きな行列の積、長くなる文字列の連結、巨大整数の計算では、その時間と集約値の大きさが別にかかる。

## 注意点

- `op`は結合則を満たす必要がある。交換則は不要で、列の順序は保たれる。括弧の付き方は内部で変わるので、減算などには使わない。
- `identity`は左右どちらから結合しても値を変えない単位元。集約に利用する値の型に合わせて渡す。
- `op`は引数を書き換えないこと。追加した要素や、`fold`が返した可変objectを後から書き換えない。内部の集約値と共有される場合がある。
- `tolist`のlist自体は新しいが、要素は深いコピーではない。`str`・`repr`も現在の列を表示し、状態は変えない。
- 浮動小数点数の演算は、括弧の付き方による丸め誤差がある。
