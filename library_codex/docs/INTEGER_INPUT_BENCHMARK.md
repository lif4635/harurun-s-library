# 整数入力の比較

## 採用範囲

`algorithm/IntegerInput.py`へ`read_ints`を追加した。既存の大規模畳み込みdriverで使うチャンク読み込みを、符号付き整数・list・整数arrayへ一般化している。入力位置を隠すscannerや標準入力の差し替えは導入しない。

大量入力では`read().split()`より速く、ピークメモリも小さかった。一方、1,000個の入力では遅い。大規模畳み込みの符号なし専用readerに対する改善は確認できなかったため、既存driverは変更していない。畳み込み自体の高速化や公式ケース再判定の結果ではない。

## 測定条件

- 2026-12-03測定。PyPy 7.3.19 / Python 3.11.11、WSL2 Linux x86_64、AMD Ryzen 7 3700X。
- 各方式を新しいPyPy processで3回ずつ直列実行し、順序を交互に変えた。時間は中央値。JITの事前warm-upはしない。
- 同じ生成済みファイルを読む。生成、import、旧版sourceの読み込み、結果検査は計測外。ファイルを開いた後の整数列の読み込み・変換を計時する。OSのディスクcacheを消した測定ではない。
- 通常方式は`stream.read().split()`を`map(int, ...)`でlistまたはarrayへ変換する。新方式も同じ出力型で、個数既知の`count=N`を指定した。個数不明時のappend方式の速度は未測定。
- ピークRSSは結果hash計算前の`/proc/self/status`の`VmHWM`。PyPy本体・JIT・importを含むprocess全体の高水位で、整数列だけの使用量ではない。
- 値は`(i * 1234567 + 91) % 998244353`。符号付きケースでは奇数番目を負にする。出力の全要素を入力順に正規化したSHA-256で、別途生成した期待列と一致することを毎回検査した。

## 結果

| 入力・出力 | 個数 | read/split | 新reader | read/splitのRSS | 新readerのRSS |
|---|---:|---:|---:|---:|---:|
| 非負整数・array I | 1,000,000 | 0.2325秒 | 0.0462秒 | 173.3 MiB | 86.3 MiB |
| 符号付き・array q | 1,000,000 | 0.2907秒 | 0.0608秒 | 192.8 MiB | 91.4 MiB |
| 符号付き・list | 1,000,000 | 0.2524秒 | 0.0551秒 | 204.4 MiB | 89.7 MiB |
| 符号付き・list | 1,000 | 0.00029秒 | 0.00618秒 | 79.4 MiB | 80.2 MiB |

RSSも3回の中央値。大入力で約4.6〜5.0倍、小入力では約21倍遅い。短い時間の比率は環境変動の影響が大きいため、少数の整数にも一律で新readerを使う判断にはしない。

非負整数100万個の専用driverは0.0461秒・86.3 MiB。新readerの0.0462秒との差は採否の根拠にできるほど大きくない。負数対応のない用途へ汎用readerを差し込む変更は見送った。

## Dirichlet提出コードへの適用

積・逆元の大きい入力行で既存の`read_ints`を使い、出力も8192要素ずつに分割した。同じ公式最大入力を変更前後で各5回測定し、RSS中央値は積458664 → 215428 KiB、逆元377440 → 225268 KiBになった。これは入出力を合わせた変更の結果で、reader単体の効果ではない。小入力・多数ケースで遅くなった結果も含め、[Dirichletの比較記録](DIRICHLET_BENCHMARK.md)を参照。公開APIは変更していない。

## 再実行

リポジトリ直下からLinux/WSLのPyPyで実行する。workerは逐次起動し、一時入力ファイルは終了時に削除する。

```sh
pypy3 library_codex/benchmarks/compare_integer_input.py --repeat 3 --output verify/library_checker/benchmarks/comparisons/integer-input.json
```

[生データ](../../verify/library_checker/benchmarks/comparisons/integer-input.json)に各回の時間・RSS、実行環境、入力・結果・実装のhashを保存した。旧driverは`beed8a30f30d57ebefd3977289247520b1a4a75e`から取得し、通常module相当の名前空間で読み込む。

## 正しさと対象外

専用testでは全ASCII空白、任意のchunk境界、短いread、符号、末尾改行なし、空列、個数不一致、不正token、大整数、整数arrayの全型コードの境界とoverflowを検査する。ランダムな符号付き列500件は`map(int, split())`と照合する。記事の2例は依存込みstandalone codeだけを使う別processでも実行する。

`prepare_checkpoint.py --profile changed --no-benchmarks`が選んだPyPy回帰検査は237 passed・10 skipped。API・catalog・Library Checker提出コード・Codon配布物の同期と説明監査も成功。新moduleの専用testは16件で、次のcommandでも再実行できる。全ライブラリのfull検査は実施していない。

```sh
pypy3 -m pytest -q library_codex/verify/algorithm/test_integer_input.py
```

CPythonでの速度、オンラインAC、対話入力、一般的な文字列tokenの読み込みは検証・実装対象外。最速PyPy提出との比較済みとはしていない。

## 参照元

[NyaanのPython入力実装](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/unused/python/fastio.py)と同版の`misc/fastio.hpp`を読み、バッファ境界と符号の扱いを比較した。参照版のLICENSEはCC0 1.0。本実装は既存driverからの独立した汎用化で、PyPy専用builderやglobalな入出力置換を移植したものではない。
