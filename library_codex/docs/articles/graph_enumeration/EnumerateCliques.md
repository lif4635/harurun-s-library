# すべてのクリークを列挙する

## 主な機能

無向グラフの隣接リストを渡すと、どの2頂点の間にも辺がある頂点集合を一度ずつ列挙する。三角形と孤立点が一つずつなら、1頂点の集合が4個、辺が3本、三角形が1個で計8個になる。

結果を一覧で受け取るほか、コールバックで一つずつ集計できる。後者の作業領域は $$O(N+M)$$。

## 使い方

```python
from library_codex.graph_enumeration.EnumerateCliques import enumerate_cliques

graph = [[1, 2], [0, 2], [0, 1], []]
rows = enumerate_cliques(graph)
assert sorted(rows) == [[0], [0, 1], [0, 1, 2], [0, 2], [1], [1, 2], [2], [3]]
```

- `rows[i]` は一つのクリークに含まれる頂点番号を昇順に並べたリスト。
- `include_empty=True` なら、先頭に空集合 `[]` も含める。

### クリークごとに重みの積を求める

頂点を一つ加えるたびに、直前の積にその頂点の重みを掛ける。たとえば `[0, 1, 2]` のときは、直近の2頂点の組が `[0, 1]` なので、`products[2]` を使える。

```python
from library_codex.graph_enumeration.EnumerateCliques import enumerate_cliques

graph = [[1, 2], [0, 2], [0, 1], []]
weights = [2, 3, 5, 7]
products = [1] * (len(graph) + 1)
sums = [0] * len(products)

def collect(vertices):
    k = len(vertices)
    products[k] = products[k - 1] * weights[vertices[-1]]
    sums[k] += products[k]

assert enumerate_cliques(graph, collect) == 8
assert sums == [0, 17, 31, 30, 0]
```

- `products[k]` は直近の $$k$$ 頂点のクリークの積。空集合の積は1。
- `sums[k]` は $$k$$ 頂点のクリークの積の総和。たとえば辺の分は $$2\cdot3+2\cdot5+3\cdot5=31$$。
- `collect` を渡すと全件を保存せず、呼び出した回数を返す。受け取ったリストは保存・変更してよい。

## 注意点

- 完全グラフでは空でないクリークが $$2^N-1$$ 個ある。最大のものだけが必要な場合も、ここではすべて列挙する。
- 63頂点以下では列挙した頂点数の合計を $$S$$ として $$O(N+M+S)$$ 時間。
- 64頂点以上では番号の大きい隣接先だけを持つ。各頂点のそうした隣接先の最大数を $$D$$、列挙数を $$C$$ として期待 $$O(N+M+CD)$$ 時間。どちらもコールバック内の処理を除く。
