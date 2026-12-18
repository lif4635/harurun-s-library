# 置換群の生成元の簡約

## 主な機能

置換の集合 $$A\subseteq S_n$$ が与えられる。$$G=\langle A\rangle$$ の生成元を、各点の移り先ごとに整理する。

返り値の各行の長さから、$$G$$ の元を列挙せずに位数を求められる。

## 使い方

互換 $$(0\;1),(1\;2)$$ が生成する群は $$S_3$$ で、位数は 6。

```python
from math import prod
from library_codex.algorithm.PermutationGroup import simplify_permutation_subgroup

generators = [[1, 0, 2], [0, 2, 1]]
levels = simplify_permutation_subgroup(3, generators)
sizes = [len(row) for row in levels]
order = prod(sizes[1:])
assert sizes == [0, 2, 3] and order == 6
```

## 返り値の読み方

- `levels[i]` には、$$i$$ より大きい点をすべて固定する $$G$$ の元のうち、$$i$$ の移り先ごとに 1 つの代表元が入る。移り先は代表元 `p` の `p[i]` で読む。
- `levels[0]` は空。位数の計算ではこの行を除く。

$$
|G|=\prod_{i=1}^{n-1}\lvert\mathrm{levels}[i]\rvert
$$

例では 2 の移り先が 3 通り、2 を固定したときの 1 の移り先が 2 通りある。

```python
images = sorted(p[2] for p in levels[2])
fixing_two = levels[1]
assert images == [0, 1, 2]
assert sorted(fixing_two) == [[0, 1, 2], [1, 0, 2]]
```

## 固定点の省略

`force_size_n=False` で、各代表元の末尾の固定点を省く。第 $$i$$ 行の代表元の長さは $$i+1$$ になる。

```python
short = simplify_permutation_subgroup(3, generators, force_size_n=False)
lengths = [[len(p) for p in row] for row in short]
assert lengths == [[], [2, 2], [3, 3, 3]]
```

## 計算量

入力の置換を $$K$$ 個とする。最初の消去に $$O(Kn^2)$$ 時間。残りが $$m$$ 点の段では、生成元と移り先の組は高々 $$O(m^3)$$ 個で、各組の処理に $$O(m^2)$$ 時間かかる。全体で時間 $$O(Kn^2+n^6)$$、追加領域 $$O(n^3)$$。
