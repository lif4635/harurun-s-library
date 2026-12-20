# 固定幅の各区間の最小値・最大値とその位置

## 主な機能

長さ $$N$$ の列から連続する $$K$$ 要素を取り出し、開始位置を一つずつ右へずらす。各区間の答えを合わせて $$O(N)$$ 回の比較で求める。

- `sliding_window_minimum(a, K)`：各区間の最小値。
- `sliding_window_maximum(a, K)`：各区間の最大値。

## 使い方

```python
from library_codex.sequence_structure.SlidingWindowMinimum import sliding_window_minimum, sliding_window_maximum

a = [4, 1, 1, 3, 5]
assert sliding_window_minimum(a, 3) == [1, 1, 1]
assert sliding_window_maximum(a, 3) == [4, 3, 5]
assert sliding_window_minimum(a, 3, index=True) == [2, 2, 2]
assert sliding_window_minimum(a, 3, index=True, rightmost=False) == [1, 1, 2]
```

最初の区間 `[4, 1, 1]` では `a[1]` と `a[2]` が最小。標準では右の `2`、`rightmost=False` なら左の `1` を返す。最後の区間 `[1, 3, 5]` では最小値が `a[2]` だけなので、どちらでも `2` になる。

## 注意点

- `result[i]` は半開区間 $$[i,i+K)$$ の答え。`index=True` の添字は元の列を基準にする。
- $$K \leq 0$$ または $$K > N$$ なら `[]` を返す。
- 出力を除く作業領域はリスト・タプルで $$O(K)$$。それ以外の入力はリストに変換するため、別に $$O(N)$$ の領域を使う。
