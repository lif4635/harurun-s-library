# 木を頂点番号の列で表す

## 主な機能

番号付きの木を整数列で表す。小さな木を重複なく列挙したり、テスト用の木を一様ランダムに作ったりできる。

## 使い方

1を中心にした星では、最小の葉を0、2の順で外すと、どちらの隣も1。残り2頂点で止めるので、符号は `[1, 1]` になる。

```python
from library_codex.tree.PruferCode import prufer_encode, prufer_decode, prufer_decode_edges

tree = [[1], [0, 2, 3], [1], [1]]
code = prufer_encode(tree)
assert code == [1, 1]
assert prufer_decode(code) == tree
assert prufer_decode_edges(code) == [(0, 1), (2, 1), (1, 3)]
```

- `prufer_encode(tree)` は入力を変更しない。各辺は両方向に1回ずつ入れる。`[[], [0]]` のように逆向きの辺がない場合や、重複辺・閉路・非連結の場合は `ValueError`。
- `prufer_decode(code)` は各辺を両方向に入れた隣接リストを返す。隣接頂点の順番は元の木と違うことがある。
- `prufer_decode_edges(code)` は葉を外す順の辺に、最後の2頂点を結ぶ辺を加えて返す。各辺は1回だけ現れる。
- 頂点 v の次数は、符号に v が現れた回数に1を足した値。例えば `[1, 1]` なら頂点1の次数は3で、他の頂点はすべて葉。

## 木を全列挙する

2頂点以上では、N頂点の木と長さ N−2 の頂点番号の列が一対一に対応する。4頂点なら長さ2の列をすべて試せばよい。

```python
from itertools import product
from library_codex.tree.PruferCode import prufer_decode_edges

trees = [prufer_decode_edges(code) for code in product(range(4), repeat=2)]
assert len(trees) == 16
```

各位置にどの頂点番号を置いてもよい。全列挙の代わりに各位置を独立に一様に選ぶと、番号付きの木も一様に選べる。

## 葉の探し方

符号化では、葉を外すときだけその隣接リストを読む。外した葉の次数欄に接続先を記録し、後で逆向きの辺と照合する。復号では、符号の残りの部分での出現回数に1を足すと次数が分かる。

どちらも次数1の最小の頂点を探す。探索位置より小さい番号が新たに葉になったときだけ、その頂点を先に処理する。探索位置は右にしか動かず、各辺も定数回しか読まないので全体で `O(N)` 時間。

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
