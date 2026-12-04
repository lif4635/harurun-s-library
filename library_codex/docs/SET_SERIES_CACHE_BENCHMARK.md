# 集合冪級数の合成で変換を再利用する

## 採用範囲

`bitwise_convolution/SetFunction.py`の`compose_egf`で、同じ入力ブロックの次数付きzeta変換を再利用する。`compose`と`set_series_composition`もこの処理を使う。引数・返り値・公開APIは変更しない。

- 合成中に繰り返し使う右辺の変換だけを保存する。
- 一度しか使わない最大ブロックは保存しない。
- cacheは一回の呼出し内のローカル変数で、classの常駐状態にはしない。別の入力・法・次回の呼出しへ持ち越さない。
- 通常の部分集合畳み込み、exp、log、power projectionにはcacheを使わない。

時間は引き続き`O(n² 2^n)`、作業領域は`O(n 2^n)`。同じ計算量で定数倍を減らす変更であり、追加の一時配列と時間の交換になる。

## 比較条件

- 2026-12-05、WSL2 Linux x86_64、Ryzen 7 3700X、PyPy 7.3.19 / Python 3.11.11。
- 変更前は`d4f35dffcb93c4bcb0673928aad1f06760d793b4`のSetFunction。`benchmarks/baselines/set_function_cache.py`に固定し、実験実装もこの固定版を継承する。現行実装への追従で比較対象が変わらない。
- 各条件・各方式を新しいPyPy processで3回ずつ、順序を交互にして直列実行。事前warm-upなし。CPU affinityやOS負荷の隔離は行っていない。
- 全入力・出力のSHA-256を照合する。通常importを全方式で使い、入力生成・import・hash計算を計時から除外する。演算とJITを含む時間で、入出力込みの提出時間ではない。
- RSSは演算直後のprocess高水位。入力生成・入力hash計算・runtimeを含み、出力hash計算前に取得する。
- `mod=998244353`。8・16・18・20要素の集合、すなわち長さ256・65536・262144・1048576の配列を使う。denseは一様乱数、sparseは単要素集合にだけ非零係数を持つ入力。
- `compose`行の測定対象は`compose_egf`、`project`は`transpose_compose_egf`。公開`compose`のTaylor shiftや`power_projection`の末尾の係数変換は計時対象外。`multiply`は通常の部分集合畳み込み。

## 結果

時間・RSSは各3回の中央値。EGF合成は次のとおり。

| 要素数・入力 | 変更前 | 採用実装 | 変更前RSS | 採用実装RSS |
|---|---:|---:|---:|---:|
| 8・dense | 0.0173秒 | 0.0163秒 | 80.3 MiB | 80.4 MiB |
| 16・dense | 0.2080秒 | 0.1582秒 | 104.7 MiB | 103.6 MiB |
| 18・dense | 0.9887秒 | 0.7304秒 | 142.7 MiB | 156.0 MiB |
| 20・dense | 4.6389秒 | 3.2441秒 | 305.1 MiB | 410.8 MiB |
| 8・sparse | 0.0174秒 | 0.0169秒 | 80.5 MiB | 80.5 MiB |
| 16・sparse | 0.1976秒 | 0.1477秒 | 105.3 MiB | 100.8 MiB |
| 18・sparse | 0.9439秒 | 0.6666秒 | 134.0 MiB | 155.9 MiB |
| 20・sparse | 4.4346秒 | 3.0877秒 | 301.9 MiB | 402.9 MiB |

16〜20要素では約24〜30%短縮した。一方、20要素のRSSは約101〜106 MiB増えた。高速化を優先して採用するが、メモリ削減ではない。8要素の差は1ミリ秒程度であり、小入力まで大幅に速いとは扱わない。

cacheを使わない演算にも共通処理の分離が影響しないか測定した。

| 演算・要素数・入力 | 変更前 | 採用実装 |
|---|---:|---:|
| multiply・18・dense | 0.5805秒 | 0.5755秒 |
| multiply・18・sparse | 0.5367秒 | 0.5503秒 |
| multiply・20・dense | 2.1863秒 | 2.2384秒 |
| multiply・20・sparse | 2.1658秒 | 2.1276秒 |
| project・16・dense | 0.1679秒 | 0.1765秒 |
| project・18・dense | 0.7792秒 | 0.7572秒 |
| project・20・dense | 3.5560秒 | 3.5012秒 |
| project・20・sparse | 3.4384秒 | 3.4517秒 |

通常multiplyの18要素sparseは約2.5%、20要素denseは約2.4%遅かった。転置合成の16要素denseは約5.1%遅かった。反対方向の差もあり、JITと実行時変動を含むためこの小差から改善を主張しない。cache未使用の演算にも常にゼロ負担であるとは保証しない。

全216回で対応する入出力hashが一致した。追加メモリの削減、とくに最後の最大段へ進む前に不要なcacheを解放する方法は今後の測定候補として残る。

## 不採用案

`benchmarks/experiments/set_series_cache.py`に比較用実装を残す。

- `right`: 合成と転置合成の両方で右辺を保存する実験。合成は採用したが、転置側は小さい入力で悪化し、大きな入力の短縮幅も小さいため今回は採用しない。
- `prefix`: 右辺に加え、各段の左辺prefixの変換も保存する。小さい段へ切り出す配列コピーが必要になり、右辺だけの案より遅かったため採用しない。

20要素denseのEGF合成は`right`が3.2238秒、`prefix`が3.7268秒。転置合成の`right`は20要素denseで3.5560秒から3.2951秒へ短縮したが、8要素denseでは0.0168秒から0.0192秒、16要素denseでは0.1679秒から0.1736秒へ悪化した。採用実装のローカルcacheと実験classのcacheは保持方法が異なり、同じ実行時間とは扱わない。

## 再実行

```sh
pypy3 -m library_codex.benchmarks.compare_set_series_cache --sizes 8 16 18 --repeat 3 --output verify/library_checker/benchmarks/comparisons/set-series-cache.json
pypy3 -m library_codex.benchmarks.compare_set_series_cache --sizes 20 --repeat 3 --output verify/library_checker/benchmarks/comparisons/set-series-cache-large.json
pypy3 -m pytest -q library_codex/verify/convolution/test_set_function.py library_codex/verify/convolution/test_set_series_cache.py
```

生データは[8〜18要素](../../verify/library_checker/benchmarks/comparisons/set-series-cache.json)と[20要素](../../verify/library_checker/benchmarks/comparisons/set-series-cache-large.json)。環境、各回の時間・RSS、入出力hash、比較sourceのhashを含む。sourceRevisionは測定時のHEADで、未commitの採用実装はsourceHashesで特定する。

## 検査

`prepare_checkpoint.py --profile changed --no-benchmarks`はPyPyで277 passed・10 skipped。独立した集合分割DPとの照合、法2・6でのEGF、負の係数、空の微分係数列、繰り返し呼出し・入力や法の変更、非零定数項を持つ通常合成、単純な部分集合畳み込みで作る既知解のstandalone実行を含む。

API・catalog・単独提出コード・Codon配布manifestの同期、説明監査、変更moduleの再帰監査も成功。catalogは423 modules中3件だけ再生成した。全体full検査とCodon実機の対応拡張は行っていない。性能は上記の専用比較で検査したため、汎用benchmarkの重複実行は省いた。

SetFunctionを含むLibrary Checkerの8問を、公式version `1814c4e5205517e368bb57a8d1127eb961cfeaae`の全144ケースで再検証し、すべて通過した。合成だけでなく、AND・XOR・部分集合畳み込み、exp・log、power projection、彩色多項式を含む。

`polynomial_composite_set_power_series`は遅かった公式3ケースを各5回再測定した。起動・JIT・入出力を含む単独提出コードの中央値は3.450・3.527・3.530秒、全15回の最大RSSは444.8 MiB。各回を公式checkerで確認した。[公式生データ](../../verify/library_checker/benchmarks/polynomial_composite_set_power_series.json)に保存した。以前の記録はPyPyの版が違うため、新旧の速度比には使わない。

```sh
pypy3 library_codex/tools/check_library_checker.py test bitwise_and_convolution bitwise_xor_convolution chromatic_polynomial exp_of_set_power_series log_of_set_power_series polynomial_composite_set_power_series power_projection_of_set_power_series subset_convolution --official /home/harurun/.cache/harurun-library-checker/problems
pypy3 library_codex/benchmarks/official_benchmark.py polynomial_composite_set_power_series --official /home/harurun/.cache/harurun-library-checker/problems --repeat 5 --slowest 3
```

## 参照

maspypy/libraryの[集合冪級数の合成](https://github.com/maspypy/library/blob/ede5df59c235e19937893bff5fc59c6f94aa06d4/setfunc/sps_composition.hpp)で、入力ブロックと各段の左辺の変換を再利用する構成を確認した。参照版のfile一覧には明示的なLICENSEを見つけられなかったため、C++コードの転載はしていない。既存のPython実装の変換処理から独立に実装した。C++上位提出との実行時間比較やオンライン提出は行っていない。
