# トポロジカルソートと順序の一意性

## 主な機能

有向グラフのすべての辺 $$u\to v$$ について、$$u$$ が $$v$$ より前に来るように全頂点を並べる。

- `topological_sort(g)` は条件を満たす順序を 1 つ求める。計算量は $$O(V+E)$$。
- `check_unique=True` で、並べ方が 1 通りかどうかも分かる。
- `lexicographical=True` で辞書順最小の順序を選ぶ。計算量は $$O(E+V\log(V+1))$$。

## 使い方

```python
from library_codex.graph.TopologicalSort import topological_sort

g = [[2], [2], []]
order, unique = topological_sort(g, check_unique=True)
assert order == [0, 1, 2] and not unique

g[1].append(0)
assert topological_sort(g, check_unique=True) == ([1, 0, 2], True)

g[2].append(1)
assert topological_sort(g) is None
assert topological_sort(g, check_unique=True) == (None, False)
```

最初のグラフでは 0 と 1 をどちらも 2 より先に置けばよく、`[1, 0, 2]` も正解。辺 $$1\to 0$$ を足すと 1 通りに決まる。さらに $$2\to 1$$ を足すと閉路になる。

- `order`：頂点を並べたリスト。閉路があれば `None`。
- `unique`：並べ方がちょうど 1 通りなら `True`。空グラフは `([], True)`。

## 辞書順と入次数

```python
g = [[1], [], []]
deg = [0, 1, 0]
assert topological_sort(g) == [0, 2, 1]
assert topological_sort(g, True, in_deg=deg) == [0, 1, 2]
assert deg == [0, 1, 0]
```

通常は先に候補に入った 2 を、辞書順では 0 の直後に選べるようになった 1 を先に置く。

- `g[u]` には行き先の番号か、行き先を先頭にした組を並べる。重みは使わない。
- 入次数が手元にあれば `in_deg` に渡せる。多重辺は 1 本ずつ数える。辺との一致は検査しない。

## 一意性の判定

入次数が 0 の頂点が同時に 2 個以上あれば、閉路のないグラフではどちらを先に置いても最後まで並べられる。最初の候補が 1 個以下なら、初めて候補が複数になるのは、1 頂点を取り除いて新たに 2 個以上の候補が生じたときに限る。
