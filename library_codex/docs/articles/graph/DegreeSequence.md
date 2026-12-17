# 次数を指定してグラフを作る

## 主な機能

- `realize(degrees)` は、各頂点から出る辺の本数を指定して、自己ループも多重辺もない無向グラフを1つ作る。
- `realize_bipartite(left, right)` は、左と右の頂点の次数を別々に指定して二部グラフを作る。行和と列和を指定した0–1行列なら、1を置くマスの一覧が得られる。

どちらも頂点の総数を N、出力する辺の本数を M として `O(N + M)` 時間。存在するかだけなら `is_graphical` と `is_bigraphical` で `O(N)` 時間で判定できる。

## 使い方

4人がそれぞれ3人、1人、1人、1人と対戦する。組み合わせを重複させない場合、最初の人が残りの3人全員と対戦するしかない。

```python
from library_codex.graph.DegreeSequence import is_graphical, realize

edges = realize([3, 1, 1, 1])
assert {tuple(sorted(e)) for e in edges} == {(0, 1), (0, 2), (0, 3)}
assert not is_graphical([3, 3, 1, 1])
```

次は3人に2日間の当番を割り当てる。担当日数は順に1日、2日、1日で、初日に3人、翌日に1人必要とする。

```python
from library_codex.graph.DegreeSequence import is_bigraphical, realize_bipartite

days = [1, 2, 1]
staff = [3, 1]
edges = realize_bipartite(days, staff)
assert edges is not None
assert set(edges) == {(0, 0), (1, 0), (1, 1), (2, 0)}

table = [[0] * len(staff) for _ in days]
for i, j in edges:
    table[i][j] = 1
assert table == [[1, 0], [1, 1], [1, 0]]
assert not is_bigraphical([2, 2, 0], [3, 1])
```

- `(i, j)` は人 `i` が日 `j` を担当することを示す。左右は別々に番号を振るので `(0, 0)` も使える。
- `[2, 2, 0]` では初日に出られる人が2人しかいない。合計は4で一致しても、3人必要な日は埋まらない。
- 構築できないときは `None`。全員の希望が0なら `[]` なので、失敗の判定には `edges is None` を使う。

## 仕組み

二部グラフでは、担当日数が多い順に k 人選んだとき、この人たちが日 j に担当できるのは最大でも次の人数になる。

$$\min(k,\mathrm{staff}_j)$$

どの k についても希望日数の合計がこの上限の総和以下で、全体の合計も一致すれば構築できる（Gale–Ryser の定理）。通常のグラフでは Erdős–Gallai の条件を使う。どちらも次数ごとの人数を数えて判定し、不可能な場合は辺を作らない。

構築時は残りの次数の小さい順に頂点を並べ、必要な本数だけ末尾側から接続先の次数を選ぶ。同じ次数の頂点ならそのグループの先頭を使うと、次数を1減らすだけで前のグループに移る。頂点を並べ直す必要はない。

## 注意点

- どちらも整数列を渡す。負の次数や相手の数を超える次数は実現できない。
- 辺の順番や、複数の解のうちどれが選ばれるかは指定できない。通常のグラフでは連結性も保証しない。
- 特定の人と日を禁止するような制約は扱わない。その場合は許された組だけを辺にした最大流を使う。
- 行列全体に展開する場合は、別途、行数と列数の積に比例する時間と領域が必要。
