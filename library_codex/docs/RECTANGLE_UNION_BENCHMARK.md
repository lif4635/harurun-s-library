# 長方形の面積・周長と静的凸包の検証

[長方形の使用例](articles/spatial_structure/UnionRectangle.md) · [凸包の使用例](articles/geometry/ConvexHull.md) · [比較スクリプト](../benchmarks/compare_union_rectangle.py)

2026-12-31（日本時間）、Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。各入力は 10 万枚、乱数の種は 1231。実行順を交互に入れ替え、各回別プロセスで直列に 5 回ずつ測った。時間は関数呼出し 1 回の中央値で JIT 込み、入力生成・起動・検算は除外。RSS は準備を含むプロセスの最大値。全試行で入力のハッシュ、結果の一致、入力が変わらないことを検査した。

## 面積

基準は `a895355d79394a780128c631374b96c0d2379d09` の `union_rectangle_area`。採用版は周長と同じ走査処理を使うが、面積だけなら走査は一方向で済む。圧縮後の区間が一葉なら、同じ祖先を二重に更新しない。ランダム以外の 4 条件は面積の式でも照合した。[生データとソースのハッシュ](../../verify/library_checker/benchmarks/comparisons/union-rectangle.json)。

| 入力 | 基準 (ms) | 採用版 (ms) | 最大 RSS (MiB) 基準 / 採用版 |
| --- | ---: | ---: | ---: |
| 互いに離れた長方形 | 381.5 | 379.3 | 165.1 / 164.3 |
| 正方形を斜めにずらして重ねる | 355.4 | 374.4 | 159.9 / 160.4 |
| 左右端が共通 | 214.3 | 193.0 | 139.5 / 144.8 |
| 座標の種類が少ない | 125.5 | 95.1 | 107.2 / 109.7 |
| ランダム | 458.8 | 423.6 | 170.4 / 168.6 |

座標の種類が少ない場合は約 24% 短縮した。正方形をずらして重ねた場合は約 5% 遅く、左右端が共通のときは最大 RSS が約 5 MiB 増えた。ランダムは同じ入力の予備測定で 475 → 490 ms と逆転したため、一般に速くなったとは判断できない。

左右の更新経路を常に比較して共通の祖先を一度しか更新しない案は、重なりが多い入力で分岐が増え、予備測定で約 35% 遅くなった。片方の軸が共通のときに区間のタプルを再ソートする案も、同じ左右端の入力で既存の面積計算より遅く、採用しなかった。

## 周長

全長方形の左右端または上下端が共通なら、もう一方の軸に射影した区間の合併を求める。合併後の長さの合計を $$L$$、連結成分数を $$K$$、共通の幅を $$W$$ とすると周長は $$2(L+KW)$$。端で接する区間は同じ成分にする。

旧版には周長の操作がないため、基準は採用版の共通幅の分岐だけを外し、縦横に一回ずつ走査する実装とした。どの入力も期待値を式で別に計算した。[生データとソースのハッシュ](../../verify/library_checker/benchmarks/comparisons/rectangle-perimeter.json)。

| 入力 | 基準 (ms) | 採用版 (ms) | 最大 RSS (MiB) 基準 / 採用版 |
| --- | ---: | ---: | ---: |
| 左右端が共通で重なる | 479.9 | 259.7 | 154.3 / 144.9 |
| 左右端が共通で離れる | 381.3 | 213.4 | 152.1 / 144.4 |
| 上下端が共通で隣り合う | 228.1 | 140.7 | 136.8 / 119.4 |

専用処理でこの 3 条件の中央値は 38～46% 短縮した。共通幅がない一般の入力ではこの分岐は使わない。

## 正しさと公式ケース

- [長方形](../verify/spatial_structure/test_union_rectangle.py)：面積は 20,000 組で占有マス数、周長は 3,000 組で隣が空いている単位辺の数と照合。穴、重複、同時に始まる辺と終わる辺、無効な長方形、座標軸の交換、大きな整数も検査した。
- [静的凸包](../verify/geometry/test_convex_hull.py)：各点対を通る直線の片側に全点があるかを調べる方法と、辺上の点を残す・残さない両方を照合した。
- Library Checker `3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8` の公式チェッカーで[面積 22 件](../../verify/library_checker/results/area_of_union_of_rectangles.json)と[凸包 27 件](../../verify/library_checker/results/static_convex_hull.json)がローカル通過。周長は面積問題の判定対象外。オンライン提出は行っていない。

各問で時間がかかった 3 ケースを選び、起動・JIT・入出力込みで 5 回ずつ再計測した。[面積の全測定値](../../verify/library_checker/benchmarks/area_of_union_of_rectangles.json)・[凸包の全測定値](../../verify/library_checker/benchmarks/static_convex_hull.json)。過去の記録とは選ばれたケースや負荷が異なるため、速度差の判定には使わない。

| 問題 | ケース | 中央値 (秒) | 最大 (秒) | 最大 RSS (MiB) |
| --- | --- | ---: | ---: | ---: |
| 凸包 | max_ans_00 | 2.430 | 3.037 | 196.4 |
| 凸包 | max_random_04 | 2.133 | 2.141 | 153.8 |
| 凸包 | max_random_03 | 2.016 | 2.177 | 154.1 |
| 面積 | max_random_03 | 3.396 | 3.699 | 414.1 |
| 面積 | max_random_01 | 3.374 | 3.591 | 410.3 |
| 面積 | edge_bound_02 | 3.175 | 3.604 | 411.9 |

## 再実行

Linux の PyPy でリポジトリのルートから実行する。`$OFFICIAL` は上記の版をチェックアウトした library-checker-problems のルート。

```sh
pypy3 -m pytest -q library_codex/verify/geometry/test_convex_hull.py library_codex/verify/geometry/test_geometry.py library_codex/verify/spatial_structure/test_union_rectangle.py
pypy3 library_codex/benchmarks/compare_union_rectangle.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/union-rectangle.json
pypy3 library_codex/benchmarks/compare_union_rectangle.py --perimeter --repeat 5 --output verify/library_checker/benchmarks/comparisons/rectangle-perimeter.json
pypy3 library_codex/tools/check_library_checker.py test static_convex_hull area_of_union_of_rectangles --official "$OFFICIAL"
pypy3 library_codex/benchmarks/official_benchmark.py static_convex_hull area_of_union_of_rectangles --official "$OFFICIAL" --repeat 5 --slowest 3
```
