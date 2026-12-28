# Aho-Corasick の親・失敗リンク・終点

[公式問題](https://judge.yosupo.jp/problem/aho_corasick)は接頭辞の親、失敗リンク、各登録語の終点を求める。[aho_links](articles/string/AhoCorasickLinks.md) は本文検索用の出力リンクや一致数を作らず、根と分岐点だけに辞書を置く。出現回数の計測は[別の比較](AHO_CORASICK_COUNTS_BENCHMARK.md)を参照。

## 提出コード

[同じ入力での全測定値](../../verify/library_checker/benchmarks/comparisons/aho-links-official.json)。旧版は 2136e84 の提出コード、新版は [aho_corasick.py](../../verify/library_checker/solutions/aho_corasick.py)。新規プロセスで順を入れ替え、起動・JIT・入出力を含めて各3回。時間は中央値、最大 RSS は各方式の最大値。毎回公式 checker で検算した。

| 入力 | 旧版 秒 | 新版 秒 | 旧版 MiB | 新版 MiB |
|---|---:|---:|---:|---:|
| random_19 | 2.540 | 0.681 | 572.5 | 161.0 |
| random_11 | 2.426 | 0.691 | 625.2 | 155.7 |
| random_03 | 2.017 | 0.574 | 447.1 | 136.5 |
| almost_single_00 | 1.227 | 0.300 | 607.9 | 140.9 |
| bfs_00 | 0.098 | 0.067 | 62.1 | 62.8 |
| example_00 | 0.051 | 0.048 | 58.5 | 58.4 |

- 新版は入力をまとめて読み、出力を 16384 件ずつ書く。末尾の改行が違うため提出コードの出力ハッシュは一致しない。判定対象のトークンは一致する。
- 頂点の少ない bfs_00 では最大 RSS が約 0.7 MiB 増えた。example_00 の時間差は数 ms で、起動時間の影響が大きい。
- [前回の旧版](https://github.com/lif4635/harurun-s-library/blob/2136e846bea7d4270774799813ff288b6a5eec5e/verify/library_checker/benchmarks/aho_corasick.json)では15回中7回が5秒超。今回の旧版では再現せず、前回の変動の原因は未特定。比較には同時期に測った上表の値を用いる。
- 新版は[公式72件](../../verify/library_checker/results/aho_corasick.json)すべてをローカルで通過。遅かった3件の[各5回の再測定](../../verify/library_checker/benchmarks/aho_corasick.json)では最大 0.707 秒。オンライン提出や他者の提出との比較、メモリ制限の強制はしていない。

## 構築部分の比較

[測定値と出力ハッシュ](../../verify/library_checker/benchmarks/comparisons/aho-links-stages.json)。両方ともまとめて読み、同じ書式で全行を一度にバイト列にして照合した。ファイルへの書き込みは含まない。各列は3回の中央値で、汎用版の構築は登録開始から `build()` 完了まで。各段階の中央値の和は全体の中央値と一致するとは限らない。

| 入力 | 頂点数 | 汎用版 登録 ms | 汎用版 build ms | 汎用版 構築計 ms | aho_links 構築計 ms |
|---|---:|---:|---:|---:|---:|
| random_19 | 896407 | 793.041 | 1366.172 | 2159.708 | 606.573 |
| random_11 | 953508 | 799.015 | 1207.568 | 1999.951 | 576.996 |
| almost_single_00 | 1000001 | 906.29 | 148.767 | 1055.057 | 146.159 |
| bfs_00 | 1414 | 35.251 | 4.264 | 39.132 | 14.087 |

- 根以外で子が1個なら、子の番号と辺の文字だけで遷移先が決まる。長い語が1つの almost_single_00 では根以外に辞書を作らない。
- 各語を先頭からたどると、失敗リンクの先の深さは1文字ごとに高々1増える。リンクを遡るたびに深さが1以上減るので、遡る回数の合計は語の長さ以下。共有される部分を各語で重複して数えても、全体で合計長に比例する。辞書操作のほか記号の比較・ハッシュも定数時間とした。
- 本文検索に必要な出力リンク、出現回数、文字ごとの遷移表は返さない。`AhoCorasick` による検索の高速化を示す測定ではない。

## 再実行

2026-12-28（日本時間）、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。公式問題の版は 1814c4e。リポジトリ直下で実行する。

旧版は 2136e84 の `verify/library_checker/solutions/aho_corasick.py` を `before.py` とし、`snapshot.json` には新旧比較 JSON の `snapshot` オブジェクトを置く。外部の提出は使わない。

```sh
pypy3 library_codex/benchmarks/official_comparison.py --snapshot snapshot.json --problem /home/harurun/.cache/harurun-library-checker/problems/string/aho_corasick --cases random_19 random_11 random_03 almost_single_00 bfs_00 example_00 --repeat 3 --variant before=before.py --variant after=verify/library_checker/solutions/aho_corasick.py --output verify/library_checker/benchmarks/comparisons/aho-links-official.json
pypy3 library_codex/benchmarks/compare_aho_links.py --official /home/harurun/.cache/harurun-library-checker/problems --repeat 3 --output verify/library_checker/benchmarks/comparisons/aho-links-stages.json
pypy3 library_codex/tools/check_library_checker.py test aho_corasick --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py aho_corasick --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```
