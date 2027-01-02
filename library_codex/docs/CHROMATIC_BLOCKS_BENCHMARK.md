# 関節点で分ける頂点彩色

[実装](../graph_enumeration/ChromaticNumber.py) · [使い方](articles/graph_enumeration/ChromaticNumber.md) · [専用テスト](../verify/graph_enumeration/test_chromatic_number.py) · [比較コード](../benchmarks/compare_chromatic_number.py) · [色数の全試行](../../verify/library_checker/benchmarks/comparisons/chromatic-blocks-count.json) · [復元の全試行](../../verify/library_checker/benchmarks/comparisons/chromatic-blocks-restore.json)

## 探索の分割と復元

点双連結成分を別々に最小色数で塗る。親側と共有する関節点を $$v$$ とし、その色が親側で $$a$$、子側で $$b$$ なら、子側の色 $$a,b$$ を交換する。番号を一対一で付け替えるので、成分内の隣接頂点が同色になることはない。子側で $$a$$ を使っていなくても同じ処理でよい。各成分に必要な色数の最大値が下界であり、この色数で全体を塗れる。

- 反復 DFS で探索中の祖先と、親を経由せず戻れる祖先をビット集合で管理する。子の処理を終えたときに親より上へ戻れなければ、その子の側でまだ切り出していない頂点と親を一つの成分にする。
- 記録した順の逆に処理し、関節点の色を親側から確定する。橋だけなら隣と異なる色を直接選び、孤立点は色0にする。
- 8頂点以下の入力は直接探索する。9～22頂点では連結成分と補グラフで分けた各部分で、64回目の色の仮置きが必要になる前に解ければそのまま返す。長引けば途中の配色を捨て、関節点で分け直す。色数だけを求める場合の4,096回目での部分集合 DP への切り替えは維持した。これらの回数は正しさに必要な条件ではない。

## 同じ入力での比較

2027-01-02（日本時間）。[旧版 0a575c6](https://github.com/lif4635/harurun-s-library/tree/0a575c66474d492b22272fa171d8552ae6e33831) と変更後を WSL2、Ryzen 7 3700X、PyPy 7.3.16（Python 3.10.14）で比較した。各実装を `ModuleType` に読み込み、同一入力で新旧各5回、毎回別のプロセスで順序を交互にして直列実行した。時間は JIT 込みの中央値で、起動・入力生成・検算を除く。RSS は準備を含めた5回の最大。ほかのアプリの負荷は固定していない。

| 入力 | 頂点数 | 色数 ms 旧 / 新 | RSS MiB 旧 / 新 | 復元 ms 旧 / 新 | RSS MiB 旧 / 新 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `random` | 20 | 0.615 / 0.658 | 73.57 / 73.47 | 0.450 / 0.445 | 73.63 / 73.50 |
| `dense` | 20 | 0.291 / 0.245 | 73.56 / 73.68 | 0.293 / 0.272 | 73.64 / 73.59 |
| `blocks` | 20 | 0.243 / 0.242 | 73.50 / 73.68 | 0.340 / 0.307 | 73.50 / 73.55 |
| `join` | 20 | 0.358 / 0.266 | 73.58 / 73.63 | 0.299 / 0.397 | 73.63 / 73.63 |
| `small` | 8 | 37.737 / 37.023 | 75.76 / 75.62 | 57.735 / 38.951 | 75.74 / 75.56 |
| `path` | 500 | 29.647 / 1.734 | 73.86 / 73.69 | 31.446 / 2.468 | 73.89 / 73.63 |
| `triangles` | 301 | 18.958 / 5.660 | 73.77 / 73.80 | 15.857 / 4.549 | 73.75 / 73.79 |
| `petals` | 25 | 38.315 / 0.392 | 73.98 / 73.54 | 36.734 / 0.392 | 73.92 / 73.64 |
| `petals21` | 21 | 0.426 / 0.458 | 73.52 / 73.50 | 0.622 / 0.429 | 73.50 / 73.50 |
| `cycle` | 101 | 7.576 / 5.859 | 73.84 / 73.83 | 7.024 / 6.819 | 73.82 / 73.89 |

- `random` と `dense` は辺確率0.5と0.8の各1グラフ。`small` は辺確率0.5の異なる1,000グラフの合計。乱数の種は123101。
- `blocks` は4頂点の完全グラフ5個と5頂点の完全グラフ1個が順に1頂点ずつ共有する列。`join` は長さ5の閉路4個を互いに全結合したもの。ここまでの色数は頂点を次数順に独立集合へ割り振る別実装で検算した。
- `path` はパス（2色）、`triangles` は隣同士が1頂点を共有する三角形150個の鎖（3色）、`cycle` は奇数長の閉路（3色）。
- `petals` は長さ5の閉路3個が1頂点を共有し、そこから長さ2のパスで11頂点のグレッチュグラフの頂点に接続する。後者は4色必要で、残りはその色を再利用できる。`petals21` は閉路が2個の例。どちらも4色。

`chromatic_number(graph, exact=True)` と `minimum_vertex_coloring(graph)` を別々に測った。後者では全辺と色番号の範囲を検査し、色数を検算した。記録の出力ハッシュは色番号の任意性を除くため、どちらも色数の列に対して計算している。

パスと三角形の鎖では分割によって探索範囲が小さくなる。`petals` では旧版が閉路の色を何度も選び直すのを避けられた。同じ構成でも `petals21` の色数は約0.03ms、`random` の色数は約0.04ms、`join` の復元は約0.10ms遅かった。小さい差が再現するかは未確認。8頂点も毎回分割する試作は1,000回の復元で約45msから73msに延びたため不採用とした（予備測定1回）。

## 公式ケース

[Library Checker 3fa0e47](https://github.com/yosupo06/library-checker-problems/tree/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/graph/chromatic_number) の[28ケース](https://github.com/lif4635/harurun-s-library/blob/2d814f0442db9886fabeb985023ffa5f5c5224e4/verify/library_checker/results/chromatic_number.json)を単独提出コードでローカル検証した。所要時間が長かった3ケースを[各5回再測定](https://github.com/lif4635/harurun-s-library/blob/2d814f0442db9886fabeb985023ffa5f5c5224e4/verify/library_checker/benchmarks/chromatic_number.json)し、全試行を公式チェッカーで確認した。起動・JIT・入出力込みの中央値は最大0.161秒、最大 RSS は68.2MiB。公式問題は色数のみを求める。オンライン提出と他の提出との比較は行っていない。

## 再実行

Linux の PyPy を使用し、`$OFFICIAL` に上記の公式問題リポジトリのルートを指定する。旧版の取得には Git の履歴が必要。 この比較の実装と測定スクリプトは [2d814f0](https://github.com/lif4635/harurun-s-library/tree/2d814f0442db9886fabeb985023ffa5f5c5224e4) を使う。

```sh
pypy3 -m pytest -q library_codex/verify/graph_enumeration/test_chromatic_number.py
pypy3 library_codex/benchmarks/compare_chromatic_number.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/chromatic-blocks-count.json
pypy3 library_codex/benchmarks/compare_chromatic_number.py --repeat 5 --restore --output verify/library_checker/benchmarks/comparisons/chromatic-blocks-restore.json
pypy3 library_codex/tools/check_library_checker.py test chromatic_number --official "$OFFICIAL"
pypy3 library_codex/benchmarks/official_benchmark.py chromatic_number --official "$OFFICIAL" --repeat 5 --slowest 3
```
