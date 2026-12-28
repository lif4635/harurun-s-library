# 区間の回文判定と全中心の回文長

## 固定した文字列の区間判定

[比較器](../benchmarks/compare_palindrome_queries.py)・[各回の構築時間・照会時間・RSS・入出力ハッシュ](../../verify/library_checker/benchmarks/comparisons/palindrome-queries.json)。同じ半開区間を両端から直接比較する方法、`ReversibleRollingHash` で順方向と逆方向を比べる方法、[PalindromeQuery](articles/string/Manacher.md) を比較した。時間は構築と全照会の合計の中央値。RSS は各方式の最大値で入力と処理系を含む。

| 条件 | 直接 ms | ハッシュ ms | 半径 ms | 直接 KiB | ハッシュ KiB | 半径 KiB |
|---|---:|---:|---:|---:|---:|---:|
| random | 15.097 | 208.066 | 37.084 | 90468 | 99056 | 96504 |
| short | 15.331 | 213.783 | 44.140 | 96520 | 99024 | 96400 |
| few | 0.066 | 67.353 | 21.880 | 82984 | 82952 | 83016 |
| long | 38.143 | 57.179 | 10.565 | 75336 | 75732 | 75484 |

- random は4文字種の一様乱数で20万文字。両端を独立に選んで小さい順に並べた20万区間。short は同じ列で長さ0～8の20万区間、few はランダムな64区間。
- long は同一文字4096個。始点0～1024、終点3072～4096から選んだ8192区間。
- random で半径表の構築は約22 ms、照会は約15 ms。ランダムな区間は両端がすぐ異なりやすく、短い区間や問い合わせが少ない場合も直接比較が有利。長い回文の多い long では直接比較より半径表が速い。
- ハッシュは底を固定した1本で、この入力では全回答が一致した。ハッシュの衝突による誤判定がないのは直接比較と半径表。既に別用途でハッシュを構築している場合の追加費用は表の合計時間と異なる。

## 全中心の回文長

[Library Checker](https://judge.yosupo.jp/problem/enumerate_palindromes) で、9d43d42 の `print(*lengths)` と新版の16384件ずつの出力を比較。どちらも奇数・偶数の半径表から長さを計算する。起動・入出力を含み、各回公式 checker で検算した。[測定値](../../verify/library_checker/benchmarks/comparisons/manacher-official.json)。

| 公式入力 | 旧版 ms | 新版 ms | 旧版最大 KiB | 新版最大 KiB |
|---|---:|---:|---:|---:|
| max_random_00 | 203.18 | 104.06 | 122248 | 79180 |
| max_random_04 | 184.16 | 96.57 | 122304 | 79176 |
| all_same_00 | 171.75 | 106.61 | 117448 | 79944 |
| example_00 | 48.62 | 50.17 | 59832 | 59860 |

小さな例では約1.6 ms 遅い。[公式24件](../../verify/library_checker/results/enumerate_palindromes.json)をローカルで通過し、[遅かった3件](../../verify/library_checker/benchmarks/enumerate_palindromes.json)を各5回再測定した。区間判定はこの問題の検証対象外。オンライン提出や上位提出との比較はしていない。

## 再実行

2026-12-28（日本時間）、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。各5回、実行順を入れ替え直列で別プロセスを起動。区間比較は入力生成・検算・起動を除き、JIT を含む。公式問題は 1814c4e。新旧比較用に 9d43d42 の `verify/library_checker/solutions/enumerate_palindromes.py` を `before.py`、比較結果 JSON の `snapshot` オブジェクトを `snapshot.json` として用意する。

```sh
pypy3 library_codex/benchmarks/compare_palindrome_queries.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/palindrome-queries.json
pypy3 library_codex/benchmarks/official_comparison.py --snapshot snapshot.json --problem /home/harurun/.cache/harurun-library-checker/problems/string/enumerate_palindromes --cases max_random_00 max_random_04 all_same_00 example_00 --repeat 5 --variant before=before.py --variant after=verify/library_checker/solutions/enumerate_palindromes.py --output verify/library_checker/benchmarks/comparisons/manacher-official.json
pypy3 library_codex/tools/check_library_checker.py test enumerate_palindromes --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py enumerate_palindromes --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```
