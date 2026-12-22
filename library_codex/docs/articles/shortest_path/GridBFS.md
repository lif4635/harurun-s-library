# 迷路の最短距離と経路復元

## 主な機能

- `grid_bfs(grid, start)` — 各マスまでの最短移動回数を求める。始点を複数渡すと、最も近い始点からの距離になる。
- `grid_shortest_path(grid, start, goal)` — 指定したゴールまでの距離を返す。`restore=True` なら通ったマスも返す。
- `grid_path(dist, goal)` — 手元の距離表から、ゴールまでの最短経路を 1 本取り出す。

## 使い方

```python
from library_codex.shortest_path.GridBFS import grid_bfs, grid_shortest_path, grid_path

grid = ["...#.", ".#...", "....."]
starts = [(0, 0), (0, 4)]
dist = grid_bfs(grid, starts)
assert dist[0] == [0, 1, 2, -1, 0]
assert dist[1] == [1, -1, 3, 2, 1]
assert grid_path(dist, (1, 3)) == [(0, 4), (1, 4), (1, 3)]
```

`(1, 3)` へは右上の始点から下、左の 2 歩。左上からの距離は 4 なので、距離表には 2 が入る。壁と到達できないマスはどちらも -1。

### ゴールが 1 つの場合

```python
d, path = grid_shortest_path(grid, starts, (1, 3), restore=True)
assert d == 2
assert path == [(0, 4), (1, 4), (1, 3)]
assert grid_shortest_path(grid, (0, 0), (0, 3)) == -1
```

- `d` は移動回数。到達できなければ -1。
- `path` は始点とゴールを含む座標列。始点がゴールなら 1 マス、到達できなければ空リスト。

### 右に 2 マスずつ進む場合

```python
moves = [(0, 2)]
dist = grid_bfs([".#.#."], (0, 0), moves)
assert grid_path(dist, (0, 4), moves) == [(0, 0), (0, 2), (0, 4)]
```

## 注意点

- `moves` は 1 歩で変化する行数と列数の組。移動先だけを調べるので途中の壁は飛び越せる。逆向きの移動は自動で加えない。
- `grid_path` には探索時と同じ移動規則を渡す。ゴールから移動量を引いて、距離が 1 小さいマスをたどる。最短経路が複数あれば、そのうち 1 本を返す。
- 壁にある始点は無視する。始点がすべて壁、または 0 個なら全マスが到達不能。
- 縦 $$H$$、横 $$W$$ の盤面を上下左右に移動する場合、始点が重複しなければ探索は $$O(HW)$$。距離表からの復元は経路上のマス数に比例する。
