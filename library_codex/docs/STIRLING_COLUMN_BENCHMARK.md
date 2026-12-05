# Stirling固定k列の前計算削減

## 変更内容

`combinatorial_series/StirlingNumbers.py`の第一種・第二種の固定k列を変更した。関数名・引数順・先頭の0を含むlist・`upper < column`で空list・素数modと次数の条件は維持する。行のアルゴリズムや共通FPS実装は変更しない。

- `k=0,1,2`では階乗・逆階乗表を作らない。第一種の`k=2`は、階乗を一つずつ更新する漸化式で求める。
- それ以外は`x^k`を外したFPSの必要な`L=upper-k+1`項だけを保持する。
- 係数の倍率`(k+j)!/k!`は連続する整数の積で求める。`upper`までの階乗表を用意しない。

母関数と返り値の関係は[記事](articles/combinatorial_series/StirlingNumbers.md)に示す。出力listは省略しないため、出力を含む領域は引き続き`O(upper)`。一般のkでFPS自体を高速化した変更ではない。

## 条件

- 2026-12-03、WSL2 Linux x86_64、PyPy 7.3.19 / Python 3.11.11。同じホストで1 processずつ実行した。CPU型番・OS・全依存sourceのhashは生データに保存。
- 変更前は`61f8f21b61e63e78dc023520fd145ef472a1d64f`のmodule。両方を`types.ModuleType`へ読み込み、同じ現行FPS依存を使う。
- 各方式・各入力を新しいPyPy processで3回ずつ測定し、順序を交互に変えた。事前warm-upなし。
- 関数呼出しだけを計時する。起動・import・旧source取得・結果のhash計算は計時外。提出コード全体や入出力込みの時間ではない。
- RSSは結果hash計算前の`VmHWM`。runtime・JIT・importを含むprocessの高水位。
- すべての返り値要素を順序付きSHA-256で照合し、新旧・各反復で一致した。これだけを独立した正当性の証明とはせず、小規模の漸化式・対角付近の閉じた式・単独bundle実行を専用testへ残した。

## 結果

以下は`upper=500000`、`mod=998244353`。時間・RSSは各3回の中央値。

| 種類・k | 変更前 | 変更後 | 変更前RSS | 変更後RSS |
|---|---:|---:|---:|---:|
| 第一種・0 | 0.024505秒 | 0.007046秒 | 95.5 MiB | 87.7 MiB |
| 第一種・1 | 0.015994秒 | 0.005626秒 | 95.5 MiB | 84.0 MiB |
| 第一種・2 | 0.025195秒 | 0.008424秒 | 91.7 MiB | 84.2 MiB |
| 第一種・927 | 1.756863秒 | 1.765055秒 | 186.1 MiB | 182.1 MiB |
| 第一種・113367 | 1.718742秒 | 1.767650秒 | 174.0 MiB | 168.9 MiB |
| 第一種・499936 | 0.023907秒 | 0.006569秒 | 99.8 MiB | 84.5 MiB |
| 第一種・500000 | 0.018377秒 | 0.002036秒 | 99.4 MiB | 83.9 MiB |
| 第二種・0 | 0.016164秒 | 0.003377秒 | 95.6 MiB | 87.7 MiB |
| 第二種・1 | 0.027511秒 | 0.009027秒 | 95.5 MiB | 87.8 MiB |
| 第二種・2 | 0.022539秒 | 0.004895秒 | 91.7 MiB | 83.9 MiB |
| 第二種・927 | 1.696080秒 | 1.682417秒 | 186.0 MiB | 182.1 MiB |
| 第二種・113367 | 1.596620秒 | 1.605111秒 | 173.9 MiB | 173.9 MiB |
| 第二種・499936 | 0.020034秒 | 0.003948秒 | 99.6 MiB | 84.1 MiB |
| 第二種・500000 | 0.017351秒 | 0.001564秒 | 99.4 MiB | 84.0 MiB |

小さいkと対角付近で、不要だった前計算・配列を省く効果があった。一方、一般のkはほぼ同等か遅く、第一種・113367では約2.8%遅かった。数%の差にはJIT・実行時変動もあるが、不利な結果として残す。FPS部分の差を解消したとはしない。

追加条件は次のとおり。

| 種類・k・upper・mod | 変更前 | 変更後 | 変更前RSS | 変更後RSS |
|---|---:|---:|---:|---:|
| 第一種・3・32・998244353 | 0.000247秒 | 0.000233秒 | 80.2 MiB | 80.2 MiB |
| 第二種・3・32・998244353 | 0.000259秒 | 0.000235秒 | 80.2 MiB | 80.1 MiB |
| 第一種・2048・4096・1000000007 | 0.115580秒 | 0.118497秒 | 86.9 MiB | 87.1 MiB |
| 第二種・2048・4096・1000000007 | 0.123361秒 | 0.123307秒 | 86.8 MiB | 86.5 MiB |

短時間の小入力の比率は強い判断材料にしない。他のmodでも全面的な速度・メモリ改善ではない。

## 再実行と検査範囲

```sh
pypy3 library_codex/benchmarks/compare_stirling_columns.py --repeat 3 --output verify/library_checker/benchmarks/comparisons/stirling-columns.json
pypy3 -m pytest -q library_codex/verify/combinatorial_series/test_stirling_numbers.py
```

[生データ](../../verify/library_checker/benchmarks/comparisons/stirling-columns.json)は18条件×2方式×3回。元のライブラリ全体のfull検査、公式全ケースの再判定、最新の上位提出との比較、オンライン提出は今回の対象外。[以前の公式比較](STIRLING_BENCHMARK.md)は別のPyPy・測定時点の結果なので、この表と直接比較しない。

`prepare_checkpoint.py --profile changed --no-benchmarks`で選ばれたPyPy回帰検査は247 passed・10 skipped。専用8件、API・catalog・単独提出コード・Codon配布manifestの同期、説明監査、変更moduleの再帰監査を含む。catalogの再生成は423 modules中1件だけだった。性能検査は上記の比較scriptで実施済みなので、汎用benchmarkの重複実行は省いた。

## 2026-12-05の公式再検証

第一種・第二種の行と固定k列の4問題は、source更新後の公式検証結果が古いままだった。PyPy 7.3.19 / Python 3.11.11で全48ケースを再実行し、公式checkerと制限時間内で通過した。各ケースの結果は`verify/library_checker/results/stirling_number_*.json`に保存した。この再検証では実装を追加変更していない。

その後、同じPyPyで4問題の遅かった公式3ケースを各5回、合計60回測定し、すべて公式checkerを通過した。新しいprocessを直列起動し、起動・JIT・入出力を含む。時間はケース別中央値の最大、RSSは全15回の最大値。

| 問題 | 最大中央値 | 最大RSS |
|---|---:|---:|
| 第一種・行 | 0.744秒 | 113.6 MiB |
| 第一種・固定k列 | 1.789秒 | 181.6 MiB |
| 第二種・行 | 0.559秒 | 118.3 MiB |
| 第二種・固定k列 | 1.726秒 | 172.4 MiB |

[公式benchmark一覧](../../verify/library_checker/benchmarks/README.md)と各JSONを更新し、sourceとの不一致を解消した。上記の同一条件による新旧比較と、公式提出コード全体の反復測定は別の記録として扱う。旧記録とはPyPyの版も異なるため、この更新だけで速度向上を主張しない。4問題の実装は今回変更していない。

```sh
pypy3 library_codex/benchmarks/official_benchmark.py stirling_number_of_the_first_kind stirling_number_of_the_first_kind_fixed_k stirling_number_of_the_second_kind stirling_number_of_the_second_kind_fixed_k --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```

## 参照

maspypy/libraryの`ede5df59c235e19937893bff5fc59c6f94aa06d4`にある[第一種](https://github.com/maspypy/library/blob/ede5df59c235e19937893bff5fc59c6f94aa06d4/seq/famous/stirling_number_1.hpp)・[第二種](https://github.com/maspypy/library/blob/ede5df59c235e19937893bff5fc59c6f94aa06d4/seq/famous/stirling_number_2.hpp)で、先頭の`x^k`を外す母関数の形を照合した。確認した版のREADME・file一覧には明示的なLICENSEを見つけられなかったため、コードの転載はしていない。変更は既存Python実装と係数の式から独立に行った。
