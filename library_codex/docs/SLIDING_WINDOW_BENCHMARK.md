# 固定幅の区間の最小値・最大値とその位置

[使い方](articles/sequence_structure/SlidingWindowMinimum.md) · [測定スクリプト](../benchmarks/compare_sliding_window.py) · [実装と全測定値](../../verify/library_checker/benchmarks/comparisons/sliding-window.json)

2026-12-20、Ryzen 7 3700X、WSL2、PyPy 7.3.16（Python 3.10.14）。長さ 100 万の整数リスト。各条件で 2 実装を各 5 回、新しいプロセスで順番を入れ替えて実行。入力生成と照合を除く処理時間（ms）とプロセス全体のピーク RSS（MiB）の中央値。JIT は計測に含む。

| 入力・出力 | 幅 | 比較対象 ms / MiB | 今回 ms / MiB |
| --- | ---: | ---: | ---: |
| 乱数・最小値 | 512 | 74.00 / 121.0 | 41.04 / 118.9 |
| 昇順・最小値 | 65536 | 81.96 / 146.5 | 21.11 / 119.0 |
| 降順・最小値 | 65536 | 40.42 / 128.7 | 19.29 / 119.1 |
| 8 種類・最小値 | 512 | 59.90 / 122.7 | 31.78 / 117.0 |
| 幅 1・最小値 | 1 | 57.10 / 130.1 | 3.42 / 119.0 |
| 全体・最小値 | 1000000 | 27.97 / 119.0 | 2.82 / 119.0 |
| 乱数・最大値 | 512 | 86.16 / 145.0 | 41.08 / 119.0 |
| 8 種類・最小の右端 | 512 | 92.44 / 117.6 | 34.67 / 117.1 |
| 8 種類・最小の左端 | 512 | 98.50 / 117.6 | 36.91 / 117.0 |

- 最小値は [36a2946](https://github.com/lif4635/harurun-s-library/blob/36a2946451ea15dee4ab38f627a5d693afcdcf6f/library_codex/sequence_structure/SlidingWindowMinimum.py) と比較。従来の入力コピーと定期的な候補列の切り詰めをやめ、添字を固定長の配列に循環させた。
- 最大値の比較対象は入力と結果の符号を反転して従来の最小値を使う方法。位置は `collections.deque` で候補を保持する実装と比較。どちらも旧版に専用関数はない。
- 乱数は非負の 30 ビット整数。8 種類の入力は 0 から 7。各条件で全実行の入力・出力の SHA-256 が一致。短い列は別途、各区間を直接調べた結果と照合した。
- [幅が列全体のときも候補を保存する案](../../verify/library_checker/benchmarks/comparisons/sliding-window-full-width.json) は 28.11 → 28.54 ms で改善がなかった。返すのは 1 要素だけなので、採用版では最良の添字だけを更新する。幅 1 では入力の複製か全添字の列を返す。
- 幅が大きく候補が少ない場合も、通常の窓では幅ぶんの領域を確保する。短い列や、要素の比較自体が重い場合の速度は未測定。

## 再測定

リポジトリ直下で実行する。測定した版を後から指定する場合は `--revision` にコミットを渡す。比較元のコミットもローカルに必要。

```sh
pypy3 library_codex/benchmarks/compare_sliding_window.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/sliding-window.json
```
