# LIS・LDS の長さや転倒数を指定して順列を作る

## 主な機能

0 から $$n-1$$ までを一度ずつ並べ、条件に合う順列のうち辞書順最小のものを返す。

- `lis_lds_permutation`：最長増加部分列と最長減少部分列の長さを両方指定する。
- `inversion_permutation`：転倒数を指定する。

どちらも構築は $$O(n)$$ 時間。返すリスト以外に必要な領域は $$O(1)$$。

## 使い方

### LIS と LDS がともに 3

```python
from library_codex.combinatorics.PermutationConstruction import lis_lds_permutation

p = lis_lds_permutation(7, 3, 3)
assert p == [0, 3, 2, 1, 6, 5, 4]
assert lis_lds_permutation(7, 2, 3) is None
```

`[0] [3, 2, 1] [6, 5, 4]` と区切る。増加部分列は各区切りから高々1個ずつ選べる。減少部分列は区切りをまたげない。たとえば `[0, 1, 4]` と `[3, 2, 1]` がそれぞれ最長になる。

### 転倒数が 4

```python
from library_codex.combinatorics.PermutationConstruction import inversion_permutation

p = inversion_permutation(5, 4)
assert p == [0, 2, 4, 3, 1]
assert inversion_permutation(5, 11) is None
```

左にある値のほうが大きい組は、値で書くと `(2, 1)`、`(4, 3)`、`(4, 1)`、`(3, 1)` の4組。

## 注意点

- 解がないときは `None`。引数がすべて 0 なら空の順列 `[]` が解なので、区別するときは `p is None` で判定する。
- 正の長さ $$n$$ に対して LIS 長 $$a$$、LDS 長 $$b$$ を指定できるのは、両方が正で $$a+b-1\le n\le ab$$ のときに限る。
- 転倒数の範囲は $$0\le k\le n(n-1)/2$$。0 なら昇順、最大なら降順になる。

## 仕組み

LIS と LDS の指定では、連続する値を小さい方から $$a$$ 個の区間に分け、区間内を降順にする。各区間に1個ずつ置いた後、残りを右の区間から長さ $$b$$ まで詰める。

先頭の区間の長さは $$s=\max(1,n-(a-1)b)$$。先頭の値を $$s-1$$ より小さくすると、後ろにそれより大きい値が $$(a-1)b$$ 個を超えて残る。これらを各位置で終わる LIS 長で分類すると、長さは高々 $$a-1$$ 種類で、同じ長さの値は降順に並ぶため各組は高々 $$b$$ 個。したがってこれ以上小さくできない。同じ上限を順に使うと先頭は $$s-1,\ldots,0$$ となり、残りも同様に決まる。

転倒数の指定では、後ろの $$m$$ 個だけで作れる転倒数は最大 $$m(m-1)/2$$。小さい値を先頭から順に置き、残りだけでは足りなくなる位置で、不足分だけ大きい値を選ぶ。その後は降順に並べる。
