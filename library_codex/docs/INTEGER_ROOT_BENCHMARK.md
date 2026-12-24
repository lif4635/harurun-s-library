# 整数の n 乗根

[変更前](https://github.com/lif4635/harurun-s-library/blob/d55cc537c71fe49f86f6cca82548e747a33e81f4/library_codex/algorithm/IntegerUtilities.py) の `integer_nth_root` は次数によらず整数のニュートン法を使っていた。Library Checker の解答は別の関数 `floor_kth_root` を使い、平方根だけ isqrt、それ以外は二分探索だった。以下では関数単体と提出用コードで比較元が異なる。

## Library Checker: Kth Root (Integer)

[公式問題](https://judge.yosupo.jp/problem/kth_root_integer) の[全 15 入力をローカルで検証](../../verify/library_checker/results/kth_root_integer.json)。比較には [公式データ 1814c4e](https://github.com/yosupo06/library-checker-problems/tree/1814c4e5205517e368bb57a8d1127eb961cfeaae/number_theory/kth_root_integer) の 4 入力を使った。各行で[従来の提出コード](https://github.com/lif4635/harurun-s-library/blob/d55cc537c71fe49f86f6cca82548e747a33e81f4/verify/library_checker/solutions/kth_root_integer.py) と各案を 5 回ずつ交互に起動し、毎回公式 checker に通した。オンライン提出・ランキングとの比較はしていない。

2026-12-25（日本時間）、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16（Python 3.10.14）。直列・別プロセス、事前ウォームアップなし。時間は起動・JIT・入出力込みの中央値。倍率は変更前の中央値を比較対象の中央値で割った値。RSS は各回のピークの中央値。表の入力名から測定値・入出力とソースのハッシュを参照できる。

### 採用版

64 ビット整数の平方根は sqrt の結果を整数の積で補正し、3～15 乗根は近似値を整数のべき乗で補正する。16～40 乗根は底が 3 以上のべき乗を表に持ち、二分探索する。41 乗以降は $$3^{41}>2^{64}$$ なので、答えは 2 以下。解答は入力の 2 個の数を個別に整数化し、出力を bytearray にまとめる。

| 入力 | 変更前 (秒) | 採用版 (秒) | 倍率 | RSS 変更前 / 採用版 (MiB) |
| --- | ---: | ---: | ---: | ---: |
| [random_00](../../verify/library_checker/benchmarks/comparisons/integer-root-lookup-random_00.json) | 0.7470 | 0.4799 | 1.56 | 79.4 / 74.8 |
| [all_k2_00](../../verify/library_checker/benchmarks/comparisons/integer-root-lookup-all_k2_00.json) | 0.5708 | 0.3996 | 1.43 | 102.1 / 86.8 |
| [all_k3_2_00](../../verify/library_checker/benchmarks/comparisons/integer-root-lookup-all_k3_2_00.json) | 1.4237 | 0.5863 | 2.43 | 95.9 / 87.3 |
| [near_border_2_00](../../verify/library_checker/benchmarks/comparisons/integer-root-lookup-near_border_2_00.json) | 0.5898 | 0.5752 | 1.03 | 78.1 / 79.2 |

near_border_2_00 は時間差が小さく、ピーク RSS が約 1.1 MiB 増えた。測定時期によって同じ変更前の時間も変動しているので、別の表同士の差を個々の変更の効果とはみなさない。

### 試作

前半 4 行は平方根に isqrt を使い、3 乗以上は近似と補正または答えが 2 か 3 かの直接判定。従来と同じ入力処理。後半 4 行は 64 ビット以内の平方根に sqrt と整数補正を使い、入力も個別に整数化した。どちらも高次数の表を使わず、出力は文字列リスト。ランダムでの時間や、後半のメモリ使用量に難があった。

| 入力 | 変更前 (秒) | 試作 (秒) | 倍率 | RSS 変更前 / 試作 (MiB) |
| --- | ---: | ---: | ---: | ---: |
| [random_00](../../verify/library_checker/benchmarks/comparisons/integer-root-random_00.json) | 0.5675 | 0.5931 | 0.96 | 79.5 / 73.3 |
| [all_k2_00](../../verify/library_checker/benchmarks/comparisons/integer-root-all_k2_00.json) | 0.4644 | 0.4508 | 1.03 | 102.1 / 101.6 |
| [all_k3_2_00](../../verify/library_checker/benchmarks/comparisons/integer-root-all_k3_2_00.json) | 1.0584 | 0.5320 | 1.99 | 95.8 / 90.4 |
| [near_border_2_00](../../verify/library_checker/benchmarks/comparisons/integer-root-near_border_2_00.json) | 0.3948 | 0.3670 | 1.08 | 78.0 / 74.9 |
| [random_00](../../verify/library_checker/benchmarks/comparisons/integer-root-hybrid-random_00.json) | 0.5190 | 0.5329 | 0.97 | 79.5 / 90.8 |
| [all_k2_00](../../verify/library_checker/benchmarks/comparisons/integer-root-hybrid-all_k2_00.json) | 0.4464 | 0.3146 | 1.42 | 102.0 / 103.1 |
| [all_k3_2_00](../../verify/library_checker/benchmarks/comparisons/integer-root-hybrid-all_k3_2_00.json) | 1.2323 | 0.6491 | 1.90 | 95.7 / 99.3 |
| [near_border_2_00](../../verify/library_checker/benchmarks/comparisons/integer-root-hybrid-near_border_2_00.json) | 0.4754 | 0.4632 | 1.03 | 78.1 / 92.4 |

## 関数単体

[各回の時間・RSS・実装・ハッシュ](../../verify/library_checker/benchmarks/comparisons/integer-root-lookup.json)。整数は指定ビット幅の一様乱数で、near_square だけは 32 ビットの正整数を 2 乗し、−1・0・1 を順に加えた。乱数の種は 122503。各条件で順を入れ替えて 5 回ずつ計測し、結果を定義の不等式と照合した。各欄は時間（ms）/ ピーク RSS（MiB）の中央値。時間は JIT と結果リスト作成を含み、起動、表と入力の生成、事前の GC、照合を除く。RSS は起動から計測終了までの値。

| 条件 | ビット | 次数 | 件数 | 変更前 | 平方根のみ isqrt | 採用版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| square32 | 32 | 2 | 160000 | 32.13 / 80.4 | 32.87 / 80.4 | 8.38 / 80.4 |
| square64 | 64 | 2 | 160000 | 240.87 / 85.8 | 105.90 / 86.1 | 28.32 / 86.1 |
| near_square | 64 | 2 | 160000 | 167.17 / 83.7 | 89.03 / 83.6 | 39.33 / 83.9 |
| cube | 64 | 3 | 160000 | 566.85 / 86.1 | 587.01 / 85.8 | 184.04 / 86.1 |
| mixed | 64 | 1..64 | 160000 | 639.38 / 100.7 | 636.86 / 99.5 | 168.35 / 98.3 |
| high_degree | 64 | 35 | 160000 | 342.25 / 85.8 | 336.67 / 85.8 | 37.43 / 85.9 |
| square1024 | 1024 | 2 | 4000 | 46.19 / 74.2 | 22.87 / 74.1 | 22.34 / 74.2 |
| cube256 | 256 | 3 | 20000 | 203.98 / 76.8 | 216.16 / 76.7 | 172.35 / 76.7 |
| mixed256 | 256 | 1..64 | 20000 | 276.89 / 78.3 | 293.24 / 78.2 | 274.62 / 78.0 |

256 ビットの混在入力は差が 1% 未満。64 ビット・35 乗根のみでは、答えが 2 か 3 か直接判定する試作より表を使うほうが遅い回もあった。公式ランダム入力では次数が混在するため、表を採用した。

[最初の試作](../../verify/library_checker/benchmarks/comparisons/integer-root.json) では 32 ビットの平方根が 29.6 → 38.8 ms と遅くなった。[平方根の分岐を変えた試行](../../verify/library_checker/benchmarks/comparisons/integer-root-squares.json) では 3 回ずつ測定し、64 ビットまで sqrt と整数補正を使う案が 32 ビット、64 ビット、完全平方数付近すべてで最短だった。[高次数の表を使わない試作](../../verify/library_checker/benchmarks/comparisons/integer-root-hybrid.json) も比較した。表は 25 行、計 137 個の整数で、インポート時に作る。

64 ビットを超える平方根には isqrt を使う。ビット長を B、次数を k として、$$k < B \le 2k$$ なら答えは 2 か 3 なので、3 の k 乗と比較すればよい。残りは整数のニュートン法。真の根以上から始めると、整数の更新値は相加相乗平均の不等式により真の根を切り捨てた値以上で、現在値が答えより大きい間は必ず減る。したがって減らなくなったところで補正せずに返せる。

## 再実行

リポジトリ直下で実行する。公式問題は入力・正解・checker を生成済みのディレクトリを指定する。ほかの 3 入力では `--case` と出力名を変える。

```sh
pypy3 -m pytest -q library_codex/verify/algorithm/test_integer_utilities.py library_codex/verify/math/test_original_merge.py
pypy3 library_codex/benchmarks/compare_integer_root.py --square-trials --repeat 3 --output verify/library_checker/benchmarks/comparisons/integer-root-squares.json
pypy3 library_codex/benchmarks/compare_integer_root.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/integer-root-lookup.json
pypy3 library_codex/benchmarks/compare_official_versions.py kth_root_integer --base d55cc537c71fe49f86f6cca82548e747a33e81f4 --official /path/to/library-checker-problems --case random_00 --repeat 5 --output verify/library_checker/benchmarks/comparisons/integer-root-lookup-random_00.json
```
