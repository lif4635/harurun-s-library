# 決まった行き先を何回もたどる

## 主な機能

各頂点の次の行き先`successor[v]`が1つに決まっているとき、何回移動した後にどこにいるかを求める。すごろくの移動、状態遷移の繰り返し、閉路のあるグラフでの大量のジャンプに使える。

`Doubling(successor, max_steps, values=None)`で表を作り、`jump`で移動先を調べる。頂点ごとの数値`values`も渡せば、`jump_with_sum`で各移動の出発頂点の値を合計できる。経路自体を列挙する機能ではない。

頂点数N、移動回数の上限Kに対して、構築はO(N log(K+2))時間・空間。問い合わせはO(log(steps+2))時間。加算をO(1)とした計算量で、巨大な整数を扱う場合は加算自体のコストもかかる。

## 使い方

```python
from library_codex.algorithm.Doubling import Doubling

successor = [1, 2, 3, 1]
values = [5, 10, 20, 30]
moves = Doubling(successor, 10**18, values)
destination = moves.jump(0, 3)
vertex_after, total = moves.jump_with_sum(0, 3)
after_cycle = moves.jump_with_sum(0, 4)
no_move = moves.jump_with_sum(0, 0)
```

移動する頂点は`[0, 1, 2, 3, 1, 2, ...]`の順。

- `destination`と`vertex_after`は3。3回移動した後の頂点番号。
- `total`は35。出発した頂点`[0, 1, 2]`の値`5 + 10 + 20`を加える。最後に到着した頂点3の値30はまだ加えない。
- `after_cycle`は`(1, 65)`。4回目に頂点3を出発するため30も加える。同じ頂点を再訪した場合も、出発するたびに加算する。
- `no_move`は`(0, 0)`。移動しなければ値は加えない。

移動先だけが必要なら`Doubling(successor, 10**18)`とし、合計用の表を作らずに使える。

## 返り値の定義

- `vertex_after`: s回の移動後の頂点。
- `total`: s回の出発で得た値の合計。

開始頂点をv_0、移動回数をsとすると、次の組を返す。

$$
v_{i+1}=\mathrm{successor}[v_i],\qquad
(\mathrm{vertex\_after},\mathrm{total})=
\left(v_s,\sum_{i=0}^{s-1}\mathrm{values}[v_i]\right)
$$

## 注意点

- `successor`は各頂点につき1つの行き先を持つ整数iterable。行き先は必ず存在する頂点にする。終端を`-1`で表す形式ではない。
- 終点で停止する動きは、終点の行き先を自分自身にする。停止後の合計を増やしたくなければ、その頂点の値を0にする。
- `values`は`successor`と同じ長さの数値iterable。負の値も使える。整数を渡して要素数を指定する形式ではない。
- `steps`は0以上、構築時の`max_steps`以下とする。入力条件は自動検証しない。負の`steps`は停止しないため渡さない。
- `values`なしで`jump_with_sum`を呼ぶと、0回の移動でも`ValueError`。
- 合計に自動でmodは取らない。経路の最小値・最大値など、任意の演算へ切り替える機能ではない。
- 構築後に元のlistを変更しても表は変わらない。行き先や値を変更したら新しく構築する。
