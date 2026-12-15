# 追加・削除しながら上位k個・下位k個の和を求める

## 主な機能

数値を1個ずつ追加・削除しながら、大きい方k個の合計を保持する。`largest=False`なら小さい方k個を選ぶ。固定長の窓の上位合計や、候補が入れ替わるときの上位得点の管理に使える。

`k`は選ぶ個数で、順位ではない。同じ値は複数個数える。要素がk個未満なら全要素、空またはk=0なら合計は0になる。負数も含めて個数を選ぶため、「k個以下を自由に選んで最大化する」問題とは異なる。

空の構築と合計の取得はO(1)。追加・削除は期待償却O(log(N+2))で、Nは現在の全要素数。比較・加減算・符号反転・hashをO(1)とした計算量。

## 使い方

```python
from library_codex.ordered_set.TopKSum import TopKSum

best = TopKSum(2)
for value in [8, 3, 8, -2]:
    best.add(value)
first = best.sum()
best.discard(8)
second = best.sum()
best.discard(-2)
third = best.sum()

small = TopKSum(3, largest=False)
small.add(4)
small.add(-2)
short = small.sum()
```

- `first`は16。2個の8を両方選ぶ。
- `second`は11。8を1個削除した後の、8と3の和。
- `third`も11。選んでいない-2を削除しても上位2個は変わらない。
- `short`は2。k=3でも2個しかないので、4と-2を両方選ぶ。
- `add`・`discard`は値を返さない。`sum`は数値1個で、選んだ値のlistではない。

## 固定長の窓で使う

```python
values = [5, 1, 4, 2, 8]
width = 3
window = TopKSum(2)
window_sums = []
for i, value in enumerate(values):
    window.add(value)
    if i >= width:
        window.discard(values[i - width])
    if i + 1 >= width:
        window_sums.append(window.sum())
```

`window_sums`は`[9, 6, 12]`。それぞれ`[5, 1, 4]`、`[1, 4, 2]`、`[4, 2, 8]`の大きい方2個の和になる。配列全体に対して期待償却O(N log(width+2))時間。

## 削除と保持領域

選んだ値と残りの値を2つのErasableHeapで管理する。途中の値は削除予約として残る場合があるが、予約が増えたら自動で再構築するため、ヒープの保持領域は現在の個数Nに対してO(N+64)。過去の追加回数に比例して増え続けない。

選んだ値の個数は別のdictにも保持する。dictは要素を削除しても確保領域が縮むとは限らないため、構造全体の領域は過去の最大個数Pに対してO(P+64)を上界とする。一度大量に保持してから少数まで減らす場合は、この違いに注意する。

追加・削除の1回に清掃や再構築が集中すると、最悪O((N+64)log(N+2))時間・O(N+64)追加空間になる。`sum`は保持済みの合計を読むだけで、再構築や列挙をしない。

## 注意点

- `discard`には必ず現在存在する値を渡す。不在の値を渡すと内部の個数や削除予約が壊れうる。Pythonのset.discardと異なり、不在を無視する操作ではない。
- `k`は構築時に決める0以上の整数。`k`・`largest`や内部のヒープを直接書き換えない。
- 値は比較・加減算・符号反転・hashができる数値を使う。NaNは使わない。巨大整数の演算コストや、浮動小数点の加減算誤差は別に考える。
- 選んだ個々の値や順位を取得するAPIではなく、合計を管理する構造。
