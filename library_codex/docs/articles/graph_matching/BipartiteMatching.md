# 二部グラフの最大マッチング

## 主な機能

- `pairs()`：同じ頂点を二度使わずに、できるだけ多くの辺を選ぶ。
- `maximum_independent_set()`：隣り合わない頂点をできるだけ多く選ぶ。例えば、上下左右に隣接しないように駒を置けるマスを求められる。
- `minimum_vertex_cover()`：すべての辺の少なくとも片端を、できるだけ少ない頂点で押さえる。

## 使い方

無向隣接リストを渡すと、自動で左右に分ける。結果の頂点番号は入力と同じ。

```python
from library_codex.graph_matching.BipartiteMatching import BipartiteMatching

graph = [[1, 3], [0, 2], [1], [0]]
matching = BipartiteMatching(graph)
assert matching.solve() == 2
assert matching.pairs() == [(0, 3), (2, 1)]
assert matching.mates() == [3, 2, 1, 0]
assert matching.maximum_independent_set() == [1, 3]
assert matching.minimum_vertex_cover() == [0, 2]
```

- `solve()` は選べる辺の最大本数。ほかのメソッドを先に呼んでもよい。
- `mates()[v]` は頂点 `v` の相手。相手がいなければ `-1`。
- 最大独立集合と最小頂点被覆は互いに補集合。この例では頂点 0 と 2 を取り除くと、残る 1 と 3 の間に辺がない。

## 左右を指定する場合

左の頂点 0、1 は右の 0 としか組めず、左の 2 は右の 1、2 と組めるとする。

```python
from library_codex.graph_matching.BipartiteMatching import BipartiteMatching

matching = BipartiteMatching(3, 3)
for u, v in [(0, 0), (1, 0), (2, 1), (2, 2)]:
    matching.add_edge(u, v)

left, right = matching.maximum_independent_set()
assert (left, right) == ([0, 1], [1, 2])
assert matching.minimum_vertex_cover() == ([2], [0])
assert matching.solve() == 2

vertices = left + [3 + v for v in right]
assert vertices == [0, 1, 4, 5]
matching.add_edge(1, 1)
assert matching.solve() == 3
```

- `left` と `right` は左右それぞれの頂点番号の昇順リスト。左の 1 と右の 1 は別の頂点。
- [Library Checker の最大独立集合](https://judge.yosupo.jp/problem/bipartite_independent_set) のように通し番号で出力するなら、右の番号に左の頂点数を足す。
- `pairs()` の各要素は `(左の番号, 右の番号)`。`match_left[u]` と `match_right[v]` も左右別の番号を使う。`mates()` は通し番号を使う。

## グリッドで隣接しないマスを選ぶ

```python
from library_codex.graph_matching.BipartiteMatching import BipartiteMatching

grid = ["...", ".#."]
height, width = len(grid), len(grid[0])
graph = [[] for _ in range(height * width)]
for row in range(height):
    for col in range(width):
        if grid[row][col] == "#":
            continue
        u = row * width + col
        for dr, dc in ((1, 0), (0, 1)):
            r, c = row + dr, col + dc
            if r < height and c < width and grid[r][c] != "#":
                v = r * width + c
                graph[u].append(v)
                graph[v].append(u)

matching = BipartiteMatching(graph)
chosen = matching.maximum_independent_set()
cells = [divmod(v, width) for v in chosen if grid[v // width][v % width] != "#"]
assert cells == [(0, 1), (1, 0), (1, 2)]
pairs = [(divmod(u, width), divmod(v, width)) for u, v in matching.pairs()]
```

- `cells` は選んだマスの `(行, 列)` のリスト。`pairs` は隣接するマスを二つずつ組にした結果。
- 壁も孤立頂点として最大独立集合に入るので、最後に除く。最小辺被覆は孤立頂点が一つでもあると `None`。

## 必ず使われる頂点と辺

- `essential_vertices()`：すべての最大マッチングで相手がいる頂点を `True` にする。相手は毎回違ってもよい。隣接リストなら頂点ごとの真偽値列、左右を指定した場合は `(左の真偽値列, 右の真偽値列)`。
- `essential_edges()`：すべての最大マッチングに入る辺。`allowed_edges()` は少なくとも一つに入る辺。
- どれか一つの最大マッチングに使える頂点は孤立頂点以外のすべて。未マッチの頂点があれば、隣の頂点の相手をその頂点に替えても本数は変わらない。

## 注意点

- 無向隣接リストには各辺を両端に入れる。奇閉路や自己ループがあれば `ValueError`。
- 辺の追加には `add_edge(u, v)` を使う。`graph` や `match_left`、`match_right` は直接書き換えない。
- 自動彩色の場合は追加する辺も元の頂点番号で指定する。同色の二頂点を結ぶときは改めて彩色し、二部グラフでなくなる場合は追加前の状態を保って `ValueError`。

## 仕組み

最初に、残りの相手が少ない頂点を優先して辺を選ぶ。左の各頂点の次数が高々 1 なら、隣のある右頂点ごとに一本ずつ選べば最大になる。

一般の場合は、未マッチの左頂点までの交互路が短い相手へ右頂点を割り当て直す。辺の走査量を制限し、距離の再計算は最大 16 回。まだ最大と判定できなければ Hopcroft–Karp 法で残りの増加路を探す。

最大マッチングを求めたら、未マッチの左頂点から、左から右には選ばなかった辺、右から左には選んだ辺をたどる。到達した左頂点と到達しなかった右頂点が最大独立集合。残りが最小頂点被覆で、その個数は最大マッチングの本数に等しい。

## 計算量

全頂点数を $$V$$、辺数を $$E$$ とする。使用領域は $$O(V+E)$$。

- `solve()` は最悪 $$O((V+E)\sqrt V)$$。辺を追加するまでは次回以降 $$O(1)$$。
- `maximum_independent_set()` と `minimum_vertex_cover()` は `solve()` に加えて最初の一回が $$O(V+E)$$。交互路の到達結果を共有するので、以降はどちらも $$O(V)$$ で新しいリストを返す。
- `add_edge()` はならし $$O(1)$$。再彩色が必要な場合は $$O(V+E)$$。
