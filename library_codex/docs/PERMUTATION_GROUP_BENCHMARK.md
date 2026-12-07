# 置換群の生成元を1回だけ読む変更

2026-12-07測定。対象は`algorithm/PermutationGroup.py`の`simplify_permutation_subgroup`。

## 変更内容

旧版は生成元を検査するループと、生成元を取り込むループが分かれていた。1回だけ読めるiteratorを渡すと、検査で消費され、恒等置換だけの群を誤って返した。前回の記事ではlistに制限していた。

検査と取り込みを同じループへまとめた。generatorを直接渡せるようになり、全生成元を保存するためのO(K N)領域は不要になる。群の構築方式、list入力に対する代表の順序、signature、返り値は維持する。各置換は取り込み時にコピーし、入力listを変更しない。同じバッファを繰り返しyieldする入力も扱う。

不正な置換はその場で`ValueError`にする。iteratorはその置換まで消費され、巻き戻さない。各置換自体には長さNのlist・tupleなどの列を渡す。

## 比較条件

- 旧版: `e0c572870a5d83cb62fcd8135d6626d6873b23a2`。新版: この記録と同時に保存したsource。正確なsource hashは生データに含める。
- PyPy 7.3.19 / Python 3.11.11、WSL2 Linux、AMD Ryzen 7 3700X、CPU 2へ固定。
- 各条件5回、新しいprocessを直列に起動。旧・新とlist・streamの実行順を固定seedでシャッフルし、事前warmupはしない。
- 同じ入力生成器を使い、生成元の全内容と返却表のhashを照合。新旧とも`ModuleType`へsourceを読み込む。
- 時間は入力生成・必要なlist化・関数呼出しを含み、process起動・source取得・hash計算を除く。JITは含む。RSSはhash計算前までのprocess全体の最大値。
- 旧版へstreamを直接渡すと誤答になるため、streamの比較相手は旧版へ渡す前にlist化する正しい使い方。list条件は新旧ともlist化してから渡す。
- 外部の最速実装との比較やオンライン提出ではない。入力の生成・保持を含む比較で、群アルゴリズム自体の高速化率ではない。

## 時間とメモリ

各5回の中央値。時間は秒、RSSはMiB。

| 入力 | 旧list | 新list | 旧streamをlist化 | 新stream | 旧streamのRSS | 新streamのRSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| N=3、2生成元、500回呼出し | 0.0668 | 0.0661 | 0.0673 | 0.0652 | 81.9 | 81.9 |
| N=36、対称群の2生成元 | 0.1798 | 0.1763 | 0.1804 | 0.1760 | 83.6 | 83.5 |
| N=32、恒等置換10万個 | 0.1383 | 0.1162 | 0.1390 | 0.0817 | 115.4 | 81.2 |
| N=32、回転置換3万個 | 0.0723 | 0.0652 | 0.0712 | 0.0565 | 91.8 | 81.5 |

大量の生成元を順に読み込める場合は、入力の全件保持を避けられる。恒等置換10万個では、正しくlist化する旧版に対して約41%短縮・約34 MiB減。回転置換3万個では約21%短縮・約10 MiB減だった。

今回の4条件ではlist入力の中央値も悪化しなかった。ただし、小入力と生成元2個の差は数ミリ秒で、JITや測定の揺れを含む。対称群の新streamには0.219秒の試行があり、旧streamをlist化した5試行の最大0.189秒より遅かった。全試行・全入力で速くなる保証ではない。既にlistを持っている場合、その領域は解放されない。群構築が支配的な入力ではstream化による大きな効果を期待できず、保守的な計算量上界O(K N² + N⁶)も変わらない。

## 正しさと再実行

専用testではNが6以下のrandomな生成元について、list・iterator・generator、末尾省略の両設定を比較する。別のBFS全列挙で生成される群も照合する。空、N=1、不正な途中要素、再走査を拒否する入力、同じバッファをyieldする入力、記事の例、standalone codeも検査する。

```sh
PYTHONPATH=../../outputs/check-deps pypy3 -m pytest -q library_codex/verify/algorithm/test_permutation_group.py
taskset -c 2 pypy3 library_codex/benchmarks/compare_permutation_group.py --repeat 5 --output verify/library_checker/benchmarks/comparisons/permutation-group-stream.json
```

[全80試行・環境・入力とsourceのhash](../../verify/library_checker/benchmarks/comparisons/permutation-group-stream.json)。より鋭い計算量評価と群構築本体の高速化は未実施。
