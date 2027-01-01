# 上下限付き最小費用流の比較

[実装](../graph_flow/MinCostBFlow.py) · [検算](../verify/graph_flow/test_min_cost_b_flow.py) · [比較コード](../benchmarks/compare_min_cost_b_flow.py) · [全試行の時間、RSS、入力とソースのハッシュ](../../verify/library_checker/benchmarks/comparisons/min-cost-b-flow.json)

## ポテンシャルの復元

費用を $$S=V+1$$ 倍したグラフで費用スケーリングを終えると、整数ポテンシャル $$p$$ は各残余辺について $$Sc+p_u-p_v\ge -1$$ を満たす。

$$(-p_v)\bmod S$$ として現れない整数 $$t$$ を $$0\le t<S$$ から一つ選ぶ。頂点が $$S-1$$ 個なので必ず見つかる。$$p_v+t=S d_v+r_v$$ と書けば、どの剰余も $$1\le r_v\le S-1$$。よって

$$S(c+d_u-d_v)\ge -1-r_u+r_v\ge 1-S$$

左辺は $$S$$ の倍数だから非負。したがって $$d$$ をそのまま `dual` に使える。辺の緩和を繰り返した旧版の最悪 $$O(VE)$$ に対し、復元は $$O(V)$$ 時間・領域。`run` 全体の最悪計算量は変わらない。

超過を送り出す処理でも、頂点ごとの残量を手元に置き、残量が非正から正に変わったときだけキューへ追加した。負の自己ループは最初に飽和させ、ポテンシャルの更新時には自分自身を行き先に含めない。

## 同一入力での比較

2027-01-01（日本時間）、Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。基準は `1c8b7e457fbb90dc8d4db4368c15670e160a61e9`。同じ MaxFlow を使い、新旧の実行順を交互にして、各 5 回を別プロセスで直列実行。時間は `run()` だけの中央値で、JIT を含む。最大 RSS は初期化と辺登録を含み、検算を除く。乱数の種は 10158。

| 入力 | 旧 (ms) | 新 (ms) | 最大 RSS (MiB) 旧 / 新 |
| --- | ---: | ---: | ---: |
| 50 対 50 の割当、全 2,500 辺 | 59.85 | 60.01 | 75.47 / 75.23 |
| 100 頂点、符号付き上下限・費用の 1,000 辺 | 95.26 | 80.87 | 74.58 / 74.54 |
| 3,000 頂点の経路、末端の辺だけ単価 1 | 315.35 | 62.13 | 77.06 / 76.41 |
| 20 頂点の閉路、各 150 本の並行辺 | 67.35 | 65.70 | 75.79 / 75.72 |

旧版で末端から逆順に値が伝わる経路では約 5.1 倍。割当では中央値が 0.16 ms 長く、並行辺でも新版の最も遅い試行は 107.6 ms と旧版の 73.0 ms を上回った。負荷と JIT の揺れがあり、どの入力でも速くなるとは言えない。変更点ごとの寄与は分離していない。

各試行で入力と総費用を照合し、各辺の上下限、頂点ごとの収支、費用の再計算、すべての残余辺の補正費用が非負であることを確認した。最適な流量やポテンシャルは一意とは限らないため一致条件に含めていない。

## 公式入力での再検証

Library Checker `3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8` の [Minimum Cost b-flow 57 件](../../verify/library_checker/results/min_cost_b_flow.json) と [Inv of Formal Power Series 27 件](../../verify/library_checker/results/inv_of_formal_power_series.json) をローカルの公式チェッカーで検証した。前者は大きな費用の 3 件、後者は同一係数の 2 件を含む。後者の実装は変更していない。オンライン提出や他の提出との速度比較はしていない。

全件検証で遅かった各 3 件を 5 回ずつ再実行。起動、入出力、JIT 込み。[最小費用流の各試行](../../verify/library_checker/benchmarks/min_cost_b_flow.json) · [逆数の各試行](../../verify/library_checker/benchmarks/inv_of_formal_power_series.json)

| 問題 | 入力 | 中央値 (秒) | 最大 RSS (MiB) |
| --- | --- | ---: | ---: |
| 最小費用流 | `goto_09` | 0.194 | 63.0 |
| 最小費用流 | `near_minimum_00` | 0.191 | 62.5 |
| 最小費用流 | `goto_08` | 0.200 | 62.4 |
| 逆数 | `random_04` | 0.688 | 112.8 |
| 逆数 | `max_random_01` | 0.730 | 127.8 |
| 逆数 | `random_01` | 0.747 | 113.0 |

## 再実行

Linux 上で `$OFFICIAL` に上記の公式リポジトリを指定し、ライブラリのルートで実行する。全件の所要時間により反復対象は変わる。

```sh
pypy3 -m pytest -q library_codex/verify/graph_flow/test_min_cost_b_flow.py
pypy3 library_codex/benchmarks/compare_min_cost_b_flow.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/min-cost-b-flow.json
pypy3 library_codex/tools/check_library_checker.py test min_cost_b_flow inv_of_formal_power_series --official "$OFFICIAL"
pypy3 library_codex/benchmarks/official_benchmark.py min_cost_b_flow inv_of_formal_power_series --official "$OFFICIAL" --repeat 5 --slowest 3
```
