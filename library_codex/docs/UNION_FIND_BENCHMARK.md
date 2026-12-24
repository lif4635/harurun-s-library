# Union-Find の経路圧縮と入出力

[変更前](https://github.com/lif4635/harurun-s-library/blob/4198dd3420d660bb6d29a26159f1e498b542f4c1/library_codex/union_find/UnionFind.py) と比較。PyPy 7.3.16（Python 3.10.14）、WSL2 Linux 6.18.58.1、Ryzen 7 3700X。2026-12-24 に各条件を別プロセスで直列に実行した。

## UnionFind 本体

負の添字を受け取ると、`UnionFind(2).merge(-1, 0)` で成分数と根の数がずれる。`EnumerateUnionFind.members(-1)` は開始点に戻れず停止しない。範囲外は IndexError にした。併合時の代表元、groups の外側と内側の順序は変えていない。

[5 回の測定値と各実装](../../verify/library_checker/benchmarks/comparisons/union-find-compression.json)。各欄は時間の中央値（ms）/ ピーク RSS の中央値（MiB）。変更前は添字検査なし。採用版・経路半減はともに添字を検査する。

| 操作 | 変更前 | 採用版 | 経路半減 |
| --- | ---: | ---: | ---: |
| merge | 128.294 / 113.7 | 138.921 / 113.7 | 133.748 / 113.7 |
| mixed | 149.407 / 114.8 | 155.730 / 115.0 | 181.912 / 114.8 |
| same | 144.937 / 126.9 | 155.337 / 126.8 | 98.867 / 126.9 |
| flat | 94.408 / 126.6 | 103.643 / 126.7 | 27.237 / 126.6 |
| roots | 5.451 / 99.4 | 5.929 / 99.4 | 6.355 / 99.4 |
| balanced | 45.973 / 106.3 | 50.137 / 106.2 | 33.913 / 106.3 |
| groups | 27.413 / 94.0 | 26.649 / 94.3 | 22.496 / 93.8 |
| isolated | 37.993 / 102.8 | 40.263 / 102.5 | 40.100 / 102.5 |

- 262,144 頂点、乱数の種は 122419。merge は孤立点からランダムな辺の追加、mixed は追加と連結判定の交互実行。same は平衡に併合した 1 成分、flat は 64 頂点ずつの星での連結判定。roots と balanced はそれぞれ孤立点と平衡木での find。以上は各 524,288 操作。groups と isolated は平衡木と孤立点で全成分を 1 回だけ列挙する。
- 実行順は反復ごとにシャッフル。時間には JIT と返り値のリスト作成を含め、起動・入力作成・初期化・事前の GC・照合を含めない。RSS は入力作成と入力のハッシュ計算を含む。入力、返り値、最終成分数、全成分の並びが一致することを確認した。
- 経路半減は flat では速いが mixed と公式の最大ランダム入力で遅い。全圧縮を維持し、親が根なら同じ値を書き戻さない。添字検査のない変更前より単体の併合・判定・探索は約 4～10% 遅くなった。
- [初回](../../verify/library_checker/benchmarks/comparisons/union-find.json)・[ループの比較](../../verify/library_checker/benchmarks/comparisons/union-find-trials.json)・[添字検査の位置](../../verify/library_checker/benchmarks/comparisons/union-find-guards.json)・[深い経路だけ関数を分ける案](../../verify/library_checker/benchmarks/comparisons/union-find-helper.json) の試作コードと生データも保存。書き戻しの省略は 3 回の試行で検査のみの場合に比べ mixed が 182.1 → 152.9 ms、merge が 121.9 → 130.1 ms。

## Library Checker unionfind

[公式入力](https://github.com/yosupo06/library-checker-problems/tree/1814c4e5205517e368bb57a8d1127eb961cfeaae/data_structure/unionfind) で変更前と各案を 7 回ずつ交互に起動し、毎回公式 checker で検査。各欄は起動・JIT・入出力を含む秒数の中央値 / ピーク RSS の中央値（MiB）。負荷や JIT でばらつくため、行ごとに同時期の変更前と比較する。

| 内容・生データ | 入力 | 変更前 | 比較対象 |
| --- | --- | ---: | ---: |
| [経路半減](../../verify/library_checker/benchmarks/comparisons/union-find-official.json) | max_random_00 | 0.1535 / 68.5 | 0.2137 / 70.4 |
| [範囲検査付きの全圧縮](../../verify/library_checker/benchmarks/comparisons/union-find-skip.json) | max_random_00 | 0.1748 / 68.4 | 0.1785 / 68.3 |
| [全圧縮・出力のみ変更](../../verify/library_checker/benchmarks/comparisons/union-find-output.json) | max_random_00 | 0.1535 / 68.5 | 0.1538 / 63.8 |
| [深い経路だけ別関数・出力変更](../../verify/library_checker/benchmarks/comparisons/union-find-helper-official.json) | max_random_00 | 0.1605 / 68.5 | 0.2238 / 65.8 |
| [入力の変換も省略した試作](../../verify/library_checker/benchmarks/comparisons/union-find-parsing.json) | max_random_00 | 0.1678 / 68.5 | 0.1546 / 63.5 |
| [採用版](../../verify/library_checker/benchmarks/comparisons/union-find-selected.json) | max_random_00 | 0.1851 / 68.5 | 0.1434 / 63.5 |
| [採用版](../../verify/library_checker/benchmarks/comparisons/union-find-path.json) | path_00 | 0.1034 / 65.3 | 0.1024 / 62.0 |
| [採用版](../../verify/library_checker/benchmarks/comparisons/union-find-random.json) | random_00 | 0.1449 / 66.7 | 0.1506 / 63.1 |

クエリの種別はバイト列で判定し、頂点だけを整数に変換する。判定結果と改行を bytearray に追加し、一括で書き出す。3 入力ともメモリは減った。max_random_00 で時間は短縮、path_00 はほぼ同じで、random_00 では約 4% 遅い。入力変更の試作と採用版は生成時の代入の括弧のみ異なる。最終 3 行は [ローカル判定](../../verify/library_checker/results/unionfind.json) と同一の提出用コード。オンライン提出は行っていない。

## 再実行

リポジトリ直下で実行する。公式問題は入力・正解・checker を生成済みのディレクトリを指定する。ほかの 2 入力では `--case` と保存先を変える。

```sh
pypy3 -m pytest -q library_codex/verify/union_find/test_union_find.py library_codex/verify/union_find/test_enumerate_union_find.py library_codex/verify/union_find/test_contiguous_union_find.py library_codex/verify/union_find/test_monoid_union_find.py library_codex/verify/union_find/test_union_find_bundles.py
pypy3 library_codex/benchmarks/compare_union_find.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/union-find-compression.json
pypy3 library_codex/benchmarks/compare_official_versions.py unionfind --base 4198dd3420d660bb6d29a26159f1e498b542f4c1 --official /path/to/library-checker-problems --case max_random_00 --repeat 7 --output verify/library_checker/benchmarks/comparisons/union-find-selected.json
```
