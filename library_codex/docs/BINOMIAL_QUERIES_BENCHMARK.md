# 二項係数の累積和と半開区間の和

[実装](../combinatorics/BinomialQueries.py)・[使い方](articles/combinatorics/BinomialQueries.md)・[比較器](../benchmarks/compare_binomial_queries.py)・[測定値](../../verify/library_checker/benchmarks/comparisons/binomial_queries.json)

2026-12-30（日本時間）、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。変更前は [b9aa0db](https://github.com/lif4635/harurun-s-library/blob/b9aa0dba35fe46cdd0a5bc563791ed2bd5cdb785/library_codex/combinatorics/BinomialQueries.py)。法は 998244353。各回新しいプロセスを使い、新旧の実行順を入れ替えて直列に5回ずつ測定した。各欄は中央値（ms）/ 最大ピーク RSS（KiB）。

| 入力 | n の上限 | 問い合わせ数 | 変更前 | 採用版 |
|---|---:|---:|---:|---:|
| 小さい乱数 | 16 | 8 | 0.196 / 76512 | 0.171 / 75764 |
| 少数の乱数 | 200000 | 64 | 61.878 / 82812 | 23.988 / 85244 |
| 一様な行とランダムな上限 | 200000 | 20000 | 858.691 / 85092 | 112.284 / 85844 |
| 左右の端から5以内 | 200000 | 2000 | 780.385 / 83400 | 26.263 / 84420 |
| 中央の前後5以内 | 200000 | 2000 | 41.518 / 83320 | 26.734 / 84448 |
| 同じ行 | 200000 | 20000 | 68.229 / 85244 | 51.965 / 85240 |
| 近接する32組の反復 | 200000 | 20000 | 55.101 / 85196 | 40.263 / 84688 |
| 表の自動拡張 | 15000 | 1 | 21.897 / 77488 | 10.315 / 76156 |
| 短い移動 | 200000 | 20000 | 29.435 / 84692 | 31.602 / 84028 |
| 幅1〜8の区間和 | 200000 | 2000 | 628.285 / 83788 | 19.257 / 83448 |

入力生成・読み込み・検算・移動用オブジェクトの生成を除き、一括処理の前計算と JIT を含む。RSS は処理系と入力込み。乱数の種は 123012。入力が変化していないことと、新旧の全出力のハッシュが一致することを確認。[専用テスト](../verify/combinatorics/test_binomial_queries.py)ではパスカルの三角形と `math.comb` でも照合した。

- 乱数は行を一様に選び、その行の中で上限を一様に選んだ。端は左右交互、中央は中央添字の前後5以内。近接入力は縦横64以内の32組から復元抽出した。
- 自動拡張は `Comb()` から `move(15000, 5000)` を1回。短い移動は `Comb(200000)` を事前に作り、各座標を −2〜3 ずつ動かして範囲内に収めた。表が足りなければ一度に拡張する。短い移動は旧版より約2.2 ms 遅い。斜めに同時移動する案は、短い移動の試走で分岐の少ない旧版に負けたため不採用。
- 幅1〜8の区間は右端を行末で打ち切った。旧版では両端をまとめて1回の累積和計算に渡し、差を取った。新版は短い区間の項だけを直接足す。
- 64件の乱数では最大 RSS が2432 KiB 増えた。行の補正に使う階乗の表と2の冪を持つため、問い合わせが少なくても最大の行番号に比例する領域を使う。

## 一括計算

$$N$$ を最大の行番号、$$Q$$ を問い合わせ数とする。幅 $$B=\max(1,\lfloor N/\lfloor\sqrt Q\rfloor\rfloor)$$ で行をまとめる。各ブロックの中央付近を基準の行とし、その行の累積和を必要な上限まで一度だけ走査する。右側の和は対称性で左側に折り返し、端や中央から近ければそこから直接求める。

$$T(n,m)=2^{-n}\sum_{k=0}^m\binom nk$$ とおくと、

$$T(n+1,m)-T(n,m)=-\frac{n!}{2^{n+1}}\frac{1}{m!}\frac{1}{(n-m)!}$$

なので、基準の行と指定した行の差は、上限を固定した積和で計算できる。1項ごとに剰余を取る方法と比べ、4項ずつまとめると PyPy の乱数入力で短縮した。ブロックごとの走査は合計 $$O(N+N^2/B)$$、補正は $$O(QB)$$。固定の法でソートを含めて $$O(N\sqrt Q+Q\log(Q+1))$$ 時間、$$O(N+Q)$$ 領域。すべて同じ行で $$8Q\ge N$$ ならその行だけを累積して $$O(N+Q)$$ 時間。

## Library Checker

[Prefix Sum of Binomial Coefficient](https://judge.yosupo.jp/problem/prefix_sum_of_binomial_coefficient) を[単独コード](../../verify/library_checker/solutions/prefix_sum_of_binomial_coefficient.py)で実行。[公式19ケース](../../verify/library_checker/results/prefix_sum_of_binomial_coefficient.json)を全件通過し、時間のかかった3件を[各5回再測定](../../verify/library_checker/benchmarks/prefix_sum_of_binomial_coefficient.json)した。起動・JIT・入出力を含む。制限は5秒。オンライン提出や上位提出との比較はしていない。

| ケース | 中央値 ms | 最大ピーク RSS KiB |
|---|---:|---:|
| sqrt_worst_01 | 487.94 | 111940 |
| multieval_worst_00 | 403.03 | 112816 |
| repeated_01 | 382.16 | 113280 |

## 再実行

[公式問題集](https://github.com/yosupo06/library-checker-problems/tree/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8)を指定し、リポジトリ直下で実行する。

```sh
problems=/path/to/library-checker-problems
pypy3 -m pytest -q library_codex/verify/combinatorics/test_binomial_queries.py
pypy3 library_codex/benchmarks/compare_binomial_queries.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/binomial_queries.json
pypy3 library_codex/tools/check_library_checker.py test prefix_sum_of_binomial_coefficient --official "$problems"
pypy3 library_codex/benchmarks/official_benchmark.py prefix_sum_of_binomial_coefficient --official "$problems" --repeat 5 --slowest 3
```
