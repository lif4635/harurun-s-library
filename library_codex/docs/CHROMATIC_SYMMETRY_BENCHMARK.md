# 頂点彩色で入れ替えられる色の探索を省く

[実装](../graph_enumeration/ChromaticNumber.py) · [使い方](articles/graph_enumeration/ChromaticNumber.md) · [テスト](../verify/graph_enumeration/test_chromatic_number.py) · [比較コード](../benchmarks/compare_chromatic_number.py) · [色数の全試行](../../verify/library_checker/benchmarks/comparisons/chromatic-symmetry-count.json) · [復元の全試行](../../verify/library_checker/benchmarks/comparisons/chromatic-symmetry-restore.json)

## 省いてよい条件

頂点を一つ選び、色を一つ試して戻った時点で、その色を使えない残りの頂点集合を調べる。別の候補色も同じ集合でしか禁止されていなければ、選んだ頂点以降の二色を交換しても全辺の条件を満たす。既に塗った部分はそのままでよい。未使用色は最後に試すため、既存色で代用できる場合に未使用色の枝を省いても必要な色数は増えない。

既存の色別マスクを使い、仮置きの影響を戻した後でだけ比較する。色数を上限とする比較を一つの探索状態につき一度だけ行い、探索全体のビット集合演算数は引き続き $$O(M+N^2+NS)$$。$$N$$ は頂点数、$$M$$ は辺数、$$S$$ は試した部分彩色の総数。部分集合 DP に移った場合の時間と領域は別に必要。

次の省略はどちらも 8 頂点のグラフで 3 色を 4 色と誤る。テストでは単純解と照合する。

- `test_color_constraints_must_match_as_sets`：頂点 5 で色 1 が使えない残りの頂点は 1、色 2 では 0。個数だけでまとめると色 2 を試せない。
- `test_color_constraints_compared_after_undo`：頂点 2 に置いた色 1 を戻す前は、色 1 と 2 がともに頂点 3 と 7 で禁止される。戻すと色 1 の禁止はなくなる。

## 同一入力での比較

2027-01-02（日本時間）。[旧版 2d814f0](https://github.com/lif4635/harurun-s-library/tree/2d814f0442db9886fabeb985023ffa5f5c5224e4) と変更後を WSL2、Ryzen 7 3700X、PyPy 7.3.16（Python 3.10.14）で比較。各入力・操作で新旧の順を交互にし、毎回別プロセスで各 5 回、計 160 回を直列実行した。どちらも `ModuleType` に読み込み、起動・入力準備・検算を除いた JIT 込みの合計時間の中央値を示す。RSS は準備を含む最大値。他アプリの負荷は固定していない。

| 入力 | 頂点数 | 呼出数 | 色数 ms 旧 / 新 | RSS MiB 旧 / 新 | 復元 ms 旧 / 新 | RSS MiB 旧 / 新 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| twins | 20 | 1 | 55.160 / 0.284 | 81.71 / 73.43 | 22.725 / 0.277 | 73.65 / 73.38 |
| squares | 43 | 1 | 18.834 / 0.835 | 73.69 / 73.50 | 19.004 / 0.822 | 73.71 / 73.44 |
| mycielski | 23 | 1 | 10.265 / 11.369 | 73.68 / 73.71 | 9.526 / 10.452 | 73.77 / 73.70 |
| mixed | 20 | 300 | 37.980 / 39.119 | 75.56 / 75.58 | 41.982 / 38.032 | 75.56 / 75.62 |
| small | 8 | 1000 | 32.123 / 28.546 | 75.49 / 75.44 | 31.644 / 29.822 | 75.45 / 75.59 |
| dense | 20 | 1 | 0.246 / 0.276 | 73.50 / 73.41 | 0.238 / 0.264 | 73.38 / 73.44 |
| triangles | 301 | 1 | 3.568 / 3.425 | 73.59 / 73.53 | 3.829 / 3.623 | 73.84 / 73.59 |
| cycle | 101 | 1 | 4.972 / 5.094 | 73.61 / 73.59 | 4.833 / 5.112 | 73.59 / 73.64 |

- `twins` と `squares` は 4 頂点のクリークから 2 頂点を選び、前者では互いに非隣接な 9 頂点、後者では独立な 8 個の四角形の全頂点をこの 2 頂点に接続する。別に 5 頂点の閉路と両端が全周に隣接する辺を用意し、先ほど選んだ 2 頂点から辺の両端へ 1 本ずつつなぐ。閉路の 3 色と両端の 2 色は共有できないので 5 色必要。残りは 5 色以内で塗れる。
- `mycielski` は 5 頂点の閉路に Mycielski 構成を 2 回適用した 5 色のグラフ。各段で元の頂点と同じ隣接先を持つコピーを独立集合として加え、全コピーに隣接する頂点を新色で塗れる。逆にその頂点と同色の元頂点を各コピーの色に替えると、元のグラフを 1 色少なく塗れる。
- `mixed` は辺確率 0.3、0.5、0.8 を順に 100 周、`small` は 0.5、`dense` は 0.8。乱数の種は 123101。次数順に独立集合へ割り当てる別実装で検算した。
- `triangles` は隣同士が 1 頂点を共有する三角形 150 個の鎖、`cycle` は奇数長の閉路。いずれも 3 色。

色数は `chromatic_number(graph, exact=True)`、復元は `minimum_vertex_coloring(graph)`。復元では全辺、色番号の範囲、最小色数を検査した。入力の変更がないことを検査し、出力のハッシュは配色の任意性を除くため色数の列から取った。

全頂点を一度に `_search` へ渡し、打ち切りなしで `budget` を減らす回数を別に数えた。時間測定にはこの計数を含めていない。

- `twins` は 34,815 回から 22 回。公開 API で色数だけを求める場合、旧版は 4,096 回目で部分集合 DP に移る。新版は最初の 64 回以内に終了し、最大 RSS も約 8 MiB 減った。
- `squares` は 18,427 回から 45 回。部分集合 DP への切替がない 43 頂点でも差が出た。
- `mycielski` は 701 回から 654 回にしか減らず、色数・復元とも約 1 ms 遅かった。`mixed` の色数も約 3% 遅い。比較の負担があり、常に速くなるわけではない。

## 公式ケースと再実行

[Library Checker 3fa0e47](https://github.com/yosupo06/library-checker-problems/tree/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/graph/chromatic_number) の[全 28 ケース](../../verify/library_checker/results/chromatic_number.json)をローカルで検証した。所要時間の長かった [3 ケースを各 5 回](../../verify/library_checker/benchmarks/chromatic_number.json)再測定し、全試行で公式チェッカーに通った。起動・入出力込みの中央値は最大 0.058 秒、最大 RSS は 58.5 MiB。公式問題は色数のみで、オンライン提出・上位提出との比較はしていない。

Linux の PyPy と Git の履歴を使う。`$OFFICIAL` には上記リポジトリのルートを指定する。

```sh
pypy3 -m pytest -q library_codex/verify/graph_enumeration/test_chromatic_number.py
pypy3 library_codex/benchmarks/compare_chromatic_number.py --baseline 2d814f0442db9886fabeb985023ffa5f5c5224e4 --repeat 5 --cases twins squares mycielski mixed small dense triangles cycle --output verify/library_checker/benchmarks/comparisons/chromatic-symmetry-count.json
pypy3 library_codex/benchmarks/compare_chromatic_number.py --baseline 2d814f0442db9886fabeb985023ffa5f5c5224e4 --repeat 5 --cases twins squares mycielski mixed small dense triangles cycle --restore --output verify/library_checker/benchmarks/comparisons/chromatic-symmetry-restore.json
pypy3 library_codex/tools/check_library_checker.py test chromatic_number --official "$OFFICIAL"
pypy3 library_codex/benchmarks/official_benchmark.py chromatic_number --official "$OFFICIAL" --repeat 5 --slowest 3
```
