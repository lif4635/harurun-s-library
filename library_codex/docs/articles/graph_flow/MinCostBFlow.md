# 供給・需要と流量上下限のある最小費用流

各頂点で必要な流出量と流入量の差、各辺の流量の下限・上限と単位費用を与え、総費用が最小になる流量を求める。

## 主な機能

- `add_supply(v, b)` で頂点 $$v$$ の「流出量 − 流入量」に $$b$$ を足す。`add_demand(v, b)` なら引く。
- `add_edge(u, v, lower, upper, cost)` で、流量を上下限の範囲に収めたい有向辺を追加する。
- `run()` で解の有無と最小費用を求める。各辺の流量は `get_flow(i)` で読める。

## 使い方

頂点 0 から 2 へ 4 単位送る。1 を経由すると単価は $$3-1=2$$ だが、3 単位までしか通せない。残りの 1 単位は単価 5 の直通辺に流す。

```python
from library_codex.graph_flow.MinCostBFlow import MinCostBFlow

g = MinCostBFlow(3)
g.add_supply(0, 4)
g.add_demand(2, 4)
g.add_edge(0, 1, 1, 3, 3)
g.add_edge(1, 2, 0, 5, -1)
g.add_edge(0, 2, 0, 4, 5)

feasible, cost = g.run()
assert feasible and cost == 11
assert [g.get_flow(i) for i in range(3)] == [3, 3, 1]
```

## 返り値

- `feasible`：すべての条件を満たす流れが存在するか。存在しないときの返り値は `(False, 0)`。
- `cost`：最小費用。この例では $$3\times 2+1\times 5=11$$。
- `g.get_flow(i)`：追加順で $$i$$ 番目の辺の流量。`i` は `add_edge` の返り値。
- `g.dual[v]`：頂点 $$v$$ の整数ポテンシャル。値は一意とは限らない。

## 送る量も選ぶ場合

始点 $$s$$ から終点 $$t$$ へ送る量を $$L$$ 以上 $$R$$ 以下で選ぶなら、供給・需要を固定する代わりに `add_edge(t, s, L, R, 0)` を加える。終点から始点へ戻した流量が、そのまま送りたい量になる。

次の例では 1 以上 5 以下のうち、単価が負の辺を使い切る 3 単位が最適。

```python
from library_codex.graph_flow.MinCostBFlow import MinCostBFlow

g = MinCostBFlow(2)
g.add_edge(0, 1, 0, 3, -2)
g.add_edge(0, 1, 0, 4, 1)
back = g.add_edge(1, 0, 1, 5, 0)
assert g.run() == (True, -6)
assert g.get_flow(back) == 3
```

## 注意点

- 流量の上下限・費用・供給・需要には整数を使う。上下限は両端を含み、負の値も指定できる。
- 供給・需要の指定がない頂点では流入量と流出量が等しい。自己ループはこの差には影響しないが、費用には含まれる。
- `run()` は一度だけ呼べる。呼び出した後は辺や供給・需要を追加できない。流量とポテンシャルは `feasible` が `True` のときだけ使う。

## 最適性の確認

辺 $$u\to v$$ の単位費用を $$c$$、頂点のポテンシャルを $$p$$ とする。各辺で次の条件が成り立てば、残余グラフに費用が負の閉路はない。

- 流量が上限未満なら $$c+p_u-p_v\ge 0$$。
- 流量が下限より大きければ $$c+p_u-p_v\le 0$$。

上下限のどちらにも達していない辺では、両方の条件から $$c+p_u-p_v=0$$ になる。
