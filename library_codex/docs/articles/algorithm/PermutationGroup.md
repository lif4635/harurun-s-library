# 置換群の位数と代表元

## 主な機能

長さ $$n$$ の置換が $$K$$ 個与えられる。これらを何度でも合成して作れる置換は、恒等置換を含めて何通りあるか。

- `permutation_group_order` は異なる置換の個数（群の位数）を整数で返す。
- `simplify_permutation_subgroup` は一部の点を固定したとき、次の点をどこに移せるか、移り先ごとに置換を一つずつ返す。

どちらも群全体を列挙しない。時間の保守的な上界は $$O(Kn^2+n^6)$$、追加領域は $$O(n^3)$$。

## 使い方

`[1, 0, 2]` は 0 と 1 を入れ替える。これだけなら、何もしない場合を含めて 2 通り。1 と 2 の交換も使えると、3 点の並べ替えはすべて作れる。

```python
from library_codex.algorithm.PermutationGroup import permutation_group_order

generators = [[1, 0, 2], [0, 2, 1]]
assert permutation_group_order(3, generators[:1]) == 2
order = permutation_group_order(3, generators)
assert order == 6
```

- `p[i]` は点 `i` の移り先。`q` の後に `p` を適用すると `p[q[i]]` に移る。
- 生成元が空なら恒等置換だけなので 1。[Library Checker](https://judge.yosupo.jp/problem/permutation_group_order) の答えは `order % 998244353`。

## 代表元の表を作る

```python
from math import prod
from library_codex.algorithm.PermutationGroup import simplify_permutation_subgroup

generators = [[1, 0, 2], [0, 2, 1]]
levels = simplify_permutation_subgroup(3, generators)
sizes = [len(row) for row in levels]
assert sizes == [0, 2, 3]
assert sorted(p[2] for p in levels[2]) == [0, 1, 2]
assert sorted(levels[1]) == [[0, 1, 2], [1, 0, 2]]
assert prod(sizes[1:]) == 6
```

## 返り値の読み方

- `levels[2]`：点 2 の移り先は 0、1、2 の 3 通り。
- `levels[1]`：点 2 を動かさないとき、点 1 の移り先は 0、1 の 2 通り。
- `levels[0]`：残り 1 点の行き先は自動的に決まるので空。位数はこの行を除いて $$3\times 2=6$$。

`force_size_n=False` を指定すると、`levels[i]` の各置換の末尾から固定された点を省き、長さを $$i+1$$ にする。

## 仕組み

点 $$i$$ を $$u$$ に移す置換を一つ選ぶと、同じ移り先をもつ置換は、その前に $$i$$ を固定する置換を合成してすべて作れる。どの移り先についても個数が等しいため、大きい番号から順に固定し、各段の移り先の個数を掛ければよい。

例えば `[1, 0, 3, 2]` だけを使うと、0 と 1、2 と 3 は必ず同時に入れ替わる。点 3 を固定すると 0 と 1 も交換できないので、位数は 4 ではなく 2。

## 注意点

- 生成元は一度だけ走査する。各置換には `range(n)` の要素を一度ずつ含むリストやタプルを渡す。
- $$n<1$$ または長さや要素が不正な置換を渡すと `ValueError`。
- 代表元の選び方と行内の順序は一意ではない。移り先は代表元 `p` の `p[i]` で調べる。
