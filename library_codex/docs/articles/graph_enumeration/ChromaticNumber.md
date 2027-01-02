# グラフの彩色数と各頂点の色

## 主な機能

単純無向グラフの頂点を、辺で結ばれた二頂点が異なる色になるように塗る。

- `chromatic_number(graph, exact=True)` は必要な色数の最小値を返す。
- `chromatic_number_from_edges(n, edges, exact=True)` は無向辺の列から同じ値を求める。
- `minimum_vertex_coloring(graph)` は最小色数で塗ったときの各頂点の色を返す。

小規模なグラフ向けで、最悪の場合は指数時間がかかる。

## 使い方

4 頂点の閉路は交互に 2 色で塗れる。対角線を 1 本加えると三角形ができるので 3 色必要になる。

```python
from library_codex.graph_enumeration.ChromaticNumber import chromatic_number, chromatic_number_from_edges, minimum_vertex_coloring

graph = [[1, 3], [0, 2], [1, 3], [0, 2]]
assert chromatic_number(graph, exact=True) == 2
color = minimum_vertex_coloring(graph)
assert color[0] == color[2] != color[1] == color[3]
assert len(set(color)) == 2

edges = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
assert chromatic_number_from_edges(4, edges, exact=True) == 3
```

## 返り値

- `color[v]` は頂点 `v` の色番号。上の例では `[0, 1, 0, 1]` と `[1, 0, 1, 0]` のどちらも正しい。
- 色番号は $$0,\ldots,k-1$$。色数と塗り分けの両方が必要なら、復元した配列から `k = len(set(color))` と求める。
- 頂点がなければ色数は 0、塗り分けは `[]`。頂点があって辺がなければ全頂点を色 0 で塗る。

## 三角形が 1 頂点を共有する場合

三角形 $$(0,1,2)$$ と $$(2,3,4)$$ は、共有する頂点 2 の色をそろえれば、どちらも同じ 3 色で塗れる。

```python
from library_codex.graph_enumeration.ChromaticNumber import minimum_vertex_coloring

graph = [[1, 2], [0, 2], [0, 1, 3, 4], [2, 4], [2, 3]]
color = minimum_vertex_coloring(graph)
assert set(color[:3]) == set(color[2:]) == {0, 1, 2}
```

例えば前半の 3 頂点の色が `[0, 1, 2]` で、後半も別に塗ると `[0, 1, 2]` だったとする。後半だけ色 0 と 2 を交換すると `[2, 1, 0]` になり、全体を `[0, 1, 2, 1, 0]` と塗れる。

## 注意点

- 隣接リストには辺の両方向を入れる。辺の列なら各辺は一度でよい。同じ辺の重複は無視する。
- 色数だけを求めるとき、厳密な答えが必要なら `exact=True` を指定する。既定の `False` では、探索を途中で打ち切って部分集合 DP に移った場合に限り、二つの法での判定がともに 0 になって色数を過大評価する可能性がある。
- `minimum_vertex_coloring` は常に厳密。最適な塗り分けが複数ある場合はそのうち一つを返す。

## 仕組み

関節点でグラフを分け、点双連結成分ごとに最小色数で塗る。共有する頂点の色を上の例のようにそろえれば、全体の彩色数は各成分の最大値になる。橋だけなら両端を異なる色にすればよい。

補グラフが非連結なら、異なる成分の頂点は元のグラフですべて隣接する。色を共有できないので、各成分の彩色数を足す。

これ以上分割できない部分では、互いに隣接する頂点を先に別々の色で塗る。その後は隣で使われた色の種類が多い頂点から試し、見つかった色数を改善できない枝を省く。

頂点数を $$N$$、辺数を $$M$$、探索状態数を $$S$$ とすると、分割と探索に $$O(M+N^2+NS)$$ 回のビット集合演算を使う。保持するのは $$O(N)$$ 個の整数で、各マスクは最大 $$N$$ ビット。

8 頂点以下では直接探索する。9～22 頂点でも関節点を探す前に短い探索を試し、解けなかった場合に分割する。さらに分割後の探索が長引くと、色数だけを求める場合に限り全体の部分集合 DP に切り替える。この場合は別に $$O(N2^N)$$ 回の整数演算と $$O(2^N)$$ 個の整数が必要になる。
