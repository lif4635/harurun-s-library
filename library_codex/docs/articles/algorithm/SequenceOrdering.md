# 一点更新と辞書順の順位

## 主な機能

長さ N の空でない列と Q 回の一点代入が与えられる。初期列を `A_0`、先頭 t 回の代入後の列を `A_t` とし、各列より辞書順で小さい列の種類数を求める。

$$
\mathrm{rank}_t = \left|\{A_s \mid 0 \le s \le Q,\ A_s <_{\mathrm{lex}} A_t\}\right|
$$

`mutate` による代入の登録は償却 `O(1)`。`proc` は 2 列を `O(log(N+1))` 時間で比較する。辞書操作を平均定数時間としたとき、全体の計算量は次の通り。

$$
O\bigl(N\log(N+1)+Q\log(Q+1)\log(N+1)\bigr)
$$

## 使い方

```python
from library_codex.algorithm.SequenceOrdering import PointUpdateLexSort

s = PointUpdateLexSort([2, 1])
v = s.mutate(0, 1)
s.mutate(1, 3)
s.mutate(1, 1)
assert s.proc() == [2, 0, 1, 0]
assert v.rank == 0
```

`proc()` の返り値は初期列から更新順に並ぶ。1 回目と 3 回目の代入後はともに `[1, 1]` なので同順位となる。

`mutate` の返り値から、その時点の列の順位を `.rank` で参照できる。代入を追加した場合は参照前に再び `proc()` を呼ぶ。
