# 一次式加算後の最小値と最小位置

[実装](../segment_tree/RangeLinearAddRangeMin.py) · [利用例](articles/segment_tree/RangeLinearAddRangeMin.md) · [専用テスト](../verify/segment_tree/test_range_linear_add_range_min.py)

## 測定条件

2027-01-02（日本時間）。Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。[旧版 c32495a](https://github.com/lif4635/harurun-s-library/tree/c32495a4195d9b17e3e840c38ba33792bddf0f68) と変更後の実装を同じ入力で交互に各5回、毎回新しいプロセスで直列実行した。時間は中央値、RSS は5回の最大。ほかのアプリの負荷は固定していない。比較表の入力名から各試行の結果とハッシュを確認できる。

[前回](COLORING_AND_ARGMIN_BENCHMARK.md)の最小位置を追加した版を今回の基準にした。`mixed` の入力と旧版のソースは、前回の入力と当時の新版のハッシュにそれぞれ一致する。前回の約7%の差が最小位置の追加だけによるものかは未確定。

## 変更点

- `query` と `argmin` は、左右の境界を含む最小の節点までの遅延係数を一度だけ集計する。接線の低い側の端点が問い合わせ区間にあれば反対側に降りない。同じ高さなら左を優先する。両方の子を調べるときは右を保留して左から順に調べる。
- `add` の接線探索は、一度に左右のどちらか一方だけが移動する。動かなかった側の座標を再利用し、向きの判定に使った外積を次の分岐にも使う。
- 最悪計算量は更新・照会とも $$O(\log^2 N)$$ のまま。両方の子に分岐するのは区間の境界を含む節点に限られ、探索中の保留は $$O(\log N)$$ 個。木に保持する配列は変更しない。

## 関数の比較

[比較コード](../benchmarks/compare_range_argmin.py) は長さ32,768、乱数の種10127。新旧を同じ方法で別々の `ModuleType` に読み込む。各問い合わせを、配列に直接加算して最小値と最初の位置を求める単純解と照合した。照会は各問い合わせ列の合計時間、全体は構築・更新・照会を含む時間。どちらも JIT 込みで、起動・入力生成・検算は除外した。RSS は準備を含む。

- `mixed`: 加算1回と照会4回を1,000組。最初の250組は同じ値を2個ずつ並べた列に対する偶数境界の一様加算。以降は任意の区間で正負の傾きを使う。
- `many`: 各組の照会を64回に増やし、計64,000回照会する。
- `updates`: 加算1回と照会1回を12,000組。
- `short`: 長さの上限が順に1、2、4、8の区間を照会する。
- `aligned`: 長さ32、1,024、16,384、32,768で木の節点と一致する区間を照会する。
- `alternating`: 全要素0から始め、全体への加算で列の傾きを1と−1に交互に切り替える。

| 入力 | 操作 | 照会 ms 旧 / 新 | 全体 ms 旧 / 新 | 最大 RSS MiB 旧 / 新 |
| --- | --- | ---: | ---: | ---: |
| [mixed](../../verify/library_checker/benchmarks/comparisons/range-linear-mixed.json) | `query` | 70.5 / 52.9 | 249.4 / 227.0 | 84.2 / 84.3 |
| [mixed](../../verify/library_checker/benchmarks/comparisons/range-linear-mixed.json) | `argmin` | 72.8 / 50.0 | 266.2 / 225.1 | 86.7 / 84.3 |
| [many](../../verify/library_checker/benchmarks/comparisons/range-linear-many.json) | `query` | 300.5 / 126.2 | 486.2 / 304.4 | 90.6 / 90.0 |
| [many](../../verify/library_checker/benchmarks/comparisons/range-linear-many.json) | `argmin` | 331.3 / 120.6 | 520.4 / 292.7 | 91.4 / 90.3 |
| [updates](../../verify/library_checker/benchmarks/comparisons/range-linear-updates.json) | `query` | 172.1 / 89.8 | 908.7 / 636.3 | 91.0 / 89.3 |
| [updates](../../verify/library_checker/benchmarks/comparisons/range-linear-updates.json) | `argmin` | 173.2 / 87.3 | 855.9 / 622.6 | 92.6 / 89.1 |
| [short](../../verify/library_checker/benchmarks/comparisons/range-linear-short.json) | `query` | 47.8 / 37.6 | 218.7 / 217.2 | 83.5 / 84.1 |
| [short](../../verify/library_checker/benchmarks/comparisons/range-linear-short.json) | `argmin` | 61.9 / 39.0 | 272.4 / 227.8 | 83.8 / 84.1 |
| [aligned](../../verify/library_checker/benchmarks/comparisons/range-linear-aligned.json) | `query` | 28.6 / 31.6 | 244.7 / 251.2 | 83.5 / 85.0 |
| [aligned](../../verify/library_checker/benchmarks/comparisons/range-linear-aligned.json) | `argmin` | 27.6 / 27.2 | 228.8 / 207.2 | 82.9 / 84.5 |
| [alternating](../../verify/library_checker/benchmarks/comparisons/range-linear-alternating.json) | `query` | 58.6 / 25.1 | 86.1 / 50.9 | 80.8 / 80.7 |
| [alternating](../../verify/library_checker/benchmarks/comparisons/range-linear-alternating.json) | `argmin` | 62.7 / 25.6 | 93.9 / 53.7 | 80.6 / 80.7 |

通常の混在入力では値の取得が約25%、位置の取得が約31%短縮した。一方、1節点だけで済む `aligned` の値の照会では約3ms遅くなり、最大 RSS も約1.5MiB増えた。`short` の値の取得は全体では1%未満の差で、改善とは断定しない。

試作では、両端を根からたどって全兄弟区間を個別に評価する方法も調べた。区間外の枝は除けても反対側の探索を省けず、混在入力で照会が遅くなったため採用しなかった。加算の符号と端点の位置から接線の更新自体を省く案も、追加の効果を切り分けられず見送った。

## 公式入力での比較

[Library Checker 3fa0e47](https://github.com/yosupo06/library-checker-problems/tree/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/data_structure/range_linear_add_range_min) の[29ケース](../../verify/library_checker/results/range_linear_add_range_min.json)を単独提出コードでローカル検証した。遅かった3ケースを各5回[再測定](../../verify/library_checker/benchmarks/range_linear_add_range_min.json)し、最大の中央値は3.534秒だった。

さらに更新と照会の比率が異なる2件、傾きが毎回反転する1件で、[新旧の単独コードを交互に比較](../benchmarks/compare_official_versions.py)した。時間はプロセス起動・入出力・JIT 込み。全試行を公式チェッカーで検算した。この問題で必要なのは値だけで、位置は専用テストと上記の単純解で検査した。オンライン提出やほかの提出との比較はしていない。

| 公式入力 | 秒 旧 / 新 | 最大 RSS MiB 旧 / 新 |
| --- | ---: | ---: |
| [`almost_t1_00`](../../verify/library_checker/benchmarks/comparisons/range-linear-almost_t1_00.json) | 0.950 / 0.485 | 91.1 / 89.5 |
| [`almost_t0_00`](../../verify/library_checker/benchmarks/comparisons/range-linear-almost_t0_00.json) | 5.046 / 3.978 | 88.2 / 88.5 |
| [`kinetic_segtree_killer_00`](../../verify/library_checker/benchmarks/comparisons/range-linear-kinetic_segtree_killer_00.json) | 3.146 / 1.885 | 89.3 / 88.1 |

## 再実行

Linux の PyPy を使用し、`$OFFICIAL` に上記の公式問題リポジトリのルートを指定する。旧版と比較するには Git の履歴も必要。

```sh
base=c32495a4195d9b17e3e840c38ba33792bddf0f68
out=verify/library_checker/benchmarks/comparisons
pypy3 -m pytest -q library_codex/verify/segment_tree/test_range_linear_add_range_min.py
for shape in mixed many updates short aligned alternating
do
  pypy3 library_codex/benchmarks/compare_range_argmin.py --baseline "$base" --shape "$shape" --repeat 5 --output "$out/range-linear-$shape.json"
done
pypy3 library_codex/tools/check_library_checker.py test range_linear_add_range_min --official "$OFFICIAL"
pypy3 library_codex/benchmarks/official_benchmark.py range_linear_add_range_min --official "$OFFICIAL" --slowest 3 --repeat 5
for name in almost_t1_00 almost_t0_00 kinetic_segtree_killer_00
do
  pypy3 library_codex/benchmarks/compare_official_versions.py range_linear_add_range_min --base "$base" --official "$OFFICIAL" --case "$name" --repeat 5 --output "$out/range-linear-$name.json"
done
```
