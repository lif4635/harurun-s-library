# 多倍長整数のブロック除算と短い因数の乗算

[除算](../number_theory/BigIntegerDivision.py) · [乗算](../number_theory/BigIntegerMultiplication.py) · [測定コード](../benchmarks/compare_big_integer.py) · [時間・最大 RSS・ハッシュ](../../verify/library_checker/benchmarks/comparisons/big-integer.json)

## 十進の商を上位桁から求める

除数の絶対値を $$B$$ とする。幅 $$w$$ は 512 以上で、$$B$$ の桁数以上の最小の2冪。被除数が $$2w$$ 桁を超える場合、上位から $$w$$ 桁ずつ処理する。直前の余りを $$r$$、次のブロックを $$x$$ として、次の商と余りを求める。

$$
(q,r')=\operatorname{divmod}(r\cdot 10^w+x,B)
$$

$$0\le r<B$$、$$0\le x<10^w$$ なので $$0\le q<10^w$$。商は先頭以外を $$w$$ 桁にそろえて連結できる。巨大な被除数や商の全体を整数に変換しない。除数が512桁以内なら、合計桁数に対して線形時間。桁数が近い場合には、従来の平衡な十進変換と整数の `divmod` を使う。

符号が異なり割り切れないときは、既定の切り下げなら商の絶対値を1増やし、余りの絶対値を $$B-r$$ にする。`trunc=True` なら補正しない。十六進は組み込みの変換と除算を使う。参照実装の SIMD を前提とする逆数計算は移植していない。

## 短い因数

短い側が33～60ブロックのとき、従来は2つの法でそれぞれ筆算し、中国剰余定理で復元していた。十進300桁以内なら長い側を256桁ずつ処理し、十六進240桁以内なら整数に変換して直接掛ける。両方が長い場合は従来の2法の NTT を使う。平方の順変換は従来から入力を共有できるため、専用 API は設けていない。

## 同一入力での比較

2027-01-01（日本時間）。Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。基準は [7dd7229](https://github.com/lif4635/harurun-s-library/tree/7dd7229440d289d9fae675a5178bbb6f97c58491)。新旧を交互に、各5回ずつ別プロセスで直列実行した。時間は中央値、RSS は5回の最大。ほかのアプリの負荷は固定していない。

下表は各関数を1回呼んだ時間。`ModuleType` で読み込んだ新旧に同一の正整数文字列を渡した。両方とも先頭の数字は7、残りは乱数（種は 17015 ＋ 行番号、先頭を0とする）。JIT を含み、プロセス起動・入力生成・検算は時間に含めない。最大 RSS は入力生成までを含む。全試行で入出力の一致を確認し、500桁ずつ読み直した十進整数または標準の十六進変換で積、商と余りの恒等式と範囲も検査した。

| 関数 | 桁数（左 / 右） | 旧 (ms) | 新 (ms) | 最大 RSS (MiB) 旧 / 新 |
| --- | ---: | ---: | ---: | ---: |
| `multiply_decimal` | 200,000 / 250 | 35.61 | 5.61 | 82.18 / 82.13 |
| `multiply_hex` | 160,000 / 200 | 40.68 | 5.10 | 81.00 / 80.53 |
| `multiply_decimal` | 200,000 / 200,000 | 130.45 | 135.19 | 90.00 / 90.00 |
| `multiply_hex` | 160,000 / 160,000 | 149.93 | 152.49 | 86.88 / 87.37 |
| `divide_decimal` | 200,000 / 9 | 79.73 | 4.76 | 82.06 / 82.07 |
| `divide_decimal` | 200,000 / 4,000 | 86.97 | 20.28 | 82.01 / 82.06 |
| `divide_decimal` | 200,000 / 100,000 | 85.15 | 86.24 | 85.93 / 85.88 |
| `divide_hex` | 160,000 / 80,000 | 26.20 | 25.20 | 83.57 / 81.00 |

短い因数の入力は十進で約6.3倍、十六進で約8倍。十進除算も桁数比が大きいほど今回の入力では改善した。両方が長い乗算は十進で約3.6%、十六進で約1.7%遅く、桁数比2対1の十進除算も約1.3%遅かった。これらの差が常に出るかは未確認。

### 桁数比50対1の公式入力

十進除算 `length_ratio_integer_05` は各2組の入力を読む単独提出コードを比較した。起動と入出力を含み、各試行を公式チェッカーで検算した。

| 版 | 中央値 (秒) | 最小～最大 (秒) | 最大 RSS (MiB) |
| --- | ---: | ---: | ---: |
| 旧 | 6.311 | 6.186～6.793 | 106.9 |
| 新 | 1.464 | 1.389～1.489 | 107.5 |

この入力では約4.3倍。最大 RSS は約0.6 MiB 増えた。

## 公式ケース

[Library Checker 3fa0e47](https://github.com/yosupo06/library-checker-problems/tree/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/big_integer) の4問計99件を、PyPy の単独コードと公式チェッカーでローカル検証した。乗算では各桁が最大の入力、除算では商が連続する 9 または F で余りがない入力が十進・十六進それぞれに加わった。全件の初回の所要時間で各問の遅い3件を選び、改めて5回ずつ実行した。起動・入出力・JIT 込み。オンライン提出、他の提出との比較、全件の反復測定はしていない。

| 反復測定 | 全件検証 | ケース | 中央値 (秒) | 最大 RSS (MiB) |
| --- | ---: | --- | ---: | ---: |
| [十進乗算](../../verify/library_checker/benchmarks/multiplication_of_big_integers.json) | [21 件](../../verify/library_checker/results/multiplication_of_big_integers.json) | `max_max_05` | 0.977 | 123.3 |
| [十進乗算](../../verify/library_checker/benchmarks/multiplication_of_big_integers.json) | [21 件](../../verify/library_checker/results/multiplication_of_big_integers.json) | `medium_01` | 0.834 | 88.8 |
| [十進乗算](../../verify/library_checker/benchmarks/multiplication_of_big_integers.json) | [21 件](../../verify/library_checker/results/multiplication_of_big_integers.json) | `max_max_07` | 0.967 | 130.2 |
| [十六進乗算](../../verify/library_checker/benchmarks/multiplication_of_hex_big_integers.json) | [23 件](../../verify/library_checker/results/multiplication_of_hex_big_integers.json) | `max_max_07` | 1.034 | 131.7 |
| [十六進乗算](../../verify/library_checker/benchmarks/multiplication_of_hex_big_integers.json) | [23 件](../../verify/library_checker/results/multiplication_of_hex_big_integers.json) | `max_max_06` | 0.992 | 128.9 |
| [十六進乗算](../../verify/library_checker/benchmarks/multiplication_of_hex_big_integers.json) | [23 件](../../verify/library_checker/results/multiplication_of_hex_big_integers.json) | `large_small_00` | 0.967 | 104.6 |
| [十六進除算](../../verify/library_checker/benchmarks/division_of_hex_big_integers.json) | [28 件](../../verify/library_checker/results/division_of_hex_big_integers.json) | `length_ratio_integer_02` | 1.395 | 97.0 |
| [十六進除算](../../verify/library_checker/benchmarks/division_of_hex_big_integers.json) | [28 件](../../verify/library_checker/results/division_of_hex_big_integers.json) | `length_ratio_integer_01` | 1.331 | 92.9 |
| [十六進除算](../../verify/library_checker/benchmarks/division_of_hex_big_integers.json) | [28 件](../../verify/library_checker/results/division_of_hex_big_integers.json) | `length_ratio_integer_03` | 1.203 | 95.8 |
| [十進除算](../../verify/library_checker/benchmarks/division_of_big_integers.json) | [27 件](../../verify/library_checker/results/division_of_big_integers.json) | `length_ratio_integer_00` | 3.786 | 101.5 |
| [十進除算](../../verify/library_checker/benchmarks/division_of_big_integers.json) | [27 件](../../verify/library_checker/results/division_of_big_integers.json) | `a_max_b_random_02` | 4.207 | 97.7 |
| [十進除算](../../verify/library_checker/benchmarks/division_of_big_integers.json) | [27 件](../../verify/library_checker/results/division_of_big_integers.json) | `length_ratio_integer_01` | 3.841 | 103.3 |

## 再実行

Linux の PyPy を使い、`$OFFICIAL` に上記の公式問題リポジトリを指定する。反復対象は全件検証時の所要時間で決まる。

```sh
pypy3 -m pytest -q library_codex/verify/number_theory/test_big_integer_multiplication.py library_codex/verify/number_theory/test_big_integer_division.py
pypy3 library_codex/tools/check_library_checker.py test multiplication_of_big_integers multiplication_of_hex_big_integers division_of_hex_big_integers division_of_big_integers --official "$OFFICIAL"
pypy3 library_codex/benchmarks/official_benchmark.py multiplication_of_big_integers multiplication_of_hex_big_integers division_of_hex_big_integers division_of_big_integers --official "$OFFICIAL" --repeat 5 --slowest 3
pypy3 library_codex/benchmarks/compare_big_integer.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/big-integer.json --official "$OFFICIAL"
```
