# 上位k人の合計と境界の得点

## 主な機能

得点を追加・削除しながら上位k人を選ぶ。下位から選ぶなら `largest=False`。

- `sum()` — 選んだ人の合計。k人未満なら全員分。
- `kth()` — k位の得点。k人未満またはk=0なら `None`。
- `set_k(k)` — 得点を残したまま人数を変更。

同点も1人ずつ数える。負数も含め、誰も選ばなければ合計は0。

人数を毎回大きく変える場合や、同じ集合から上位と下位を交互に選ぶ場合は `SumMultiset` の `sum_k_largest(k)` と `sum_k_smallest(k)` が使える。

## 使い方

```python
from library_codex.ordered_set.TopKSum import TopKSum

best = TopKSum(2)
for value in [8, 3, 8, -2]:
    best.add(value)
first = best.sum()
cutoff = best.kth()
best.discard(8)
second = best.sum()
best.discard(-2)
third = best.sum()
best.set_k(1)
single = best.sum()

small = TopKSum(3, largest=False)
small.add(4)
small.add(-2)
short = small.sum()
missing = small.kth()
```

- `first`は16。2個の8を両方選ぶので、2位の得点 `cutoff` も8。
- `second`は11。8を1個削除した後の、8と3の和。
- `third`も11。選んでいない-2を削除しても上位2個は変わらない。
- `single`は8。1人だけ選ぶように変えると、最高点だけが残る。
- `short`は2。k=3でも2個しかないので、4と-2を両方選ぶ。
- `missing`は `None`。3番目の値はまだない。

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

`window_sums`は`[9, 6, 12]`。それぞれ`[5, 1, 4]`、`[1, 4, 2]`、`[4, 2, 8]`の大きい方2個の和になる。窓を1つずらすたびに追加と削除が各1回なので、長さNの列を償却O(N log(width+2))時間で処理できる。

## 同点の値を削除するとき

上位2人を選ぶ例で、選んだ側が `[9, 7]`、残りが `[7, 3]` なら境界は7。7より大きい値は必ず選んだ側、7より小さい値は必ず残りにある。7を1個消すときは選んだ側から消し、残りの最大値7を補えばよい。どの7を消しても得点の集まりは同じなので、値ごとの個数を別の辞書に記録する必要はない。

## 計算量

Nは現在の全要素数。数値の比較・加減算・符号反転をO(1)とする。

- 空の構築・`sum`・`kth` はO(1)。
- `add`・`discard` は償却O(log(N+2))。
- `set_k` は選ぶ個数が実際にD個変わると償却O(1+D log(N+2))。例えばN=5でkを3から100に変えても移すのは2個だけ。0とNを往復すると毎回N個を移す。
- 2つのヒープが保持する要素と削除予約は合わせてO(N+64)。予約が増えると自動で再構築する。清掃や再構築が集中した1回の更新は最悪O((N+64)log(N+2))時間・O(N+64)追加空間。

## 注意点

- `discard` には必ず現在存在する値を渡す。Pythonのset.discardと異なり、不在を無視せず内部状態が壊れうる。
- 選ぶ個数は0以上の整数。`k` を直接書き換えず `set_k` を使う。負の個数は `ValueError`。
- NaNは使わない。浮動小数点数では追加・削除で丸め誤差が蓄積する場合がある。
