# Union-Findの成分列挙

## 変更

`UnionFind.groups()`は以前、N個の空listを作り、代表元の位置だけに要素を追加してから空listを取り除いていた。現在は代表元から出力位置への整数配列を作り、内側のlistを成分数ぶんだけ確保する。外側のlistを最後に作り直す処理も省いた。

代表元の昇順、成分内の要素番号の昇順、返したlistの独立性は維持する。`find`・`merge`は変更せず、常駐する属性も増やしていない。列挙中は併合がなく、全要素の経路圧縮にかかる合計時間はO(N)。追加空間もO(N)。

[ACLのdsu](https://github.com/atcoder/ac-library/blob/master/atcoder/dsu.hpp)の代表元別に格納する成分列挙と、同じリポジトリの`library/UnionFind/UnionFind.py`を比較資料として確認した。ACLの[ライセンスはCC0](https://github.com/atcoder/ac-library/blob/master/LICENSE)。外部コードの移植ではなく、既存Python実装の一時領域を変更した。ACL・上位提出との速度比較やオンライン提出は行っていない。

## 条件と結果

2026-12-10、WSL、AMD Ryzen 7 3700X、PyPy 7.3.19 / Python 3.11.11。旧版は`693bfebd7c9edc024736dbe061e2e2cda45309ad`。3実装を同じ入力で、順序を固定seedで入れ替えて逐次5回ずつ測定した。各回は別processで、いずれもModuleTypeの名前空間にsourceを読み込む。

通常ケースは262144頂点、1測定につき列挙5回。毎回同じ親配列のコピーから開始する。小規模ケースだけ32頂点・2000回。表の時間はこれらの合計で、親配列のコピー、JIT、返り値の解放を含む。構築・起動・source読込・hash計算は含まない。RSSはworker全体で、入力作成などの領域も含む。

| 入力 | 旧版 秒 | 採用版 秒 | 速度比 | 旧版 RSS MiB | 採用版 RSS MiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| 全頂点が独立 | 0.2413 | 0.2229 | 1.08 | 168.4 | 135.5 |
| 2頂点ずつの成分 | 0.2328 | 0.1764 | 1.32 | 147.8 | 140.8 |
| 64頂点ずつの成分 | 0.1517 | 0.0971 | 1.56 | 117.8 | 104.2 |
| 全体が1成分・圧縮済み | 0.1932 | 0.1371 | 1.41 | 123.1 | 107.8 |
| 全体が1成分・平衡に併合 | 0.1737 | 0.1503 | 1.16 | 123.2 | 108.7 |
| 頂点をshuffleした64頂点成分 | 0.5424 | 0.3835 | 1.41 | 114.7 | 112.9 |
| 32頂点・8頂点ずつの成分 | 0.0224 | 0.0181 | 1.24 | 80.9 | 80.9 |

表は5回の中央値。全入力の出力hashが3実装で一致した。小規模ケースのRSSは採用版が20KiB多く、メモリ削減があるとは扱わない。全頂点が独立した場合の時間差も小さい。成分列挙の測定であり、併合やグラフアルゴリズム全体の高速化率ではない。

## 不採用案

非代表元の位置だけ共通の空listを参照する案も測った。コードの変更量は少ないが、最終比較では全ケースで採用版より遅かった。全頂点が独立する場合は0.2546秒で、旧版より約5%遅い。一方、2頂点成分では採用版よりRSSが約1.9MiB少なかった。比較scriptの`shared`に残し、生データから不利な条件も確認できる。

## 再実行

```sh
pypy3 library_codex/benchmarks/compare_union_find_groups.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/union-find-groups.json
PYTHONPATH=../../outputs/check-deps pypy3 -m pytest -q library_codex/verify/union_find
```

[生データ](../../verify/library_checker/benchmarks/comparisons/union-find-groups.json)に全105回の時間・RSS、実行順序、実行環境、command、source・入力・出力・測定scriptのhashを保存した。`wallSeconds`は起動とGit読込も含むため、実装の速度比較には使わない。

`verify/union_find/test_union_find.py`は単純なラベル配列とのrandomized照合、空・singleton・平衡木、代表元順、返り値の変更後の再問い合わせを検査する。単独bundleの隔離process実行と、Codon 0.19.3での元実装との出力比較も専用テストに含める。
