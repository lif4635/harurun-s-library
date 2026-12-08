# 許された並べ替えから作れる置換

## 主な機能

「この2点の交換」「全体の回転」など、使ってよい並べ替えを与え、それらを好きな回数・順番で繰り返して作れる置換を整理する。たとえば、ラベルの異なる駒について、作れる配置の総数を求めたいときに使う。

`simplify_permutation_subgroup`は、その総数そのものではなく、点の移り先ごとに代表置換を残した表を返す。この表から、群の要素数、つまり作れる異なる置換の総数を数えられる。すべての置換を列挙する必要はない。

点の個数をN、入力の置換数をKとすると、現在の実装の保守的な上界はO(K N² + N⁶)時間・O(N³)追加領域。Nが大きい用途向けの高速な群演算一式ではない。置換が属するかの判定や、元の操作列の復元は、この関数には含まれない。

## 使い方

3つの点について、0と1の交換、1と2の交換を許す。

```python
from math import prod
from library_codex.algorithm.PermutationGroup import simplify_permutation_subgroup

generators = [[1, 0, 2], [0, 2, 1]]
levels = simplify_permutation_subgroup(3, generators)
sizes = [len(level) for level in levels]
order = prod(len(level) or 1 for level in levels)
images = sorted(p[2] for p in levels[2])
fixing_two = levels[1]
```

- `generators[0] = [1, 0, 2]`は、点0を1へ、点1を0へ移し、点2を動かさない置換。
- `sizes`は`[0, 2, 3]`、`order`は`6`。この2つの交換を組み合わせると、3点の並べ替えをすべて作れる。
- `images`は`[0, 1, 2]`。点2はどの点へも移せる。
- `fixing_two`には`[0, 1, 2]`と`[1, 0, 2]`が入る。点2を動かさない条件でも、点1は0または1へ移せる。

## 返り値の読み方

- 全体: 長さNの三重listで、`levels[i]`が1つの段を表す。
- `levels[0]`: 空list。残りの点を全部固定すると点0も動かせないため、この段だけ省略される。
- `levels[i]`（iが1以上）: 点i+1からN-1をすべて動かさない置換だけを考える。その条件で点iを移せる先ごとに、代表置換を1つずつ保持する。
- 各代表`p`: `p[i]`が移り先。`levels[i][j]`のjを移り先とみなさない。代表の並びや、同じ移り先にどの代表を選ぶかには依存しないこと。
- `len(levels[i])`: その段での移り先の個数。各段の個数を掛けると群の要素数になる。空の0段目だけ1として扱う。

$$|G|=\prod_{i=0}^{N-1}\max(1,\lvert\mathrm{levels}[i]\rvert)$$

各段から1つずつ代表を選んで合成することで、群の置換を表せる。このように固定する点を増やして群を分ける表を、安定化列の軌道代表元と呼ぶ。代表を全部集めたlistも元と同じ群を生成するが、生成元が最小個数になる保証はない。

## 固定済みの末尾を省く

```python
short = simplify_permutation_subgroup(3, generators, force_size_n=False)
lengths = [[len(p) for p in level] for level in short]
restored = [[p + list(range(i + 1, 3)) for p in level] for i, level in enumerate(short)]
```

- `lengths`は`[[], [2, 2], [3, 3, 3]]`。第i段の代表は長さi+1になる。
- 省略した点は固定されているので、`restored`のように末尾を戻せる。この例では`restored == levels`。
- 代表数と群の要素数は変わらない。既定でも省略時でも、出力の最悪領域はO(N³)。

## 注意点

- Nは1以上。各入力置換は長さNで、0からN-1を1回ずつ含む必要がある。
- 生成元はlist・tuple・generatorで渡せる。全生成元をlistへ保存する必要はなく、入力を1回だけ走査する。各置換自体は長さNのlistやtupleにする。
- 生成元が空でも、何もしない恒等置換は作れる。群の要素数は1。N=1なら返り値は`[[]]`。
- 同じ色の駒など、区別できない要素を含む配置の数は、置換の総数とは一致しない場合がある。
- 入力listは変更しない。返った代表は呼出し側で使える通常の整数list。

## 生成元を順に渡す

```python
stream = (p for p in generators)
streamed = simplify_permutation_subgroup(3, stream)
```

- `streamed == levels`。返り値の形式・代表の選び方はlistで渡す場合と同じ。
- 生成元を読み込むたびに検査・取り込みを行う。iteratorは消費され、再利用できない。
- 不正な置換で`ValueError`になった場合、その置換まで読み込んだ状態で止まる。入力iteratorを巻き戻さない。

## 計算量の上界

入力生成元の整理には、1つあたり高々N段の消去と各段O(N)の置換合成を使うためO(K N²)。その後、残る点がm個の段では、高々O(m²)個の生成元とO(m)個の移り先の組を調べる。各組の生成・消去に高々O(m²)かかるので、段ごとの上界はO(m⁵)、全段でO(N⁶)となる。

これはループをそのまま数えた保守的な上界で、常にN⁶相当の時間がかかるという意味ではない。生成元数だけから高速に終わると判断しないこと。

消去に使う代表の逆置換は一度だけ計算して再利用する。固定済みの末尾は逆置換の保存と合成から省く。この保持領域もO(N³)に含み、上記の最悪計算量は変わらない。

## 参考

- [SymPyのbasic_orbits・basic_stabilizers・basic_transversalsの説明](https://docs.sympy.org/latest/modules/combinatorics/perm_groups.html#sympy.combinatorics.perm_groups.PermutationGroup.basic_transversals)。用語の参考。SymPyのコードやAPIを使用しているわけではない。
