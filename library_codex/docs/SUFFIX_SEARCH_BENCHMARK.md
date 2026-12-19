# 接尾辞配列で出現位置の範囲を求める

[SuffixArray](articles/string/SuffixArray.md) の `search` を [c2308eb](https://github.com/lif4635/harurun-s-library/commit/c2308ebd8e18c9637dcc1b806227adce30d91a72) と比較した。引数と返り値は同じ。重なりを含む件数は両端の差で求められる。

## 測定値

2026-12-19、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。時間 ms / ピーク RSS KiB の各 5 回の中央値。計 125 試行。同じ入力に対する全回答のハッシュが一致した。

| 条件 | 旧版 | 採用版 | 採用版でスライス |
| --- | ---: | ---: | ---: |
| 3 文字、32,768 件 | 82.494 / 84740 | 78.511 / 85096 | — |
| 12 文字、末尾だけ不一致、32,768 件 | 98.552 / 85176 | 61.157 / 85208 | — |
| 16 文字、32,768 件 | 97.568 / 85368 | 62.087 / 85580 | — |
| 周期 4、1,024 文字、2,048 件 | 99.69 / 83776 | 43.566 / 84104 | — |
| 周期 4、末尾だけ不一致、1,024 文字、2,048 件 | 80.171 / 83772 | 47.374 / 83984 | — |
| 本文の 512 文字、8,192 件 | 88.771 / 83496 | 6.798 / 83256 | 50.968 / 83440 |
| 周期 4、本文の 1,024 文字、2,048 件 | 118.943 / 81480 | 79.471 / 81728 | 42.087 / 81824 |
| 周期 4、本文の 8,192 文字、1,024 件 | 261.901 / 81952 | 53.824 / 81612 | 70.535 / 81588 |
| 周期 4、本文の 3 文字、1 件 | 0.169 / 81520 | 0.097 / 82296 | 0.057 / 82240 |
| 周期 4、本文の 1,024 文字、1 件 | 2.538 / 81556 | 1.225 / 82288 | 0.289 / 82288 |

- 本文長は 65,536。周期 4 は `"abca"` の繰り返し、他は `abcd` から独立に選んだ乱数列。開始位置は一様乱数。不一致では検索語の末尾だけを `e` に替えた。
- 最初の 5 条件は事前に作った文字列を検索する。後半の 5 条件は `index.substring(i, i+m)` を作る時間を含む。右端の列だけ `text[i:i+m]` の作成と検索を測った。スライスも同じ新版で検索している。
- 各試行を別プロセスで起動し、方式の順番を毎回シャッフルした。両版とも同じ方法で読み込み、本文の索引を作ってから計時。検索中の補助表構築と結果の保存は含み、RSS は入力生成・索引構築を含むプロセス全体。1 件の測定は初回呼び出しの目安で、定常時の速度ではない。

## 採否

- 旧版は上下の端を独立に二分探索した。新版は一致箇所が見つかるまで探索を共有し、不一致ならその場で両端が決まる。一致時は隣の接尾辞の共通接頭辞長を確認し、必要な側だけ範囲を広げる。文字列同士では端の判定に `str.startswith` を使う。
- 本文の部分文字列なら開始位置の順位が既知。両隣と一致しなければ O(1)。一致が続けば二分探索する。8 文字を超える同じ本文の部分文字列で、端の探索中に直接一致を確認した文字数が累計で本文長に達すると、以後は必要なときに区間最小値の表を作る。最長共通接頭辞長用の表と共用。構築は一度 O(N) 時間・領域、その後の同じ本文の部分文字列検索は O(log(N+2))。通常の検索語では最悪 O((M+1) log(N+2)) のまま。
- 初回から表を作る試作は周期 4 の 3 文字 1 件で約 10 ms を要したため不採用。採用版でも周期 4 の 1,024 文字 2,048 件と単発検索は通常のスライスのほうが速かった。RSS も一律には減っていない。

## 再実行

[比較スクリプト](../benchmarks/compare_suffix_search.py)・[各試行の記録と両版のソース](../../verify/library_checker/benchmarks/comparisons/suffix_search.json)。`--revision` を省略すると作業中の実装を測る。

```sh
pypy3 library_codex/benchmarks/compare_suffix_search.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/suffix_search.json
pypy3 library_codex/tools/check_library_checker.py test suffixarray number_of_substrings --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py suffixarray number_of_substrings --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```

Library Checker の [接尾辞配列](../../verify/library_checker/benchmarks/suffixarray.json) と [異なる部分文字列数](../../verify/library_checker/benchmarks/number_of_substrings.json) は配列構築の回帰検査。公式 50 件と 24 件をローカルで検証し、それぞれ遅い 3 件を各 5 回再測定した。検索自体は[専用テスト](../verify/string/test_suffix_array.py)で単純解と比較した。オンライン提出や C++ との速度比較はしていない。
