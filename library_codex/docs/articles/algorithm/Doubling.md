# ダブリングによる遷移と累積和

## 主な機能

各頂点の遷移先 $$f(v)$$ と重み $$a_v$$ が与えられる。$$v_0=v,\ v_{i+1}=f(v_i)$$ として、次のクエリに答える。

- `jump(v, k)`：$$v_k$$ を求める。
- `jump_with_sum(v, k)`：$$\left(v_k,\sum_{i=0}^{k-1}a_{v_i}\right)$$ を求める。

## 使い方

```python
from library_codex.algorithm.Doubling import Doubling

moves = Doubling([1, 2, 3, 1], 10**18, [5, 10, 20, 30])
assert moves.jump(0, 3) == 3
assert moves.jump_with_sum(0, 3) == (3, 35)
assert moves.jump_with_sum(0, 4) == (1, 65)
assert moves.jump_with_sum(0, 0) == (0, 0)
```

3 回の遷移で加算するのは出発点 0, 1, 2 の重み `5 + 10 + 20`。頂点 3 の重みは 4 回目に加える。

- 遷移先だけを求めるときは `values` を省略できる。
- 終点には自己ループを張る。停止後の加算が不要なら終点の重みを 0 にする。
- `max_steps` を $$K$$ とすると移動回数は $$0 \le k \le K$$。たとえば上限が 5 なら 5 歩までは移動でき、6 歩を指定すると `ValueError`。
- 頂点番号は $$0 \le v < N$$。遷移先や出発点に `-1` など範囲外の番号を渡すと `IndexError`。0 歩でも出発点は必要。
