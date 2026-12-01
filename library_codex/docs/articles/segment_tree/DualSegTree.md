# 区間更新と一点取得

## 主な機能

配列の区間へ同じ更新を掛け、各位置の現在値を取得する。区間和などの集約を持たないため、値の取得が一点だけなら`LazySegTree`より少ない状態で管理できる。

`mapping(action, value)`は更新後の値、`composition(new, old)`はoldの後にnewを適用する合成作用を返す。構築はO(N)。更新・取得はO(log N)回のmapping・composition呼び出し。

## 使い方

```python
tree = DualSegTree(
    mapping=lambda f, x: f[0] * x + f[1],
    composition=lambda f, g: (f[0] * g[0], f[0] * g[1] + f[1]),
    id=(1, 0),
    values=[1, 2, 3, 4],
)
tree.apply(0, 4, (2, 1))
tree.apply(1, 3, (0, 7))
x = tree.get(0)
values = tree.tolist()
```

- `x`: 3。先頭の1へ2倍して1を加えた値。
- `values`: [3, 7, 7, 9]。最後の更新は半開区間[1, 3)を7へ代入している。

## 注意点

- 更新は呼び出した順に効く。加算と代入など順序で結果が変わる操作も扱える。
- `set(i, x)`はそれまでの更新を反映した後、i番目をxへ置き換える。
- 元の`library`の`DualSegTree(op, e, lst)`とは異なる。値と作用を分けて扱う現在のAPIを維持している。
- `get`だけでも必要な遅延更新が反映される。`tolist`やデバッグ出力を先に呼ぶ必要はない。
