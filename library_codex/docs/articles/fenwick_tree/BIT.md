# 一点加算と区間和

## 主な機能

`BIT(n)`で長さnのゼロ列を作り、`build(arr)`で初期値を設定する。配列を直接渡す`BIT(arr)`も使える。構築はO(n)、一点加算・区間和・累積和の境界探索はO(log n)。

## 使い方

```python
bit = BIT(n=3)
bit.build([2, 0, 3])
bit.add(p=1, x=1)
prefix = bit.sum0(r=2)
total = bit.sum(l=1, r=3)
left = bit.bisect_left(w=3)
right = bit.bisect_right(w=3)
```

- `prefix`: 3。半開区間[0, 2)の和。
- `total`: 4。半開区間[1, 3)の和。
- `left`: 2。累積和が3以上となる最小の右端。
- `right`: 2。累積和が3以下となる最大の右端。

## 注意点

- 探索の返り値は要素番号ではなく、先頭から何個取るかを表す。`bisect_left(w)`は届かなければn+1、wが0以下なら0。
- `bisect_right(w)`はwが0以上のときに使い、0以上n以下を返す。末尾の0も含めて右端を求める。
- 探索には全要素が非負であることが必要。加算・区間和だけなら負数も扱える。
- `build(arr)`は長さnの列で全体を置き換える。以前の更新は残らない。
- `data`は1-indexedの内部BIT配列。元の要素列は`tolist()`で取得する。
