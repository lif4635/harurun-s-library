# 区間に現れる値の種類数

[一括版](articles/range_query/OfflineRangeDistinct.md)・[逐次版](articles/range_query/StaticRangeDistinct.md)・[方式の比較](REFERENCE_EXPANSION.md)・[測定コード](../benchmarks/compare_range_distinct.py)

配列が固定で全区間が先に分かっている場合に限り、`range_distinct(values, queries)` を使える。次の区間が直前の答えで決まるなら、従来の `StaticRangeDistinct` を使う。

## Library Checker の提出用コード

[Static Range Count Distinct](https://judge.yosupo.jp/problem/static_range_count_distinct) の入力で、[旧解答](https://github.com/lif4635/harurun-s-library/blob/d01e2ef2da68e004be9c1f5eda8a19b3e8f5326b/verify/library_checker/solutions/static_range_count_distinct.py) と [一括版](../../verify/library_checker/solutions/static_range_count_distinct.py) を各 3 回、順番を入れ替えて実行。起動、入出力、JIT を含む秒数の中央値と、3 回中の最大 RSS。すべて公式 checker で検査した。[全試行](../../verify/library_checker/benchmarks/comparisons/range-distinct-official.json)

| 入力 | N | Q | 逐次版（秒） | 一括版（秒） | 逐次版（MiB） | 一括版（MiB） |
|---|---:|---:|---:|---:|---:|---:|
| random_05 | 500000 | 500000 | 6.810 | 1.082 | 773.3 | 131.9 |
| small_n_02 | 2 | 500000 | 0.257 | 0.250 | 74.3 | 91.7 |

- 旧版の random_05 は以前の検証で 4.588 秒。今回の計測では 3 回とも制限の 5 秒を超えた。上の比較の打ち切りは 30 秒であり、旧版が今回の環境で制限内に通ったという意味ではない。
- 一括版は全問い合わせを保持する。列が短く問い合わせが多いと、永続木を作っても入力順に 1 件ずつ処理できる旧版の方が省メモリになる。
- 一括版は別途、[公式 11 ケース](../../verify/library_checker/results/static_range_count_distinct.json)を 5 秒制限で通過した。そのとき遅かった 3 ケースの[各 5 回の再測定](../../verify/library_checker/benchmarks/static_range_count_distinct.json)で最大の中央値は 1.133 秒。オンライン提出、他の提出との速度比較、メモリ制限の強制はしていない。

## 一括処理の内訳

[入力・出力のハッシュ、ソース、全測定値](../../verify/library_checker/benchmarks/comparisons/range-distinct.json)。構築から答えのリストを作るまでを測定し、起動・入力の生成・検算は除いた。各方式の順を入れ替え、各 5 回の中央値。RSS は処理系と生成済みの入力も含む。

| 条件 | 逐次版 ms | 圧縮なし ms | 採用版 ms | 逐次版 KiB | 圧縮なし KiB | 採用版 KiB |
|---|---:|---:|---:|---:|---:|---:|
| random | 936.437 | 99.210 | 100.113 | 191568 | 94828 | 94636 |
| binary | 1049.145 | 60.232 | 68.067 | 229908 | 94708 | 94892 |
| unique | 601.383 | 60.410 | 88.504 | 172200 | 94988 | 95012 |
| prefix | 728.378 | 53.005 | 47.624 | 189224 | 93960 | 94028 |
| few_left | 827.431 | 97.299 | 96.075 | 189836 | 94612 | 94676 |
| short | 854.562 | 101.544 | 110.666 | 192636 | 94112 | 94148 |
| sparse | 758.391 | 33.150 | 0.250 | 185820 | 85252 | 75332 |
| tiny | 17.705 | 21.938 | 22.923 | 83004 | 92816 | 92036 |

- 逐次版は永続セグ木。圧縮なしは各添字に対応する Fenwick 木を使い、常に走査する。一括版は空でない区間の左端だけを境界とし、区間の長さの合計が対象範囲の幅に $$2Q$$ を加えた値以下なら、各区間を直接数える。
- seed 122818。基本は 10 万要素・10 万区間。random は値を 0～99999、両端を 0～100000 から独立に選び、小さい順に並べた半開区間。binary は値が 0 か 1、unique は順列、tiny は列長と値の種類の上限を 2 とした。
- prefix は左端 0 で右端を 10 万から 1 まで減らす。few_left は左端を 0～7、右端を 8～10 万から選ぶ。short は長さ 8、sparse は長さ 32 の区間を 64 件だけ選ぶ。
- prefix と sparse は左端の圧縮や直接集計が効いた。特に sparse は区間の長さの合計が 2048 で済む。一方 unique は重複の記録が不要なため、左端の圧縮を省いた方が速い。tiny では一括処理の準備だけで逐次版より遅くなる。圧縮なしを別 API にはしていない。

## 再実行

2026-12-28（日本時間）、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。すべて新規プロセスで直列測定。公式問題の版は 1814c4e。リポジトリ直下で実行する。

```sh
pypy3 library_codex/benchmarks/compare_range_distinct.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/range-distinct.json
pypy3 library_codex/tools/check_library_checker.py test static_range_count_distinct --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py static_range_count_distinct --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```

公式入力の新旧比較では、`online.py` に d01e2ef の提出用コードを、`snapshot.json` に比較結果 JSON の `snapshot` オブジェクトを用意する。対象は自分の 2 実装だけなので外部の提出一覧は空。

```sh
pypy3 library_codex/benchmarks/official_comparison.py --snapshot snapshot.json --problem /home/harurun/.cache/harurun-library-checker/problems/data_structure/static_range_count_distinct --cases random_05 small_n_02 --repeat 3 --variant online=online.py --variant batch=verify/library_checker/solutions/static_range_count_distinct.py --output verify/library_checker/benchmarks/comparisons/range-distinct-official.json
```
