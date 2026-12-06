# Dirichlet積と除算の検証

`number_theory/MultiplicativeFunctions.py`の`dirichlet_multiply`と`dirichlet_divide`は、商集合の各位置までの累積和を受け取り、同じ位置での積・商の累積和を返す。数列の乗法性は不要。既存のAPIを保ち、整数・Fraction・法付き整数を扱う。

## 区間分割

[公式のDirichlet積の実装](https://github.com/yosupo06/library-checker-problems/blob/1814c4e5205517e368bb57a8d1127eb961cfeaae/number_theory/dirichlet_convolution_and_prefix_sums/sol/correct.cpp)の区間分割を使う。対角項と1を含む項は別に集計し、残りはa<bとして、商N/zに対する寄与を2通りに分ける。

- b≤zの場合: 組(a,b)の寄与は、商の値がab以上、N/b以下となる範囲へ足す。差分配列へ始点・終点だけを書き込む。
- b>zの場合: zとaを固定し、bがmax(a,z)より大きく、N/(az)以下になる範囲を累積和の差でまとめる。

前者の反復回数は次の和で抑えられる。

$$
\sum_{b\le\sqrt N}\min\left(b,\frac{N}{b^2}\right)=O(N^{2/3}).
$$

後者も、zごとの反復回数を合計すると同じオーダーになる。

$$
\sum_{z\le\sqrt N}\min\left(\sqrt{\frac Nz},\frac{N}{z^2}\right)=O(N^{2/3}).
$$

除算では除数の最初の値を1に正規化し、商の小さい位置から答えを復元する。上の区間加算は既に求めた係数だけで行え、累積和の差も現在より小さい位置しか参照しない。最後に正規化の逆数を掛ける。再帰は使わない。

積・除算はともに`O(N^(2/3))`回の算術演算、`O(sqrt(N))`追加メモリ。除算には逆元計算1回が加わる。以前の`O(N^(2/3) log(N+2))`の処理から、列挙範囲を減らした。Pythonの巨大整数・Fractionでは、算術1回の時間も値の桁数に依存する。

## 変更前の公式記録

公式revision `1814c4e5205517e368bb57a8d1127eb961cfeaae`の積24ケース、逆元25ケースをすべて通過した。Nの上限は10¹²、時間制限はそれぞれ30秒。依存込みの単独コードをPyPyで実行し、公式checkerで照合した。オンライン提出はしていない。

全件検証で遅かった各3ケースを5回ずつ、毎回新しいprocessで逐次測定した。PyPy 3.10.14 / 7.3.16、Ryzen 7 3700X、WSL Linux。起動・JIT・入出力を含み、実行順を混ぜている。

| 問題 | 測定3ケース中で最も遅い中央値 | 15回中の最大RSS |
| --- | ---: | ---: |
| Dirichlet積と累積和 | 22.076秒 | 458472 KiB（約448 MiB） |
| Dirichlet逆元と累積和 | 16.870秒 | 335616 KiB（約328 MiB） |

30回すべて公式checkerを通過した。メモリ上限は強制していない。公式全ケースを5回ずつ測ったわけではない。

- 積: [変更前の各回の時間・RSS・入力とsourceのhash](https://github.com/lif4635/harurun-s-library/blob/f845a950e772420447f92c577fa92ef1e353d1f4/verify/library_checker/benchmarks/dirichlet_convolution_and_prefix_sums.json)
- 逆元: [変更前の各回の時間・RSS・入力とsourceのhash](https://github.com/lif4635/harurun-s-library/blob/f845a950e772420447f92c577fa92ef1e353d1f4/verify/library_checker/benchmarks/dirichlet_inverse_and_prefix_sums.json)

本文に残っていた古い13.340秒・10.786秒を、変更前のJSONに保存されている値へ訂正した。この公式記録と以下の新しいPyPyでの計測は直接速度比較しない。

## 変更前との比較

変更前のcommit `1c37897b35ed108a1dd406ebd2c994a53dcafdf8`と比較した。法998244353、乱数seed32178で同じ商集合の累積和を作り、除数の最初の値を1に固定した。入力準備後の演算だけを計時し、毎回新しいPyPy processで各3回、実行順を混ぜている。

| 演算 | N | 変更前の中央値 | 変更後の中央値 |
| --- | ---: | ---: | ---: |
| 積 | 10¹⁰ | 2.027秒 | 0.480秒 |
| 除算 | 10¹⁰ | 0.527秒 | 0.437秒 |
| 積 | 10¹² | 30秒で打ち切り | 12.942秒 |
| 除算 | 10¹² | 12.782秒 | 10.631秒 |

打ち切りは入力準備を含むworker全体の制限で、演算だけの時間ではない。旧実装の積10¹²は1回で打ち切り、その条件の反復を停止した。速度の倍率や新旧の答えの一致は、この条件では主張しない。他の条件では、完走した新旧の答えがすべて一致した。公式ケースの検証・入出力込みの測定とは別の比較である。

[各回の値・打ち切り・答えのhash](../../verify/library_checker/benchmarks/comparisons/dirichlet.json)を保存している。スクリプトは各試行の直後に記録を保存し、途中で停止しても終了済みの測定が残る。

この古い比較scriptは旧sourceを通常のdictへ`exec`しており、現行側の通常importとはPyPyの最適化条件が揃っていない。上の新旧倍率を今後の性能判断には使わない。後述の比較では、両側を同じ`types.ModuleType`へ読み込む。

## 補正量の一括計算

2026-12-05、`f845a950e772420447f92c577fa92ef1e353d1f4`を基準に定数倍を比較した。API・区間分割・計算量・保持配列数は変えない。

区間加算の終端で引く補正量を、内側の反復で毎回足して剰余を取る処理から、既存の累積和で一度だけ求める処理へ置き換えた。a・bは累積和、da・dbはその差分、sは現在の反復上限とする。

$$
\sum_{y=2}^{s}(da_x\,db_y+db_x\,da_y)
=da_x(b_s-b_1)+db_x(a_s-a_1).
$$

積では入力の累積和、除算では既に復元した範囲の累積和を使う。空の反復ではs=1となり、同じ式が0を返す。追加の前計算・配列・再帰は不要。

除算では、もう一方の集計ループの剰余も4項ごととループ末尾にまとめた。法が2の30乗以下なら、正規化済みの累積和の差を使う4項の和は符号付き64bitに収まる。より大きい法でもPythonの多倍長整数を使い、答えを切り捨てない。法なしの処理は剰余を取らない。法なしの除算で厳密な有理数が必要なら、従来どおり`Fraction`の表を渡す。整数の表を渡した場合の逆元は現状`1 / divisor[1]`による浮動小数であり、この変更ではそこを修正していない。

$$
(m-1)+8(m-1)^2<2^{63}\qquad(1\le m\le 2^{30}).
$$

積の集計ループにも同じ剰余間引きを入れる案は、測定で有利な条件が安定しなかったため採用しない。

### 比較条件

- WSL2 Linux x86_64、Ryzen 7 3700X、PyPy 7.3.19 / Python 3.11.11。
- 各試行を新しいprocessで直列実行し、方式の順序を交互にする。warm-up、CPU affinity、OS負荷の隔離は行わない。
- 固定seedの同じ商集合の累積和、法998244353を使う。全入力・全出力・読み込んだsourceのSHA-256を保存して照合する。
- 演算とJITだけを計時する。Gitからの旧source取得、module読込、入力生成、hash計算、入出力は計時外。RSSは演算直後の高水位で、入力生成と入力hash計算を含む。
- 基準版を含むGit履歴が必要。比較対象は固定revisionから構成し、現行sourceの変更で基準が動かない。履歴のない配布コピーでは過去候補のpytestだけをskipし、現行実装と単純解の検査は実行する。

### 比較案

- `direct`: 大きい商の添字をz*xから直接求める。
- `float`: `direct`に加え、既存の安全な範囲付き浮動小数除算を使う。
- `batched`: 添字と補正量は元のまま、剰余だけ4項ごとへ変更する。
- `prefix`: 補正量を累積和から一括計算する。
- `prefix_batch`: `prefix`に加え、積と除算の集計ループの剰余を4項ごとにする。
- `selected`: `prefix`に加え、除算の集計ループだけ剰余を4項ごとにする。採用した組合せ。

[添字3案](../../verify/library_checker/benchmarks/comparisons/dirichlet-indices.json)・[同じ3案の最大入力](../../verify/library_checker/benchmarks/comparisons/dirichlet-indices-large.json)・[剰余のみ](../../verify/library_checker/benchmarks/comparisons/dirichlet-reductions.json)・[累積和との組合せ](../../verify/library_checker/benchmarks/comparisons/dirichlet-prefix.json)に、各3回の結果を残す。初期の記録のrunner hashは候補を追加する前のscriptを示す。各variantのsource hashは固定基準からの変換内容を示し、以降の候補追加では変わらない。

```sh
pypy3 library_codex/benchmarks/compare_dirichlet_indices.py --sizes 100000000 10000000000 1000000000000 --variants baseline direct float --repeat 3
pypy3 library_codex/benchmarks/compare_dirichlet_indices.py --sizes 100000000 10000000000 1000000000000 --variants baseline batched --repeat 3
pypy3 library_codex/benchmarks/compare_dirichlet_indices.py --sizes 100000000 10000000000 1000000000000 --variants baseline prefix prefix_batch --repeat 3
pypy3 library_codex/benchmarks/compare_dirichlet_indices.py --sizes 10000 10000000000 1000000000000 --variants baseline selected --repeat 5 --output verify/library_checker/benchmarks/comparisons/dirichlet-selected.json
```

### 採用版の5回比較

時間・RSSは各5回の中央値。Nは元の数列の上限で、入力listの長さは商の種類数に相当する約2√N。

| 演算・N | 変更前 | 採用版 | 変更前RSS | 採用版RSS |
|---|---:|---:|---:|---:|
| 積・10⁴ | 0.001134秒 | 0.001146秒 | 80.8 MiB | 81.0 MiB |
| 除算・10⁴ | 0.001232秒 | 0.001207秒 | 80.9 MiB | 81.1 MiB |
| 積・10⁸ | 0.046104秒 | 0.043998秒 | 84.8 MiB | 85.1 MiB |
| 除算・10⁸ | 0.047736秒 | 0.049977秒 | 85.2 MiB | 85.4 MiB |
| 積・10¹⁰ | 0.417152秒 | 0.380704秒 | 104.2 MiB | 104.3 MiB |
| 除算・10¹⁰ | 0.396778秒 | 0.341942秒 | 104.2 MiB | 104.3 MiB |
| 積・10¹² | 12.346453秒 | 12.046315秒 | 264.1 MiB | 264.1 MiB |
| 除算・10¹² | 10.316678秒 | 8.929785秒 | 264.1 MiB | 264.1 MiB |

除算の大きい2条件は約13〜14%短縮した。一方、10⁸の除算は約2.2ミリ秒、約4.7%遅くなった。10¹²の積の短縮は約2.4%に留まり、試行ごとの変動もある。すべてのサイズで速くなる変更や、大規模な積の10秒切りとは扱わない。RSSはほぼ同等だった。

[5回比較](../../verify/library_checker/benchmarks/comparisons/dirichlet-selected.json)と[10⁸の追加比較](../../verify/library_checker/benchmarks/comparisons/dirichlet-selected-mid.json)に生データを保存した。候補試験を合わせた224回すべてで、対応する全入力・出力hashが一致した。採用sourceの改行正規化後のhashは、測定した`selected`と一致する。

直接添字の案は10¹²の積が12.009 → 12.380秒、浮動小数除算も使う案は12.709秒となり、不採用。除算では直接添字が10.519 → 10.062秒だったが、今回の採用案の方を選んだ。累積和と剰余間引きを積にも併用すると、10¹⁰では累積和だけの0.375秒に対して0.419秒となったため、積には剰余間引きを加えない。これらは各候補試験内での比較であり、別々に実行した表同士から速度比を出さない。

```sh
pypy3 library_codex/benchmarks/compare_dirichlet_indices.py --sizes 100000000 --variants baseline selected --repeat 5 --output verify/library_checker/benchmarks/comparisons/dirichlet-selected-mid.json
```

## 独立した検査

専用テストは、通常の整数添字で全組を足す単純解と比較する。平方数・立方数の前後、ランダム列、疎な列、零列、単位元、積からの復元、交換法則、入力非破壊、異なるN・法の拒否を含む。Fraction、法1・6・998244353・70bit超の法、逆元を持たない除数も確認する。

catalogの単独コードでも、約数個数の累積和と除算による復元を実行する。記事では、同じ表を使うMöbius関数の累積和も示す。

2026-12-05の変更では、現行版と6候補を単純な約数列挙で照合する専用testを追加した。正負の大きい係数、法1・6・998244353・2の30乗・70bit超、Fraction、積からの復元、入力非破壊を含む。`prepare_checkpoint.py --profile changed --no-benchmarks`はPyPyで259 passed・10 skipped。API・catalog・単独提出コード・Codon配布manifestの同期、説明監査、28関数の再帰監査も成功した。catalogの再生成は423 modules中1件。全体full検査とCodon実機の対応追加は行っていない。

更新後の単独提出コードは、同じ公式revisionのDirichlet積24ケース・逆元25ケースをすべて通過した。同じmoduleを含む乗法的関数の総和の通常版30ケース・large版20ケースも再検証し、計99ケースすべて公式checkerと各問題の時間制限内で通過した。総和アルゴリズム自体は変更していない。

## 2026-12-05の公式反復測定

PyPy 7.3.19 / Python 3.11.11で、全件検証の遅かった各3ケースを5回ずつ測定した。起動・JIT・入出力を含む、新しいprocessの直列実行。30回すべて公式checkerを通過した。

| 問題 | ケース別中央値の最大 | 15回中の最大時間 | 15回中の最大RSS |
|---|---:|---:|---:|
| Dirichlet積 | 11.829秒 | 12.296秒 | 448.5 MiB |
| Dirichlet逆元 | 9.563秒 | 10.021秒 | 369.8 MiB |

- [積の生データ](https://github.com/lif4635/harurun-s-library/blob/983be3210175f00da93a373e760b6e62fc5800cd/verify/library_checker/benchmarks/dirichlet_convolution_and_prefix_sums.json)
- [逆元の生データ](https://github.com/lif4635/harurun-s-library/blob/983be3210175f00da93a373e760b6e62fc5800cd/verify/library_checker/benchmarks/dirichlet_inverse_and_prefix_sums.json)

逆元の最大中央値は10秒を下回ったが、全試行10秒未満ではない。先の全件検証にも10.313秒のケースがある。積の10秒切りも残件。メモリ制限は強制していない。

変更前の公式記録とはPyPyの版・選択ケース・実行時期が異なるので、22.076秒や16.870秒との比を本変更の高速化率とは扱わない。採否には同一条件で行った前掲の新旧比較を使う。C++上位提出との比較・オンライン提出は実施していない。

## 商の領域によるループ分割

2026-12-06、前日の採用版`983be32`に相当する`selected`を基準に、残っていた直接添字との併用を調べた。実装とAPIの互換性を維持し、追加配列は作らない。外部実装の新たな移植ではなく、既存の整数商の式を整理した変更。

内側で使う商は次の等式を満たす。

$$
u=\left\lfloor\frac{\lfloor N/z\rfloor}{x}\right\rfloor
=\left\lfloor\frac{N}{zx}\right\rfloor.
$$

Sを整数平方根、Lを元の反復上限として、反復を次のTで分ける。

$$
S=\lfloor\sqrt N\rfloor,\qquad
T=\min\left(L,\left\lfloor\frac{\lfloor N/z\rfloor}{S+1}\right\rfloor\right).
$$

- xがT以下ならuはSより大きく、表の添字は`size - z*x`。この領域では内側の整数除算2回と商の大小分岐を省く。
- 残りではuがS以下なので、`value // x`がそのまま添字になる。
- 除算の剰余は引き続きxの4項ごとと全反復後に取る。分割をまたいでも間引きの位置は変わらない。

`selected_direct`は商の大小分岐を残し、除算の二度目の整数除算だけを積へ変える案。各5回の比較では、N=10¹²が10.093 → 9.988秒、N=10¹⁰が0.368 → 0.379秒で、改善は小さく条件によって逆転した。これは採用せず、積・除算の両方を2領域に分ける`selected_split`を採用した。

### 同条件での5回比較

時間・RSSは各5回の中央値。環境と計時範囲は前掲と同じ。新しいprocessを直列に起動し、2案の順序を交互にする。法998244353、同じ固定seedと全入力・出力hashの照合を使う。過去の別の実行との比ではなく、今回の組の中だけで比較する。

| 演算・N | 分割前 | 分割後 | 分割前RSS | 分割後RSS |
|---|---:|---:|---:|---:|
| 積・10⁴ | 0.001155秒 | 0.001147秒 | 83328 KiB | 84616 KiB |
| 除算・10⁴ | 0.001248秒 | 0.001296秒 | 83160 KiB | 84800 KiB |
| 積・10⁸ | 0.048442秒 | 0.046650秒 | 87360 KiB | 88908 KiB |
| 除算・10⁸ | 0.062022秒 | 0.057931秒 | 88016 KiB | 89180 KiB |
| 積・10¹⁰ | 0.433219秒 | 0.377602秒 | 116188 KiB | 116520 KiB |
| 除算・10¹⁰ | 0.365893秒 | 0.370869秒 | 107140 KiB | 117116 KiB |
| 積・10¹² | 13.362763秒 | 11.431490秒 | 270684 KiB | 272044 KiB |
| 除算・10¹² | 10.057657秒 | 9.382372秒 | 270716 KiB | 272060 KiB |

N=10¹²の積は約14.5%、除算は約6.7%短縮した。一方、N=10¹⁰の除算は約1.4%遅く、RSSも約9.7 MiB増えた。10⁴の除算も約0.05ミリ秒遅い。保持配列数は同じでもprocess全体のRSSは同じとは限らず、全入力での高速化・省メモリ化とは扱わない。

- [直接添字を併用した30回](../../verify/library_checker/benchmarks/comparisons/dirichlet-combined-indices.json)
- [ループ分割の60回](../../verify/library_checker/benchmarks/comparisons/dirichlet-split-loops.json)
- [小さい入力の20回](../../verify/library_checker/benchmarks/comparisons/dirichlet-split-small.json)

110回すべてで対応する全入力・全出力hashが一致した。候補追加前に測った直接添字の記録は、その時点のrunner hashを保存している。各variantは同じ固定revisionから作るため、既存候補のsource hashは変わらない。採用sourceの改行正規化後のhashは、測定した`selected_split`と一致する。

専用testには両候補と単純な約数列挙との照合、平方根をまたぐ商の添字の照合を追加した。後者は小さいNの列挙と10¹⁹付近までの境界・乱数を含み、巨大な表を確保せず添字の式を検査する。`prepare_checkpoint.py --profile changed --no-benchmarks`は262 passed・10 skipped。catalogは423 modules中1件を再生成し、API・bundle・Codon manifestの同期、説明監査、28関数の再帰監査も成功した。full検査・Codon実機の対応追加は行っていない。

単独提出コードは積24・逆元25・乗法的関数の総和30・同large版20の公式99ケースを再検証し、すべてcheckerと各問題の時間制限内で通過した。総和アルゴリズムは変更していない。オンライン提出は行っていない。

```sh
pypy3 library_codex/benchmarks/compare_dirichlet_indices.py --sizes 100000000 10000000000 1000000000000 --operations divide --variants selected selected_direct --repeat 5 --output verify/library_checker/benchmarks/comparisons/dirichlet-combined-indices.json
pypy3 library_codex/benchmarks/compare_dirichlet_indices.py --sizes 100000000 10000000000 1000000000000 --variants selected selected_split --repeat 5 --output verify/library_checker/benchmarks/comparisons/dirichlet-split-loops.json
pypy3 library_codex/benchmarks/compare_dirichlet_indices.py --sizes 10000 --variants selected selected_split --repeat 5 --output verify/library_checker/benchmarks/comparisons/dirichlet-split-small.json
```

### 単独提出コード同士の比較

演算部分だけでなく、`983be32`に保存した提出コードと、作業中のsourceから生成した提出コードを同じ公式`max_03`で各5回比較した。2問題×新旧2案×5回の20回を、新しいPyPy processで直列実行し、順序を交互にした。起動・JIT・入出力込みの比較で、全20回が公式checkerと時間制限を通過し、問題ごとの出力hashも一致した。

| 問題 | 分割前の中央値 | 分割後の中央値 | 分割前RSS中央値 | 分割後RSS中央値 |
|---|---:|---:|---:|---:|
| Dirichlet積 | 13.359秒 | 12.161秒 | 443712 KiB | 458748 KiB |
| Dirichlet逆元 | 10.343秒 | 9.734秒 | 378528 KiB | 377596 KiB |

この入力では積が約9.0%、逆元が約5.9%短縮した。積のRSS中央値は約14.7 MiB増えた。5回中の最大RSSも457120 → 458804 KiBと約1.6 MiB増えており、省メモリ化ではない。逆元の最大RSSは378636 → 377676 KiB。入力や実行ごとのばらつきがあるため、すべての公式ケースでこの比率になるとは扱わない。

[全20回とsource・入力・出力・checkerのhash](../../verify/library_checker/benchmarks/comparisons/dirichlet-split-standalone.json)を保存した。分割後側のsource hashは、この時点の公式全件検証・反復測定の単独コードとも一致する。

`compare_official_versions.py`は他の問題でも、保存済みの提出コードと作業中のsourceを比較できる。`--base`を含むGit履歴と生成済み公式ケースが必要。現行側は実行時の作業treeから生成されるので、過去の結果を再現するときは対象版へ戻した別checkoutで実行する。計時の途中でも、完了した各試行と`complete: false`を保存し、最後に`true`へ変える。

```sh
pypy3 library_codex/benchmarks/compare_official_versions.py dirichlet_convolution_and_prefix_sums dirichlet_inverse_and_prefix_sums --base 983be3210175f00da93a373e760b6e62fc5800cd --official /path/to/library-checker-problems --case max_03 --repeat 5 --output verify/library_checker/benchmarks/comparisons/dirichlet-split-standalone.json
```

### 2026-12-06のループ分割後の公式反復測定

更新後の全件検証で遅かった各3ケースを5回ずつ、単独提出コードで直列測定した。起動・JIT・入出力を含み、30回すべて公式checkerを通過した。

| 問題 | ケース別中央値の最大 | 15回中の最大時間 | 15回中の最大RSS |
|---|---:|---:|---:|
| Dirichlet積 | 12.101秒 | 12.876秒 | 448.2 MiB |
| Dirichlet逆元 | 9.681秒 | 10.037秒 | 369.8 MiB |

- [積のこの時点の生データ](https://github.com/lif4635/harurun-s-library/blob/4033719eaae126f77527fd508d14bcaaecaf0363/verify/library_checker/benchmarks/dirichlet_convolution_and_prefix_sums.json)
- [逆元のこの時点の生データ](https://github.com/lif4635/harurun-s-library/blob/4033719eaae126f77527fd508d14bcaaecaf0363/verify/library_checker/benchmarks/dirichlet_inverse_and_prefix_sums.json)

積の10秒切りは未達。逆元も全件検証では10.293秒、反復測定では10.037秒の試行があり、全試行10秒未満ではない。前日とは負荷や選択ケースが揃っていないため、前日の公式中央値と今回の値の比は採用判断に使わない。

同じmoduleを含む乗法的関数の総和2問題も各3ケース×5回を再測定し、4問題合計60回すべて公式checkerを通過した。この時点で[公式ベンチマーク一覧](../../verify/library_checker/benchmarks/README.md)のsource hashの古さを解消した。全公式ケースを5回ずつ測ったわけではない。

## 提出コードの入出力と一時メモリ

2026-12-06、`4033719`の提出コードと比較した。演算本体と公開APIは変えず、積・逆元のdriverで既存の`IntegerInput.read_ints`を利用する。

- 表の内部サイズが8192以上の入力行だけ、`BytesIO`と個数指定の`read_ints`で読む。小さい行は従来の`map(int, read().split())`を使う。
- `BytesIO`へ渡すのは1行だけ。後続の行や次のケースを先読みしない。入力行のbytes自体は保持するが、整数ごとのbytes一覧を作らない。
- 出力は8192要素ずつ書く。全出力の文字列一覧と結合文字列を同時に保持しない。

閾値の最適性や入力処理単独の効果は未検証。以下は入力処理と出力分割を合わせた変更の比較。

### 同じ公式入力での比較

PyPy 7.3.19 / Python 3.11.11、WSL2、Ryzen 7 3700X。起動・JIT・入出力を含む新しいprocessを直列に起動し、変更前後の順序を交互にして各5回測定した。CPU固定やwarmupは行わず、RSSはprocess全体の最大値をGNU timeで測る。表は時間・RSSとも5回の中央値。

| 問題・ケース | 変更前 | 変更後 | 変更前RSS | 変更後RSS |
|---|---:|---:|---:|---:|
| 積・max_03 | 11.575915秒 | 11.146327秒 | 458664 KiB | 215428 KiB |
| 逆元・max_03 | 9.284943秒 | 8.972744秒 | 377440 KiB | 225268 KiB |
| 積・small_00 | 0.091041秒 | 0.105126秒 | 74148 KiB | 74000 KiB |
| 逆元・small_00 | 0.100203秒 | 0.099443秒 | 75036 KiB | 74636 KiB |
| 積・many_00 | 0.544525秒 | 0.569367秒 | 83420 KiB | 85384 KiB |
| 逆元・many_00 | 0.583861秒 | 0.598050秒 | 86100 KiB | 85440 KiB |

最大入力のRSS中央値は積で約53%、逆元で約40%減った。時間はそれぞれ約3.7%、約3.4%短縮した。一方、小入力の積は約14ミリ秒、多数ケースでは積が約4.6%、逆元が約2.4%遅かった。全入力で高速化したとは扱わず、大きい入力の一時メモリ削減を主な採用理由とする。

最大入力の積は引き続き10秒切り未達。逆元も変更後5回のうち2回は10秒を超えた。以前の測定とは負荷が揃っていないため、以前の絶対時間との比を改善率に使わない。

- [max_03の20回](../../verify/library_checker/benchmarks/comparisons/dirichlet-stream-io.json)
- [small_00の20回](../../verify/library_checker/benchmarks/comparisons/dirichlet-stream-io-small.json)
- [many_00の20回](../../verify/library_checker/benchmarks/comparisons/dirichlet-stream-io-many.json)

全60回が公式checkerと時間制限を通過し、同じ問題・ケースの出力hashはすべて一致した。各記録に実行環境、source・入力・出力・checkerのhash、全試行の時間とRSSを保存する。オンライン提出やC++上位提出との新しい比較は行っていない。

driver専用testでは、入力の切替と出力分割の境界をまたぐ複数ケースを、packageを使わない単独コードで検査する。CRLF、タブ、正符号、最終改行なしを含み、積は単位元との積、逆元は2の冪にだけ係数を持つ単純な級数を独立な期待値にする。数値だけでなく、空白・改行まで照合する。

`check_changed.py`は112 passed。単独提出コード・catalog・Codon配布物の同期と説明監査も成功した。公開moduleのsourceは不変で、APIやcatalogの再生成は不要だった。変更した2問題は公式24+25ケースをすべて再実行し、checkerと時間制限を通過した。全件検証中の最大時間は積12.064秒、逆元9.608秒。メモリ制限の強制、ライブラリ全体のfull検査、Codon実機検証は行っていない。

その全件検証で遅かった各3ケースを5回ずつ測定し、30回すべて公式checkerを通過した。

| 問題 | ケース別中央値の最大 | 15回中の最大時間 | 15回中の最大RSS |
|---|---:|---:|---:|
| Dirichlet積 | 10.826秒 | 11.161秒 | 212.0 MiB |
| Dirichlet逆元 | 9.198秒 | 9.349秒 | 230.4 MiB |

- [積の反復測定](../../verify/library_checker/benchmarks/dirichlet_convolution_and_prefix_sums.json)
- [逆元の反復測定](../../verify/library_checker/benchmarks/dirichlet_inverse_and_prefix_sums.json)

ここでの逆元は全15回が10秒未満だが、前掲の新旧比較には10秒超の試行がある。常に10秒未満という保証にはしない。比較記録・全件検証・反復測定のsource hashは生成済み単独コードと一致する。演算moduleを変更していないため、乗法的関数の総和2問題は今回は再実行していない。

```sh
pypy3 library_codex/benchmarks/compare_official_versions.py dirichlet_convolution_and_prefix_sums dirichlet_inverse_and_prefix_sums --base 4033719eaae126f77527fd508d14bcaaecaf0363 --official /path/to/library-checker-problems --case max_03 --repeat 5 --output verify/library_checker/benchmarks/comparisons/dirichlet-stream-io.json
pypy3 library_codex/benchmarks/compare_official_versions.py dirichlet_convolution_and_prefix_sums dirichlet_inverse_and_prefix_sums --base 4033719eaae126f77527fd508d14bcaaecaf0363 --official /path/to/library-checker-problems --case small_00 --repeat 5 --output verify/library_checker/benchmarks/comparisons/dirichlet-stream-io-small.json
pypy3 library_codex/benchmarks/compare_official_versions.py dirichlet_convolution_and_prefix_sums dirichlet_inverse_and_prefix_sums --base 4033719eaae126f77527fd508d14bcaaecaf0363 --official /path/to/library-checker-problems --case many_00 --repeat 5 --output verify/library_checker/benchmarks/comparisons/dirichlet-stream-io-many.json
```

## 再実行

```sh
pypy3 -m pytest -q library_codex/verify/number_theory/test_multiplicative_functions.py
pypy3 library_codex/tools/check_library_checker.py test dirichlet_convolution_and_prefix_sums dirichlet_inverse_and_prefix_sums --official /path/to/library-checker-problems
pypy3 library_codex/benchmarks/official_benchmark.py dirichlet_convolution_and_prefix_sums --official /path/to/library-checker-problems --repeat 5 --slowest 3
pypy3 library_codex/benchmarks/official_benchmark.py dirichlet_inverse_and_prefix_sums --official /path/to/library-checker-problems --repeat 5 --slowest 3
pypy3 library_codex/benchmarks/dirichlet_comparison.py
```
