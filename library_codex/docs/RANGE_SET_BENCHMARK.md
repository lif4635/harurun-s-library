# RangeSetの更新と空き枠回収

整数を半開区間で保持する[RangeSet](articles/ordered_set/RangeSet.md)の更新を比較した。前後の登録値と区間判定の仕様は[qandoriのIntervalSet](https://github.com/qandori/cp-library/blob/6171d5c354fc558cfe1ccbf44c5cd8401133fd24/data_structure/interval_set.hpp)（[CC0-1.0](https://github.com/qandori/cp-library/blob/6171d5c354fc558cfe1ccbf44c5cd8401133fd24/LICENSE)）を参考にした。C++の木は移植せず、既存TreapSetで実装。点のcontainsを保ち、区間の包含はcoversとした。検索は集合との照合のみで、以下はC++版や他者の提出との速度比較ではない。

## PyPyでの比較

2026-12-17、Ryzen 7 3700X、WSL2 Linux 6.18.58.1、PyPy 7.3.16 (Python 3.10.14)。各条件・各版5回、別プロセスで直列に測った中央値。旧版は354c7048d05590152d81e37d5ed20eb731b30e85。乱数seedは121619。初期構築・明示的GC・検算を時間から除き、ピークRSSには初期構築とJITを含む。各対で入力と最終区間列・被覆長・変更数の合計のハッシュ一致を検査した。

| 操作 | 旧版 ms | 採用版 ms | ピークRSS KiB 旧 / 新 |
| --- | ---: | ---: | ---: |
| 登録済みの1点を65,536回追加 | 31.41 | 10.19 | 77,180 / 77,268 |
| 1点削除と再追加を65,536組 | 146.26 | 97.45 | 77,836 / 77,512 |
| ランダムな幅2の削除と左へ1ずらした追加を65,536組 | 3,138.63 | 1,953.41 | 102,844 / 102,776 |
| 65,536区間を1本に結合 | 52.62 | 52.83 | 101,676 / 102,148 |
| 65,536区間を全削除 | 63.89 | 44.99 | 101,744 / 101,692 |
| 65,536区間の中央半分を削除 | 215.76 | 199.23 | 101,700 / 101,664 |

最初の2条件は0以上65,536未満を全登録。3番目は同じ範囲の偶数だけ、残りは0以上131,072未満の偶数だけを登録。包含時の再挿入と削除時の重複区間リストを省いた。複数の区間をまたぐ結合でも先頭を保持して毎回その直後を探す[初案](../../verify/library_checker/benchmarks/comparisons/range-set-updates.json)は全結合が69.16→160.17 msと悪化。後続区間を越えて伸ばすときは先頭も外し、同じ下限から削除する形にした。全結合の差は小さく、速度向上とは判断しない。

## compactを呼ぶ条件

- 131,072本のうち末尾1,024本を残して先頭側を1本に結合。詰め直しは2.01 ms、木の配列長は131,072から1,025。GC後RSSは放置106,292 KiB、回収95,948 KiB。ピークは116,948 / 116,984 KiBで減らない。初案の測定ではGC後の差も約2.4 MiBにとどまり、配列長の比でRSSが下がるわけではない。
- 65,536本から同様に結合後、すぐに奇数を削除して元の本数へ戻すと、再利用197.96 msに対して詰め直し込み228.70 ms。ピークも101,728 / 105,796 KiB。通常更新では自動回収しない。

## 再実行

リポジトリ直下で実行する。採用版の[全試行と測定ソース](../../verify/library_checker/benchmarks/comparisons/range-set.json)と初案はそれぞれ80試行。JSON内のsourcesに両版の実装、sha256にそのハッシュを収録。別の版を測るときは--revisionでコミットを指定できる。

```sh
pypy3 library_codex/benchmarks/compare_range_set.py --repeat 5 --output /tmp/range-set.json
pypy3 -m pytest -q library_codex/verify/ordered_set/test_range_set.py
```
