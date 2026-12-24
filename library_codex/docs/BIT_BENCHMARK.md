# BIT の一点取得・代入と区間和

[使い方](articles/fenwick_tree/BIT.md) · [比較コード](../benchmarks/compare_bit.py) · [各回の時間・ピーク RSS・比較したソース](../../verify/library_checker/benchmarks/comparisons/bit.json)

## 計測結果

時間は 25 万操作の合計（ms）、メモリはプロセスのピーク RSS（MiB）。それぞれ 5 回の中央値。

| 操作 | 変更前 ms / MiB | 変更後 ms / MiB |
| --- | ---: | ---: |
| get | 42.445 / 81.2 | 19.533 / 81.2 |
| last | 34.390 / 83.0 | 20.582 / 83.0 |
| set | 69.390 / 83.1 | 42.602 / 83.1 |
| add | 27.116 / 83.1 | 26.142 / 83.1 |
| sum0 | 28.409 / 81.1 | 23.756 / 81.2 |
| sum | 57.365 / 99.8 | 47.205 / 99.2 |
| short | 66.299 / 98.4 | 46.929 / 98.3 |
| one | 66.454 / 98.3 | 43.575 / 97.8 |
| empty | 67.062 / 98.3 | 11.248 / 96.1 |
| mixed | 41.375 / 95.0 | 41.188 / 95.0 |

- `get` はランダムな位置、`last` は引く項が最も多い末尾だけを取得した。代入 `set` は現在値との差を加えるので、取得が速くなると代入も軽くなる。
- `sum` は端点を別々に選んだ区間。`short` は長さ 1～16（末尾で打ち切り）、`one` は 1 要素、`empty` は空区間。短い区間では両端からたどる経路が早く合流する。空区間では配列を読まない。
- `mixed` は区間和とその次のクエリの左端への加算を交互に行う。差は 1% 未満。`add` は変更前 25.0～64.3 ms、変更後 24.3～57.7 ms で、一部の回では変更後のほうが遅かった。`sum0` も範囲検査以外の処理は同じで、中央値の差を高速化の根拠にはしない。

## 公式入力での比較

各問題の `max_random_00` を同じ PyPy で新旧交互に 5 回ずつ実行した。[各回の記録](../../verify/library_checker/benchmarks/comparisons/bit-official.json) は起動・JIT・入出力込み。全 40 回で公式 checker の判定に通った。

| 問題 | 変更前 秒 / MiB | 変更後 秒 / MiB |
| --- | ---: | ---: |
| point_add_range_sum | 0.424 / 130.9 | 0.379 / 129.7 |
| rectangle_sum | 2.919 / 174.9 | 2.802 / 173.0 |
| vertex_add_path_sum | 2.988 / 357.7 | 2.778 / 356.8 |
| vertex_add_subtree_sum | 1.485 / 195.3 | 1.414 / 197.0 |

時間・ピーク RSS とも中央値。部分木和ではピーク RSS が約 1.6 MiB 増えた。この表は各問題の 1 入力に限った比較。[全ケース検証後の再測定](../../verify/library_checker/benchmarks/README.md) は問題ごとに遅かった 3 入力を選ぶので、過去の表との単純な差は実装の速度差を表さない。

## たどる区間

- `sum(l, r)` は r の最下位の 1 を順に消し、初めて l 以下になったところで止める。この位置は l と r に共通する上位ビットだけを残した値なので、l からも同じ位置までたどれる。そこより前の和は引き算で消える。
- `get(p)` は `data[p + 1]` にある半開区間 `[p & (p + 1), p + 1)` の和から、最後の 1 要素以外を引く。引く回数は p の末尾に並ぶ 1 の個数。今回の配列では偶数位置は 0 回、末尾は 18 回。最悪計算量はどちらも $$O(\log N)$$、追加領域は $$O(1)$$。
- 添字を検査しない場合、`add(-1, x)` は内部の位置が 0 となり更新が進まない。範囲外の呼び出しは計測には含めず、書き込みを検出するテストで確認する。

## 再現条件

2026-12-24、AMD Ryzen 7 3700X 8-Core Processor、WSL2（Linux 6.18.58.1）、PyPy 7.3.16（Python 3.10.14）。変更前は `418f398f1da2776d715e8a13c4e3939a475470b8` の library_codex。変更後は上記 JSON の `sources.after`。この記録を追加したコミットで実行する。

```sh
pypy3 -m pytest -q library_codex/verify/fenwick_tree/test_bit.py library_codex/verify/fenwick_tree/test_range_add_range_sum.py
pypy3 library_codex/benchmarks/compare_bit.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/bit.json
pypy3 library_codex/benchmarks/compare_official_versions.py point_add_range_sum rectangle_sum vertex_add_path_sum vertex_add_subtree_sum --base 418f398f1da2776d715e8a13c4e3939a475470b8 --official /path/to/library-checker-problems --case max_random_00 --repeat 5 --output verify/library_checker/benchmarks/comparisons/bit-official.json
```

最後のコマンドは [公式ケースの準備](../../verify/library_checker/README.md) を済ませ、`/path/to/library-checker-problems` に公式問題リポジトリの場所を指定する。計測時の版は `1814c4e5205517e368bb57a8d1127eb961cfeaae`。

長さ 262,144、乱数シード 122402。初期値と代入値・通常の加算量は −1000～1000 の整数。各回で新しいプロセスを使い、前後の実行順を毎回シャッフルして直列で測定した。時間は入力作成・構築・照合を除き、JIT と返り値のリスト作成を含む。RSS は入力作成・構築も含み、照合前に取得した。各条件で入力・返り値・操作後の内部配列のハッシュが全実行で一致した。外部ライブラリとの速度比較やオンライン提出は行っていない。
