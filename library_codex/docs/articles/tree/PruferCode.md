# 木を頂点番号の列で表す

## 主な機能

番号付きの木を短い整数列に変換し、その列から同じ辺を復元できる。頂点数が N で2以上なら、長さ N−2 の頂点番号の列と木が一対一に対応する。小さな木を重複なく全列挙したいときや、ランダムテスト用の木を作りたいときに使う。符号化も復号も `O(N)` 時間。

## 使い方

頂点1を中心に0、2、3がつながる星を考える。葉のうち番号が最小の0を外して、その隣の1を記録する。次に葉の2を外して、また1を記録する。2頂点だけ残ったところで止めると、符号は `[1, 1]` になる。

```python
from library_codex.tree.PruferCode import prufer_encode, prufer_decode, prufer_decode_edges

tree = [[1], [0, 2, 3], [1], [1]]
code = prufer_encode(tree)
assert code == [1, 1]
assert prufer_decode(code) == tree
assert prufer_decode_edges(code) == [(0, 1), (2, 1), (1, 3)]
```

- `prufer_decode(code)` は各辺を両方向に入れた隣接リストを返す。隣接頂点の順番は元の木と違うことがある。
- `prufer_decode_edges(code)` は葉を外す順の辺に、最後の2頂点を結ぶ辺を加えて返す。各辺は1回だけ現れる。
- 頂点 v の次数は、符号に v が現れた回数に1を足した値。例えば `[1, 1]` なら頂点1の次数は3で、他の頂点はすべて葉。

## 木を全列挙する

```python
from itertools import product
from library_codex.tree.PruferCode import prufer_decode_edges

trees = [prufer_decode_edges(code) for code in product(range(4), repeat=2)]
assert len(trees) == 16
```

各位置にどの頂点番号を置いてもよい。全列挙の代わりに各位置を独立に一様に選ぶと、番号付きの木も一様に選べる。

## 復号の仕組み

列に残っている各番号の出現回数に1を足すと、残っている木での次数が分かる。次に外すのは次数1のうち最小の頂点。隣の頂点が新たに葉になり、探索位置よりも番号が小さければ次はその頂点を使う。それ以外では探索位置を右に進めればよく、先頭から探し直す必要はない。

## 0・1・2頂点の区別

標準形式はどの場合も空列になる。頂点数を省略した `prufer_decode([])` は2頂点と解釈する。頂点数を別に保存したくない場合は、末尾に最大の頂点番号を付ける拡張形式を使う。

```python
from library_codex.tree.PruferCode import prufer_decode, prufer_encode_extended, prufer_decode_extended

assert prufer_decode([], n=0) == []
assert prufer_decode([], n=1) == [[]]
assert prufer_decode([]) == [[1], [0]]
assert prufer_encode_extended([[]]) == [0]
assert prufer_decode_extended([1]) == [[1], [0]]
assert prufer_decode_extended([1, 1, 3]) == [[1], [0, 2, 3], [1], [1]]
```

- 拡張形式では、0頂点は `[]`、1頂点は `[0]`、2頂点は `[1]`。
- 標準形式と拡張形式では同じ列の意味が違う。拡張形式の復号には必ず `prufer_decode_extended` を使う。
