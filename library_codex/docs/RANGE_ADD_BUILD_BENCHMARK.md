# RangeAddRangeSumの線形初期化

2026-12-13に、配列からの構築をO(N log N)からO(N)へ変更した。各要素を2本のBITへ一点加算する代わりに、差分と添字付き差分を並べ、親へ1回ずつ集約する。区間加算・区間和・1点取得の実装は維持する。

`tolist()`・`str`・`repr`・`len`も追加した。通常の更新・取得で表示用の配列を作ることはない。今回の時間比較は構築と従来の操作が対象で、表示の性能比較ではない。

## 比較条件

- 比較元: `7b448227a92deb87fefa4b7ed95ac945feb1330f`のRangeAddRangeSum。比較先・共通のBIT・測定scriptのSHA-256は生データへ保存した。
- PyPy 7.3.16 / Python 3.10.14、WSL2 Linux 6.18.58.1、AMD Ryzen 7 3700X。CPU affinityは0–15、固定コアへの割り当てはしていない。
- 入力seedは121319。新旧を別processで各5回、組ごとの実行順をshuffleし、直列で計70回測定した。
- 時間は構築と構築ごとの全体和1回。mixedだけ更新・集計をさらに含む。JITを含み、process起動・source読込・入力生成・hash計算は含まない。
- RSSは入力を含むprocessのピークで、最終出力hashの計算前に取得した。zeros条件にも測定scriptが作った未使用の入力配列が含まれるため、ゼロ列だけの必要メモリとは解釈しない。
- 新旧で入力・共通依存のhashを一致確認し、結果のchecksumと2本の内部BIT配列のhashも全試行で一致した。
- 参照した実装は同じリポジトリのRangeAddRangeSumとBIT。リポジトリのライセンスはUnlicense。外部実装の移植ではなく、Library Checker上位提出との比較・オンライン提出は行っていない。

## 結果

各5回の中央値。時間は秒、RSSはMiB。

| 入力 | 変更前 | 変更後 | RSS前 | RSS後 |
| --- | ---: | ---: | ---: | ---: |
| 空配列、2000回構築 | 0.01064 | 0.01398 | 72.79 | 73.13 |
| 長さ16、2000回構築 | 0.02860 | 0.02115 | 73.30 | 73.59 |
| 整数Nで長さ1048576のゼロ列 | 0.01807 | 0.01735 | 97.04 | 97.03 |
| 長さ1048576、ランダム整数 | 0.14872 | 0.02954 | 114.64 | 114.71 |
| 長さ1048576、正負交互 | 0.12621 | 0.02287 | 119.04 | 119.17 |
| 長さ1048576、iterator入力 | 0.13140 | 0.02575 | 114.65 | 114.66 |
| 長さ65536、構築と10万回の加算・区間和 | 0.08831 | 0.08012 | 97.16 | 97.50 |

ランダム整数は[-1000000, 1000000]、正負交互は±1000000。mixedの加算量は[-100, 100]。各操作はランダムな半開区間への加算後、その区間の和を取得する。

大きい配列からの構築は約80〜82%短縮した。空配列の反復構築は約3.3ミリ秒遅く、RSSも一部条件で約0.3MiB増えた。整数Nを渡す経路と更新・集計本体は変更していないので、zerosの差を高速化とは扱わない。浮動小数点数は集約順が変わるため、丸め結果までの一致は保証しない。

## 再実行

リポジトリ直下で実行する。`working`には実行時点のsourceを使うので、過去の結果との比較には生データのsource hashも確認する。

```sh
pypy3 library_codex/benchmarks/compare_range_add_build.py --baseline 7b448227a92deb87fefa4b7ed95ac945feb1330f --repeat 5 --output verify/library_checker/benchmarks/comparisons/range-add-build.json
pypy3 -m pytest -q library_codex/verify/fenwick_tree/test_range_add_range_sum.py library_codex/verify/data_structure/test_basic_data_structures.py -k 'range_add or fenwick'
```

[生データ](../../verify/library_checker/benchmarks/comparisons/range-add-build.json)に全70試行の時間・RSS・実行順・hash・環境を保存している。専用testには小配列の全列挙、5000回のlist照合、空区間・末尾・iterator・有理数・巨大整数、表示後の状態保持、記事例、独立bundle、catalogの返り値と計算量を残した。PyPyの関連10件は通過した。公式driverからの依存はなく、無関係な公式ケースの再実行はしていない。

Windows CPython 3.12の`check_changed.py`も、API・catalog・Codon配布・Library Checker提出コードの同期と、関連297件が通過した。10件は環境条件によるskip。全件testは実行していない。PyPyのCodon生成表記差は既存の別件として残している。
