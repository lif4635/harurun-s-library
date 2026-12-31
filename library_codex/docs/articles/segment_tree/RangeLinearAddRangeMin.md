# 等差数列の区間加算と最小値・最小位置

## 主な機能

整数列の半開区間 $$[l,r)$$ に等差数列を足す。更新後の列で、最小値やその位置を調べられる。

- `add(l, r, a, b)` は各位置 $$i$$ に $$ai+b$$ を足す。傾き $$a$$ は負でもよい。
- `query(l, r)` は最小値を返す。
- `argmin(l, r)` は最小値を取る最も左の添字を返す。

構築は $$O(N)$$ 時間・領域。加算と各問い合わせは $$O(\log^2 N)$$ 時間。

## 使い方

```python
from library_codex.segment_tree.RangeLinearAddRangeMin import RangeLinearAddRangeMin

tree = RangeLinearAddRangeMin([5, 6, 3, 5, 7])
tree.add(1, 5, -2, 3)
assert tree.tolist() == [5, 7, 2, 2, 2]
assert tree.query(1, 5) == 2
assert tree.argmin(1, 5) == 2
assert tree.argmin(3, 5) == 3
```

- 添字 1 から順に `[1, -1, -3, -5]` を足している。最小値 2 を取るのは添字 2、3、4 の三か所。
- `argmin(3, 5)` は元の列での位置 3 を返す。区間の左端から数え直さない。

## 注意点

- 左端の増分を `first`、公差を `step` にするには `tree.add(l, r, step, first - step * l)` と書く。
- 空区間への加算は何もしない。空区間への `query` と `argmin`、範囲外の操作は `IndexError`。
- `tolist()` は現在の列のコピーを返す。計算には $$O(N)$$ 時間かかる。

## 仕組み

各区間で点 $$(i,A_i)$$ の下側凸包を考え、左右の子区間を結ぶ接線を保持する。区間全体に一次式を足しても凸包をなす頂点の順序は変わらない。部分更新では境界をまたぐ区間だけ接線を作り直す。

最小値の探索では、接線の両端が同じ高さなら左へ降りる。複数の区間をまとめるときも、同値なら添字の小さいほうを選ぶ。
