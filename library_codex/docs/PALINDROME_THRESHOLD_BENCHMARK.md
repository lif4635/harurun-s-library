# 両端回文木の総出現回数と固定配列のしきい値探索

2026-12-17、WSL2、Ryzen 7 3700X、PyPy 7.3.16（Python 3.10.14）。比較元は `71e6478cd035ff7a14a520cfdc7f1667bcf4e983`。同じ入力を別プロセスで逐次実行し、各回で順序をシャッフルした。表は時間とピークRSSの中央値。入力生成・読込と検算は時間外、JITと結果の格納は時間内。RSSは入力とJITを含む。参照した[qandoriの版](REFERENCE_EXPANSION.md)は仕様と計算方法の参考で、C++との速度比較ではない。

## 両端回文木

[使い方](articles/string/DequePalindromicTree.md) · [採用版の56試行](../../verify/library_checker/benchmarks/comparisons/deque-palindromes-refs.json) · [初案の40試行](../../verify/library_checker/benchmarks/comparisons/deque-palindromes.json)

各条件・各版7回。先頭と末尾をランダムに選ぶ。上3行は15万操作それぞれの直後に従来の `query()` を呼び、3項目の重み付き和と最終列を照合した。最後の行は12,000操作で、総数を更新ごとに全件照合した。

| 入力・処理 | 比較元 | 比較元 ms | 採用版 ms | ピークRSS KiB 比較元 / 採用版 |
| --- | --- | ---: | ---: | ---: |
| 単一文字の追加 | 旧版 | 170.57 | 198.32 | 145,340 / 140,268 |
| 4種の文字をランダムに追加 | 旧版 | 275.10 | 270.17 | 102,264 / 103,292 |
| 2種、長さ4096到達後は削除・追加を交互に実行 | 旧版 | 307.52 | 307.31 | 81,448 / 83,964 |
| 2種、長さ512到達後は削除・追加を交互に実行 | dequeとManacherで毎回再計算 | 345.90 | 137.96 | 79,528 / 78,196 |

総数の比較元はdequeをlistにして奇数長・偶数長の回文半径の和を求める。採用版は追加・削除の時点で回文のリンクの深さを加減する。全列を集計し直す必要がなく、この条件で約2.5倍速かった。

従来操作には負担もある。深さの配列を単純に追加した初案は、長さ4096の混在で旧版257.78 msに対し312.19 ms（各5回）。採用版はノードの生存判定に必要な2種類の参照数を合算し、配列の本数を従来と同じにした。単一文字では旧版より約16%遅かった。測定間で旧版自体の時間にも振れがあり、別実験間の差を配列統合だけの効果とはしない。

[公式ケース](../../verify/library_checker/results/palindromes_in_deque.json)は24件を手元で通過。[遅い3ケースの各5回](../../verify/library_checker/benchmarks/palindromes_in_deque.json)は起動と入出力込みで最大中央値1.136秒。公式問題は従来の3項目を検査する。総出現回数は上記とは別に短い操作列の全列挙、単純解、長い反復列でも検証した。オンライン提出なし。

以前の別環境・別時点での数値とは直接比較せず、同じ3入力で新旧の提出用コードを交互に各5回実行した。30回すべて公式checkerを通過し、各入力で出力のハッシュが一致した。中央値の差は約−4%から+1%の範囲で、常に高速化するわけではない。

| 公式入力 | 旧版 秒 | 採用版 秒 | ピークRSS KiB 旧 / 新 |
| --- | ---: | ---: | ---: |
| [small_all_00](../../verify/library_checker/benchmarks/comparisons/deque-palindromes-small_all_00.json) | 0.975 | 0.955 | 109208 / 109208 |
| [short_period_06](../../verify/library_checker/benchmarks/comparisons/deque-palindromes-short_period_06.json) | 1.060 | 1.017 | 290348 / 286208 |
| [binary_00](../../verify/library_checker/benchmarks/comparisons/deque-palindromes-binary_00.json) | 0.402 | 0.405 | 133432 / 134572 |

## 固定配列のしきい値探索

[使い方](articles/range_query/StaticThresholdSearch.md) · [全100試行](../../verify/library_checker/benchmarks/comparisons/static-threshold.json)

20ビットの非負乱数20万個。ランダムな開始位置から右・左を交互に25万回検索。各条件・各版5回。SegTreeは最大値または最小値と `max_right`・`min_left` を組み合わせ、判定関数を各検索で渡す。左向きの失敗値もNに揃え全回答のハッシュを照合した。

| 条件 | 構築 ms SegTree / 幅16 | 検索 ms SegTree / 幅16 | ピークRSS KiB SegTree / 幅16 |
| --- | ---: | ---: | ---: |
| 一様なしきい値以上 | 7.61 / 9.66 | 182.71 / 142.47 | 100,456 / 99,484 |
| 上位256値のいずれか以上 | 8.37 / 8.32 | 256.07 / 181.40 | 98,632 / 99,968 |
| 全要素がしきい値未満 | 7.78 / 8.43 | 178.88 / 19.25 | 99,912 / 97,580 |
| 1から256までのしきい値未満 | 8.28 / 9.02 | 252.65 / 180.39 | 98,732 / 99,852 |

幅8・16・32・64の順に、上位256値の検索は190・181・192・199 ms、未満検索は167・180・174・199 ms。通常の一様入力では幅64が最速の135 msだったが、該当位置が遠い条件と構築負担を考え幅16を選んだ。全件不在の条件は木の根だけで棄却できる特殊例。SegTree側も全体の最大値で先に棄却すれば差は縮む。構築が遅い条件や、ピークRSSがやや増える条件もあった。更新可能な木の置換には使えない。

## 再実行

リポジトリ直下で実行。各JSONにソースとハッシュ、入力・出力ハッシュ、実行順序、時間・RSSの全試行を収録。測定対象を後から固定する場合はこの実装を含むコミットを `--revision` に渡す。

```sh
pypy3 library_codex/benchmarks/compare_deque_palindromes.py --repeat 7 --output /tmp/deque-palindromes-refs.json
pypy3 library_codex/benchmarks/compare_static_threshold.py --repeat 5 --output /tmp/static-threshold.json
pypy3 -m pytest -q library_codex/verify/string/test_deque_palindromic_tree.py library_codex/verify/range_query/test_static_threshold_search.py
pypy3 library_codex/tools/check_library_checker.py test palindromes_in_deque --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py palindromes_in_deque --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
pypy3 library_codex/benchmarks/compare_official_versions.py palindromes_in_deque --official /home/harurun/.cache/harurun-library-checker/problems --base 71e6478cd035ff7a14a520cfdc7f1667bcf4e983 --case small_all_00 --repeat 5 --output /tmp/deque-palindromes-small_all_00.json
pypy3 library_codex/benchmarks/compare_official_versions.py palindromes_in_deque --official /home/harurun/.cache/harurun-library-checker/problems --base 71e6478cd035ff7a14a520cfdc7f1667bcf4e983 --case short_period_06 --repeat 5 --output /tmp/deque-palindromes-short_period_06.json
pypy3 library_codex/benchmarks/compare_official_versions.py palindromes_in_deque --official /home/harurun/.cache/harurun-library-checker/problems --base 71e6478cd035ff7a14a520cfdc7f1667bcf4e983 --case binary_00 --repeat 5 --output /tmp/deque-palindromes-binary_00.json
```
