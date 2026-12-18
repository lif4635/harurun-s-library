# FastSet の初期化

[使い方](articles/ordered_set/FastSet.md)・[実装の比較](REFERENCE_EXPANSION.md)・[測定スクリプト](../benchmarks/compare_fast_set_build.py)・[全試行と比較したソース](../../verify/library_checker/benchmarks/comparisons/fast-set-build.json)

全登録は `FastSet(N, range(N))`、0/1列は `FastSet.from_bits(bits)` を使う。任意の番号列は従来どおり `FastSet(N, values)` でよい。

## 構築時間とピークメモリ

範囲は100万。各5回の中央値。時間はミリ秒、短縮率は%、ピークRSSはMiB。常時変換は0/1列を密度にかかわらず64桁ずつ整数に変換した場合の時間。

| 入力 | 旧時間 | 新時間 | 短縮率 | 旧RSS | 新RSS | 常時変換 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| full | 20.257 | 0.066 | 99.675 | 74.590 | 72.879 | — |
| list | 123.903 | 49.493 | 60.055 | 93.191 | 93.000 | — |
| duplicates | 5.512 | 6.937 | -25.853 | 92.703 | 92.746 | — |
| sparse | 0.670 | 0.670 | 0.001 | 72.754 | 72.848 | — |
| bits_empty | 2.872 | 0.440 | 84.685 | 74.754 | 74.621 | 8.107 |
| bits_full | 38.585 | 0.518 | 98.658 | 75.621 | 74.695 | 19.083 |
| bits_sparse | 13.807 | 10.241 | 25.827 | 76.754 | 76.824 | 12.979 |
| bits_random | 54.370 | 16.622 | 69.428 | 76.949 | 76.965 | — |
| bits_str | 53.027 | 21.389 | 59.663 | 77.012 | 76.770 | — |
| mixed | 164.036 | 135.003 | 17.699 | 82.555 | 81.992 | — |

- fullは全番号、listは乱数100万個、duplicatesは32種類に限定した乱数100万個、sparseは乱数512個。
- bits_emptyとbits_fullは全桁が0と全桁が1。bits_sparseは1の確率が1/128、bits_randomは1/2。bits_strはbits_randomと同じ内容の文字列。他はbytes。旧版は1の位置を列挙する生成器を渡す。
- mixedはbits_randomと同じ初期状態に、追加・削除・以上の最小値・以下の最大値を順に計20万回。時間に操作を含むのはこの行だけ。
- 32種類の重複では旧版が速い。全語を数え直すコストがあり、既にある要素へのaddは元々安い。512個の疎な列は従来と同じ追加でほぼ同等。メモリが減らない場合もあり、時短を主な採用理由とした。
- 全登録は各層の末尾だけ余分なビットを落とす。0/1列は全桁を検証し、1が全体の1/64以下なら位置を探して追加する。1/64は64桁に1個の目安で、最適な境界の探索はしていない。通常の初期化でも、削除のない構築中は上の層に伝える処理が各語で高々1回なので、全体でO(1+N/64+M)時間。Mは渡した整数の個数。

2026-12-18、WSL2 Ubuntu、Ryzen 7 3700X、PyPy 7.3.16（Python 3.10.14）。旧版は `a9755634385b193264255abfe6e4c9de2fcb2424`。入力と順番のシード121818。各試行は新規プロセスで直列に実行。呼び出し中のJITは含み、起動・入力準備・ハッシュ検査は時間外。RSSは準備と処理系も含む。全115試行について、同じ条件の入力、最後の個数・全層・検索結果の累積値のハッシュを照合した。

## Library Checker の単独コード

[公式問題の版](https://github.com/yosupo06/library-checker-problems/tree/1814c4e5205517e368bb57a8d1127eb961cfeaae)を使いローカルで全件検証した。遅かった3ケースだけを各5回再測定。起動・JIT・入出力込み、全試行を公式checkerで照合した。

| 問題 | 全件検証 | 再測定の最大中央値 | 再測定の最大RSS | 反復記録 |
| --- | ---: | ---: | ---: | --- |
| predecessor_problem | [22/22](../../verify/library_checker/results/predecessor_problem.json) | 0.977秒 | 115.8 MiB | [15回](../../verify/library_checker/benchmarks/predecessor_problem.json) |
| point_set_range_sort_range_composite | [23/23](../../verify/library_checker/results/point_set_range_sort_range_composite.json) | 6.450秒 | 99.5 MiB | [15回](../../verify/library_checker/benchmarks/point_set_range_sort_range_composite.json) |

前者は入力のbytesから直接構築する。後者はSortableArrayが使う全番号の初期登録に適用される。区間ソートの処理自体は変更していない。別版のPyPyを用いた既存記録との直接比較や、ランキング上位との比較・オンライン提出は行っていない。

## 再実行

リポジトリ直下で、上記の旧コミットを読み出せる状態で実行する。公式ケースを使うコマンドには同じ版の問題一式の場所を渡す。別の環境で計測結果を残す場合は出力先を分ける。

```sh
pypy3 library_codex/benchmarks/compare_fast_set_build.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/fast-set-build.json
pypy3 -m pytest -q library_codex/verify/ordered_set/test_fast_set.py library_codex/verify/sequence_structure/test_sortable_array.py
pypy3 library_codex/tools/check_library_checker.py test predecessor_problem point_set_range_sort_range_composite --official /path/to/library-checker-problems --force
pypy3 library_codex/benchmarks/official_benchmark.py predecessor_problem point_set_range_sort_range_composite --official /path/to/library-checker-problems --repeat 5 --slowest 3
```
