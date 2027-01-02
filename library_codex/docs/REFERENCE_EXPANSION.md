# 参照ライブラリとの機能比較

## 既存実装の見直しと新規追加

1. 分野を問わず、まず[qandoriの索引](https://qandori.github.io/cp-library/)で対応する機能と周辺の機能を探す。[ソース](https://github.com/qandori/cp-library)の該当ファイル・版・ライセンスを確認する。該当なしと取得できなかった場合を区別し、必要なら他の一次資料も調べる。
2. 既存機能は入力形式・返り値・境界・計算量・保持する配列を比較する。別名で実現できる操作を重ねず、同じ内部表現で自然に使える操作は既存APIへの追加を優先する。
3. 新規候補は既存の組み合わせも比較対象にする。前処理や制約が異なる場合は独立した実装を検討する。C++固有の定数や型の選択はそのまま移さない。
4. 確認した範囲・差・採否の理由と比較記録へのリンクを残す。未検証の候補は実装済みと分け、次回は未確認の分野も選ぶ。仕様照合は正しさの検証やPyPyの速度比較とは区別する。

## 分野別の比較

### 頂点彩色で同じ制約を持つ色の枝刈り

2027-01-02（日本時間）。[qandori の索引](https://qandori.github.io/cp-library/) と [c5bfe14 の実装](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/graph/chromatic_number.hpp)・[仕様](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/docs/chromatic_number.md)（[CC0-1.0](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/LICENSE)）、下記の Library Checker 公式解と旧 `library` を再確認。

- 参照版は候補色を使う前に、それより番号の小さい候補と禁止集合を比べる。こちらは反復探索から戻った時点で、今試した色と残りの候補を比較する。最初の配色で下界に達すれば比較は不要。既存の整数マスクだけを使い、色数と塗り分けの両方に適用した。入力形式・空グラフ・重複辺・計算量は従来どおり。[PyPy 比較と反例](CHROMATIC_SYMMETRY_BENCHMARK.md)。
- 次の確認対象は `graph/GraphFromEdges.py`。冒頭の説明がビットマスクだが、実際の返り値は隣接リスト。依存する提出コードと記事の範囲を調べる。

### 関節点で分ける頂点彩色

2027-01-02（日本時間）。[qandori の索引](https://qandori.github.io/cp-library/) と [c5bfe14、CC0-1.0](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/LICENSE)、[Library Checker 3fa0e47、Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/LICENSE) を確認。

- [chromatic_number.hpp](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/graph/chromatic_number.hpp) と[仕様](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/docs/chromatic_number.md)は、64頂点以下の単純無向グラフで点双連結成分を求め、共有する関節点の色番号を交換して最小彩色を復元する。空グラフは0色、孤立点は色0、重複辺は無視する。成分の大きさを $$b_i$$、ベル数を $$B_k$$ として最悪 $$O(M+\sum_i b_i^2 B_{b_i})$$ 時間。
- [ChromaticNumber](articles/graph_enumeration/ChromaticNumber.md) には分割と色の交換を取り入れた。再帰と固定幅の配列は使わず、探索中の祖先と各成分の頂点集合を整数で持つ。橋は探索せず両端を別の色にする。小さいグラフは分割の負担が大きく、8頂点以下は直接探索、9～22頂点は探索が長引いたときだけ分割する。旧 [chromatic_number.py](../../library/graph/chromatic_number.py) の隣接リストでの呼び出しと、辺列からの呼び出しを維持した。
- [公式解](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/graph/chromatic_number/sol/correct.cpp) は部分集合を独立集合に分割する DP。公式の上限は20頂点であり、大きなグラフでの復元は専用テストと[PyPy 比較](CHROMATIC_BLOCKS_BENCHMARK.md)で別に検証した。

### 一次式加算後の最小値と最小位置

2027-01-02（日本時間）。[qandori の索引](https://qandori.github.io/cp-library/) と [c5bfe14、CC0-1.0](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/LICENSE)、Library Checker [3fa0e47、Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/LICENSE) を再確認。旧 `library` では同等の操作は見当たらなかった。

- [KineticTournament](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/data_structure/kinetic_tournament.hpp) は有効な点の値・傾き・順位が入れ替わるまでの量を保持し、最小値版は[同値なら左を選ぶ](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/components/kinetic_tournament_monoid.hpp)。空区間では解なし。照会は対数時間、一次式の加算は償却 $$O(\log^2 N)$$ だが、傾きに掛ける更新係数は非負。[RangeAddRangeMin](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/data_structure/range_add_range_min.hpp) は8分木で一様加算と区間最小値を対数時間で処理し、空区間には型の最大値を返す。いずれも[加算の傾きが正負に反転する入力](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/data_structure/range_linear_add_range_min/gen/kinetic_segtree_killer.cpp)にはそのまま使えない。
- [RangeLinearAddRangeMin](articles/segment_tree/RangeLinearAddRangeMin.md) は平坦な座標配列と遅延係数、空区間への照会の `IndexError` を維持した。左右の接線のうち動いた側だけ座標を計算し直す。照会では端点が区間に入るときに反対側の探索を省く。[PyPy 比較](RANGE_LINEAR_MIN_BENCHMARK.md)。次の候補は、[頂点彩色](articles/graph_enumeration/ChromaticNumber.md)で関節点を共有する成分ごとに色を付け替える方法の検証。

### 多倍長整数の乗除算

2027-01-01（日本時間）。[qandori の索引](https://qandori.github.io/cp-library/) と [c5bfe14、CC0-1.0](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/LICENSE)、Library Checker [3fa0e47、Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/LICENSE) を確認。旧 `library` には同じ文字列 API が見当たらなかった。

- [bigint_divmod.hpp](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/math/bigint_divmod.hpp) と [bigint_hex.hpp](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/math/bigint_hex.hpp) の商は0方向に丸める。[BigIntegerDivision](articles/number_theory/BigIntegerDivision.md) は既定の切り下げを維持し、同じ関数の `trunc=True` で選べるようにした。両モードで符号・先頭0を処理し、16進は小文字も読める。不正入力とゼロ除算を区別する。
- [ブロック除算](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/components/bigint_division.hpp) の上位からの分割と、大小比較や基数の冪で文字列のまま処理する方法を参考にした。参照版は入力長 $$N$$、除数の桁数 $$M$$ に対し $$O(N\log(M+1))$$ 時間。PyPy では十進の除数に合わせてブロック幅を選び、除算は組み込みの `divmod` に任せる。16進は基数 $$2^{26}$$ の配列を作らず組み込み整数を使う。FFT を使った逆数近似や一括出力先の指定は採用しなかった。
- [BigInt の乗算](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/math/bigint.hpp) は十進9桁をまとめた配列と、[FFT の誤差条件](https://github.com/qandori/cp-library/blob/c5bfe14c24193ed5cdf812762e8b9984cbb64c98/docs/bigint_fft.md) に応じた切り替えを使う。PyPy では倍精度・SIMD 固有の処理は移さず、長い積は従来の2法の NTT で $$O(N\log N)$$ 時間。[BigIntegerMultiplication](articles/number_theory/BigIntegerMultiplication.md) で短い因数を先に判定し、同じ筆算を2法で繰り返さない。
- [公式の乗算追加例](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/big_integer/multiplication_of_big_integers/gen/max_digit.cpp)・[除算追加例](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/big_integer/division_of_big_integers/gen/dense_quotient.cpp) と各々の16進版を含めて再検証。[PyPy 比較](BIG_INTEGER_BENCHMARK.md)。次回の候補は区間最小値だけを取る `query` の速度差の切り分け。

### 上下限付き最小費用流と形式的冪級数の逆数

2027-01-01（日本時間）。[qandori の索引](https://qandori.github.io/cp-library/) と [cb63609、CC0-1.0](https://github.com/qandori/cp-library/blob/cb63609f576ab4931c14cf3106d82f44b172a032/LICENSE)、Library Checker [3fa0e47、Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/LICENSE) を確認。

- [min_cost_b_flow.hpp](https://github.com/qandori/cp-library/blob/cb63609f576ab4931c14cf3106d82f44b172a032/flow/min_cost_b_flow.hpp) の [solve](https://github.com/qandori/cp-library/blob/cb63609f576ab4931c14cf3106d82f44b172a032/docs/min_cost_b_flow.md) は符号付きの上下限・費用を受け、流量とポテンシャルを返す。容量・要求量の上界を $$U$$ として $$O((V+E)^2\log V\log U)$$。流れを保存して追加できる `flow` と異なり、[MinCostBFlow](articles/graph_flow/MinCostBFlow.md) の `run` は一度だけ。指定量は供給・需要、区間指定は逆向きの辺 1 本で表せるため、別の呼び出し方を増やさず記事に例を追加した。費用の積も Python の整数で保持し、隣接リストで費用スケーリングを行う。最終ポテンシャルの復元は全辺の反復走査をやめ、頂点数に比例する時間で丸める。[公式の大きな費用の例](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/graph/min_cost_b_flow/info.toml) も検査した。
- [inv_of_formal_power_series.cpp](https://github.com/qandori/cp-library/blob/cb63609f576ab4931c14cf3106d82f44b172a032/submissions/inv_of_formal_power_series.cpp) と [ブロック分割の説明](https://github.com/qandori/cp-library/blob/cb63609f576ab4931c14cf3106d82f44b172a032/docs/fps_inverse_blocked.md) を [fps_inv](../fps998/FPS.py) と比較。法は 998244353、正の精度では定数項が非零、密な場合は $$O(N\log N)$$ 時間・$$O(N)$$ 領域。PyPy では係数列を保持し、疎な級数の漸化式と、必要な高次側だけを求める倍精度化を使い分ける。AVX2 固有の演算や Montgomery 表現は移植せず、[同じ係数が並ぶ追加ケース](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/polynomial/inv_of_formal_power_series/gen/all_same.cpp) を含む公式入力で再検証した。
- [PyPy 比較と検査条件](MIN_COST_B_FLOW_BENCHMARK.md)。流量を変えて繰り返し解く場合の再利用は未検証。

### 最小色数での頂点彩色と一次式加算後の最小位置

2027-01-01（日本時間）。[qandori の索引](https://qandori.github.io/cp-library/) とソース（cb63609、[CC0-1.0](https://github.com/qandori/cp-library/blob/cb63609f576ab4931c14cf3106d82f44b172a032/LICENSE)）、Library Checker（3fa0e47、[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/LICENSE)）を確認。

- [chromatic_number.hpp](https://github.com/qandori/cp-library/blob/cb63609f576ab4931c14cf3106d82f44b172a032/graph/chromatic_number.hpp) は 64 頂点以下の辺列を受け、関節点で分け、禁止色の多い順に再帰探索する。復元、クリークによる下界、補グラフの分割を参考にした。[ChromaticNumber](articles/graph_enumeration/ChromaticNumber.md) は旧 `library/graph/chromatic_number.py` と同じ隣接リストを主に使う。辺の重複が別のビットへ繰り上がらないよう論理和を取る。頂点ごとの禁止色と色ごとの禁止頂点を整数にまとめ、探索と巻き戻しは反復で行う。関節点ごとの色の付け替えは未採用。[公式解](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/graph/chromatic_number/sol/correct.cpp) の全部分集合の分割列挙は採用せず、色数だけを求める小さい入力には既存の包除 DP を残した。
- [kinetic_tournament.hpp](https://github.com/qandori/cp-library/blob/cb63609f576ab4931c14cf3106d82f44b172a032/data_structure/kinetic_tournament.hpp) と[比較規則](https://github.com/qandori/cp-library/blob/cb63609f576ab4931c14cf3106d82f44b172a032/components/kinetic_tournament_monoid.hpp) は最小値が同じなら小さい添字を選ぶ。区間問い合わせは対数時間だが、加算の係数は非負に限る。任意符号の傾きに対応する同等の実装はこの版にも旧 `library` にも見つからなかった。[RangeLinearAddRangeMin](articles/segment_tree/RangeLinearAddRangeMin.md) は符号を制限せず下側凸包の接線を使う。空の問い合わせは従来どおり `IndexError`。同値判定のみ取り入れ、`argmin` を既存の最小値探索に統合した。[傾きの符号を交互に切り替える公式入力](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/data_structure/range_linear_add_range_min/gen/kinetic_segtree_killer.cpp) も検査する。
- [PyPy 比較と検査条件](COLORING_AND_ARGMIN_BENCHMARK.md)。公式の遅い各 3 ケースと最小位置の新旧比較を各 5 回測定済み。値だけを取得する場合は中央値が増えた。

### 長方形の和集合と静的凸包

2026-12-31（日本時間）。[qandori の索引](https://qandori.github.io/cp-library/) とソース（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）、Library Checker の解答例と生成器（3fa0e47、[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/LICENSE)）を確認。

- [長方形への加算と長方形の和](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/data_structure/static_rectangle_add_rectangle_sum.hpp) は重なった分を足す。和集合の面積・周長に対応する実装はこの版で見つからなかった。[面積の公式解](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/data_structure/area_of_union_of_rectangles/sol/correct.cpp) と同じく座標圧縮と走査線を使う。[UnionRectangle](articles/spatial_structure/UnionRectangle.md) は既存の配列を使い、周長を求めるときだけ開始と終了を分けて両軸を走査する。公式入力は `(L, D, R, U)` なので[提出コード](../../verify/library_checker/drivers/area_of_union_of_rectangles.py)で `(L, R, D, U)` に並べ直す。
- [packed_convex_hull.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/components/packed_convex_hull.hpp) は各軸を平行移動して 31 bit に収め、固定幅の整数にまとめて大きな入力を基数ソートする。[公式解](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/geo/static_convex_hull/sol/correct.cpp) は添字をソートする。[convex_hull](articles/geometry/ConvexHull.md) は座標の上限を設けず、点の重複を除いてソートし、上下の鎖を作る。全点が一直線で辺上の点も残す場合は各点を一度だけ返す。旧 `library/geometry/convex_hull.py` の入力を書き換える処理は取り入れない。今回は凸包の実装変更なし。
- [PyPy 比較と公式ケース](RECTANGLE_UNION_BENCHMARK.md)。

### 置換群の位数

2026-12-31（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) とソース（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を確認。[permutation_rank.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/sequence/permutation_rank.hpp) は与えた順列の辞書順順位と逆変換を扱う。生成元から群の位数を求める実装はこの版には見当たらない。旧 `library` にも対応する API は見当たらない。

- [Library Checker の問題](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/other/permutation_group_order/task.md)・[解答例](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/other/permutation_group_order/sol/correct.cpp)（3fa0e47、[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/LICENSE)）は小さい番号から点を固定し、軌道の大きさを掛ける。単に最初の軌道ごとに独立に数えると、複数の軌道が連動する場合に誤る。
- [PermutationGroup](articles/algorithm/PermutationGroup.md) は既存の代表元の表に合わせて大きい番号から固定する。固定条件を満たす下の行を再利用し、位数だけなら全段の表は作らない。剰余は [提出コード](../../verify/library_checker/drivers/permutation_group_order.py) で取る。[正しさと PyPy 比較](PERMUTATION_GROUP_ORDER_BENCHMARK.md)。

### 二部グラフの最大独立集合と最小頂点被覆

2026-12-31（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [bipartite_matching.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/graph/bipartite_matching.hpp)・[探索部分](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/components/bipartite_matching_core.hpp)（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を確認。

- qandori は左右別の番号を使い、必要なら転置して CSR を作る。辺追加後の再計算と、左がすべてマッチした場合に交互路を探索せず頂点集合を返す分岐を参考にした。既存の [BipartiteMatching](articles/graph_matching/BipartiteMatching.md) は左右指定と無向隣接リストの両方に対応。自動彩色の頂点番号と辺追加を保つため転置や CSR への変換はせず、初回の貪欲法と割り当て直しで逆向きの隣接リストを共有する。旧 `library` に対応する公開クラスは見当たらない。
- [Library Checker の独立集合の解答例](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/graph/bipartite_independent_set/sol/correct.cpp)（3fa0e47、[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/LICENSE)）は増加路がないときの探索結果を使う。こちらは Hopcroft–Karp を通らず終了することもあるため、独立集合か被覆が必要なときだけ到達頂点を求める。右の番号に左の頂点数を足す処理は [提出コード](../../verify/library_checker/drivers/bipartite_independent_set.py) に限る。[PyPy 比較](BIPARTITE_MATCHING_BENCHMARK.md)。

### 二項係数の累積和・区間和

2026-12-30（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [binomial_prefix_sum.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/math/binomial_prefix_sum.hpp)・[オンライン版](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/components/binomial_prefix_online.hpp)・[差分更新版](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/components/binomial_prefix_incremental_core.hpp)（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を確認。

- qandori の累積和は右端を含まず、範囲外は切り詰める。幅 $$B$$ の格子を $$O(N+N^2/B)$$ 時間で用意し、1件 $$O(B)$$ で答える。差分更新版は直前の座標から動かす。[kemuniku の一括版](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/math/combination_prefix_sum.nim)（f835598、[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）は右端を含む累積和を Mo 法で求め、半開区間は両端の差を取る。
- [BinomialQueries](articles/combinatorics/BinomialQueries.md) では既存の `comb_prefix_sums` と [旧 CombPrefix](../../library/number_theory/comb_prefix.py) 同様に `move` は右端を含む。範囲外は従来の検査を維持。`comb_range_sums` は半開区間のうち有効な添字のみを足す。端・中央での対称性と2の冪による補正を使い、一括処理では格子を保持せず必要な行だけを走査。短い区間は直接計算する。斜め移動は短距離の実測から不採用。[PyPy 比較と計算量](BINOMIAL_QUERIES_BENCHMARK.md)。
- [Library Checker の問題と解答例](https://github.com/yosupo06/library-checker-problems/tree/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/enumerative_combinatorics/prefix_sum_of_binomial_coefficient)（3fa0e47、[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/3fa0e478c1440b8cf2c0c119a49c3bca70b1cfb8/LICENSE)）の右端も含む。解答例の列別の前計算表は使わない。[公式入力の判定記録](../../verify/library_checker/results/prefix_sum_of_binomial_coefficient.json)。

### 行ごとに異なる列を選ぶ割当問題

2026-12-30（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [hungarian.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/graph/hungarian.hpp)・[jonker_volgenant.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/graph/jonker_volgenant.hpp)・[dense_assignment.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/components/dense_assignment.hpp)（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を参照。

- qandori の Jonker–Volgenant 版は非負整数の正方行列用、Hungarian 版は長方形・最大化も扱う。列ごとの最小値から部分割当を作り、第2候補との差を反映し、未割当行の削減を2周する方法を [Hungarian](articles/graph_matching/Hungarian.md) に統合。正方行列でだけ使い、長方形では未使用列の価格を 0 に保つ。最大化も行列を複製しない。最悪 $$O(R^2 C)$$ 時間、追加 $$O(R+C)$$ 領域。
- 整数の正方行列では最初と最後の行の差で列を並べ、両端の列の差で行を並べて Monge 条件を全件検査する。可能な並べ替えを必ず発見する保証はない。極端な行の探索、長方形専用の分割統治、逆順列を返す別クラスは採用していない。
- [Library Checker の正解例](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/graph/assignment/sol/correct.cpp)（04c8de3、Apache-2.0）は行と列のポテンシャルを更新する。こちらは探索中の距離を保持し、終了後に確定した列だけを補正する。旧 [library/matrix/hungarian.py](../../library/matrix/hungarian.py) の `hungarian(table)` は先頭に番兵がある1始まりの割当を返す。既存の `library_codex` の引数名 `cost` と長さ R の0始まりの列番号を維持。空入力は `(0, [])`、同率は最適な一例。[PyPy の比較](HUNGARIAN_BENCHMARK.md)。

### 文字列・整数列の連結順

2026-12-30（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [concatenation_order.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/string/concatenation_order.hpp)・[仕様](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/docs/concatenation_order.md)（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を確認。

- qandori は長い列との比較が続いたときに Z 配列を作り、反復マージソートで安定な順序を求める。空の列は先頭にまとめる。こちらもその境界条件と最小・最大を採用し、連結で同順位なら入力順を保つ。単独の比較関数は空列と全列が同順位になり、ソートにそのまま使えないため公開しない。整数列は添字順列を使い、文字列には直接結合する関数も用意した。
- [kemuniku の repeated_static_string.nim](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/str/repeated_static_string.nim)（f835598、[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）は共通の基底列上で周期列の最長共通接頭辞を調べる。旧 `library/string/string.py` と `StaticString` にも部分列の連結と比較があるが、並べ替えの API は見当たらない。入力全体を一度だけ並べるため、接尾辞配列を必要としない [ConcatenationOrder](articles/string_sequence/ConcatenationOrder.md) を独立させた。
- [AtCoder の解説](https://info.atcoder.jp/entry/algorithm_lectures/lex_min_string_concatenation) の交換論法と周期列の比較を確認。外部の実装は転記せず、長さ別のキーソートと二分探索で、列数 N・総長 L に対し $$O(N+L\log(N+1))$$ 時間、$$O(N+L)$$ 領域で実装した。[PyPy の比較と計算量の根拠](CONCATENATION_ORDER_BENCHMARK.md)。

### 区間最頻値の位置

2026-12-29（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/)・[range_mode_query.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/data_structure/range_mode_query.hpp)・[仕様](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/docs/range_mode_query.md)（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を確認。

- qandori の `query_index` は空でない半開区間の最頻値の出現位置と回数を返し、同率時の選択は任意。こちらは [StaticRangeMode](articles/range_query/StaticRangeMode.md) の `mode` が既に求めていた最左の位置を `mode_index` で返す。空区間は両方とも `(None, 0)`。旧 `library` に対応する操作は見当たらない。
- 既定幅では構築は期待 $$O(N\sqrt N)$$ 時間・$$O(N)$$ 領域、問い合わせは $$O(\sqrt N)$$。qandori の頻度別の表やソートは採用せず、大小比較できない値も扱える辞書と出現位置の列を使う。全要素が異なる場合と値が 2 種類以下の場合は表を作らない。後者は既存の出現順から両方の回数を求め、次の異なる値の位置を保持する配列も不要。
- [Library Checker の正解例](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/data_structure/static_range_mode_query/sol/correct.cpp)（04c8de3、Apache-2.0）は巻き戻し付き Mo 法。問い合わせを一括で並べ替える必要があるため採用しなかった。[PyPy の比較](STATIC_RANGE_MODE_BENCHMARK.md)。

### 辞書順最小の順列構築

2026-12-29（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [lis_lds_permutation.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/construction/lis_lds_permutation.hpp)・[permutation_with_k_inversions.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/construction/permutation_with_k_inversions.hpp)（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を確認。

- qandori は LIS・LDS 指定では前の区間から長くし、転倒数指定では大きい値を先頭から選ぶ。どちらも条件を満たす一例を線形時間で作る。こちらは同じ解の存在条件で、先頭の値を最小にするため降順の区間を右から埋める。転倒数指定では整数平方根で降順の末尾の長さを求める。空の解は `[]`、解なしは `None`。[ARC091 E](https://atcoder.jp/contests/arc091/tasks/arc091_c) の出力には各値に 1 を足す。
- [kemuniku の lis](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/utils/lis.nim)・[inversion_number](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/utils/inversion_number.nim)（f835598、[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）と既存の `SequenceAlgorithms` は与えられた列の長さや転倒数を求める。旧 `library` に対応する構築関数は見当たらない。任意の列を列挙する `Permutations` に構築用の処理を含めず、整数の順列を1本作る2関数を [PermutationConstruction](articles/combinatorics/PermutationConstruction.md) にまとめた。[PyPy の比較](PERMUTATION_CONSTRUCTION_BENCHMARK.md)。

### クリーク列挙

2026-12-29（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [enumerate_cliques.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/graph/enumerate_cliques.hpp)・[仕様](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/docs/enumerate_cliques.md)（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を確認。

- qandori は単純無向グラフの辺列を受け取り、64頂点までは1語、それ以上では縮退順を取り、後続近傍内で番号を振り直す。縮退度を $$d$$、列挙数を $$C$$ としてコールバック版の時間は $$O(N+Md+C\lceil(d+1)/64\rceil)$$。頂点の昇順は保証しない。旧 `library` に対応する公開関数は見当たらなかった。
- [こちらの実装](articles/graph_enumeration/EnumerateCliques.md)は隣接リスト、昇順の独立したリスト、空集合の指定、コールバック時の件数を維持する。正の符号付き整数に収まる63頂点まではビット演算、それ以上は自分より番号が大きい隣接先との積集合を使う。毎回の並べ直しを避け、末尾を除いた列の計算結果を使えるようにした。作業領域は $$O(N+M)$$。番号順なので候補数は縮退度では抑えられない。
- [公式解](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/graph/enumerate_cliques/sol/correct.cpp)（04c8de3、[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/LICENSE)）は低次数頂点の近傍の部分集合を調べる。ここでは共通の隣接先だけをたどり、問題側で長さ別の積を保持する。[PyPy の比較](ENUMERATE_CLIQUES_BENCHMARK.md)。

### 区間の回文判定

2026-12-28（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [manacher.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/string/manacher.hpp)・[仕様](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/docs/manacher.md)（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を確認。

- 既存の `manacher` は旧 `library/string/manacher.py` と同じく中心を含む奇数半径を返す。偶数半径は直前の隙間を中心とする。qandori と同じくこの2本で半開区間を判定し、最長区間と空でない回文の総数も求める。空区間は真、同長なら最左。こちらの `Manacher(s)` はすでに全中心の長さを返すため、意味を変えず同じモジュールに [PalindromeQuery](articles/string/Manacher.md) を追加した。
- [kemuniku](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/str/manacher.nim)（[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）と [公式解](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/string/enumerate_palindromes/sol/correct.cpp)（[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/LICENSE)）は区切り文字を挟む。既存の2配列をそのまま使えるので変換列は作らない。更新のない列に対して前計算 $$O(N)$$、区間判定 $$O(1)$$。[PyPy の比較](PALINDROME_QUERIES_BENCHMARK.md)。

### トライの親・失敗リンク・終点

2026-12-28（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [aho_corasick.hpp](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/string/aho_corasick.hpp)・[提出例](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/test/aho_corasick.test.cpp)（3ba627f、[CC0-1.0](https://github.com/qandori/cp-library/blob/3ba627f9da4012701579b5cf57c2a055b5f1250b/LICENSE)）を確認。

- qandori は1本だけの辺を直接持ち、分岐すると固定幅の表に切り替える。[公式解](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/string/aho_corasick/sol/correct.cpp)（[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/LICENSE)）は英小文字26通りの表を各頂点に持つ。頂点の採番はどちらも入力順。
- [aho_links](articles/string/AhoCorasickLinks.md) は単独の辺を直接持ち、根と分岐点だけに辞書を作る。文字の種類を固定せず、整数列にも使える。根の親は 0。空語の終点は根、重複語の終点は共通。合計長 $$L$$、語数 $$P$$ なら期待 $$O(L+P+1)$$ 時間。
- 旧 `library` に対応 API は見当たらない。既存の [AhoCorasick](articles/string/AhoCorasick.md) は本文検索用の情報も必要なので、構築後に3配列を取り出す方法とは分けた。[公式ケースと構築時間の比較](AHO_LINKS_BENCHMARK.md)。

### 区間に現れる値の種類数

2026-12-28（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [OfflineRangeCountDistinct](https://github.com/qandori/cp-library/blob/4b89890a160b564818f726ee236fc9d5fd99600c/data_structure/offline_range_count_distinct.hpp)・[仕様](https://github.com/qandori/cp-library/blob/4b89890a160b564818f726ee236fc9d5fd99600c/docs/offline_range_count_distinct.md)（4b89890、[CC0-1.0](https://github.com/qandori/cp-library/blob/4b89890a160b564818f726ee236fc9d5fd99600c/LICENSE)）を確認。

- 半開区間を登録順に返し、空区間は 0。qandori は左端の種類が少なければ座標を圧縮し、多ければビット列を使う。前の出現位置を重複として数える考え方を採用し、左端の圧縮には整列ではなく境界の印を使った。短い区間が離れている場合は直接数える。専用ハッシュ表やビット列は移植していない。
- [公式解](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/data_structure/static_range_count_distinct/sol/correct.cpp)（[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/04c8de378bab67be926325de2871f0babb8e6451/LICENSE)）は最終出現位置をセグ木で更新する。仕様と計数方法の比較のみ。旧 `library` に同目的の API は見当たらない。
- [逐次版](articles/range_query/StaticRangeDistinct.md) の永続木は後から決まる問い合わせに必要だが、全区間が既知なら不要。[一括版](articles/range_query/OfflineRangeDistinct.md) を `range_inversions` と同じ形にし、提出コードに逐次版を含めない。追加領域は $$O(N+Q)$$。[公式ケースと自作入力での比較](RANGE_DISTINCT_BENCHMARK.md)。

### CSR での単一始点最短路

2026-12-27（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/)と 4b89890 の [Dijkstra](https://github.com/qandori/cp-library/blob/4b89890a160b564818f726ee236fc9d5fd99600c/graph/dijkstra.hpp)・[キュー](https://github.com/qandori/cp-library/blob/4b89890a160b564818f726ee236fc9d5fd99600c/components/dijkstra_queue.hpp)・[仕様](https://github.com/qandori/cp-library/blob/4b89890a160b564818f726ee236fc9d5fd99600c/docs/dijkstra.md)（[CC0-1.0](https://github.com/qandori/cp-library/blob/4b89890a160b564818f726ee236fc9d5fd99600c/LICENSE)）を確認。

- qandori は距離の列と目的地への経路を別の関数で返す。固定幅整数では radix heap を使い、狭い範囲での距離と頂点を 1 整数にまとめる。出辺のない頂点をキューから省く方法と、整数にまとめる方法を参考にした。目的地で打ち切る場合は、ほかの頂点の暫定値まで従来と揃えるため、出辺のない目的地もキューへ入れる。
- [Nyaan の dijkstra-fast.hpp](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/shortest-path/dijkstra-fast.hpp)（b3981ad、[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）も静的グラフと radix heap を使う。未到達は −1。整数向けの方式は既存の `DijkstraRadixHeap` と重複する。浮動小数と同距離の頂点順を維持するため CSR は二分ヒープのまま。時間は $$O(V+E\log(E+2))$$。
- 旧 `library/graph/dijkstra.py` は目標指定時に距離だけを返す。既存の `dijkstra_csr` は目標を指定しても距離列と直前頂点列を返し、未発見はそれぞれ inf と −1。[使用例](articles/graph/CSRGraph.md)・[構築と探索の比較](CSR_DIJKSTRA_BENCHMARK.md)。

### 静的な列の区間 mex

2026-12-27（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/)と eb97e3d のソース（[CC0-1.0](https://github.com/qandori/cp-library/blob/eb97e3dee8e801b0410a8ebff12796d5c2b6317d/LICENSE)）を確認。配列の区間ごとに mex を求める実装は見当たらなかった。

- [IntervalSet](https://github.com/qandori/cp-library/blob/eb97e3dee8e801b0410a8ebff12796d5c2b6317d/docs/interval_set.md) の `mex(x)` は集合全体で $$x$$ 以上の最小の欠番を返す。区間数に対して対数時間だが、指定した添字区間の出現状況は持たない。
- [OfflineRangeCountDistinct](https://github.com/qandori/cp-library/blob/eb97e3dee8e801b0410a8ebff12796d5c2b6317d/data_structure/offline_range_count_distinct.hpp) は半開区間を右端ごとにまとめ、異なる値の個数を登録順に返す。左端の種類数を $$L$$ とすると[仕様](https://github.com/qandori/cp-library/blob/eb97e3dee8e801b0410a8ebff12796d5c2b6317d/docs/offline_range_count_distinct.md)は期待 $$O((N+Q)\log(L+1))$$。端点の平坦な配列と走査範囲の限定を参考にした。個数用の Fenwick 木は使わず、最終出現位置の最小値で欠番を探す。
- [maspypy の Range_Mex](https://github.com/maspypy/library/blob/ede5df59c235e19937893bff5fc59c6f94aa06d4/ds/range_mex.hpp) は右端を伸ばす際に mex が変わる左端の範囲と新旧の値を通知する。返り値の契約が異なり、この版のルートにライセンス表記も見当たらないため、仕様の照合のみ。旧 `library` に対応する関数は見当たらず、既存の `range_mex(values, queries)` を維持した。[使用例](articles/range_query/RangeMex.md)・[比較結果](RANGE_MEX_BENCHMARK.md)。
- このときの CSR Dijkstra は quick で 0.961 倍と基準 1.05 倍を下回り、単独各 7 回では 1.105 倍だった。実装変更後の[切り分けと比較](CSR_DIJKSTRA_BENCHMARK.md)に両方を記録した。

### 過去の版から分岐できるキュー

2026-12-27（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [persistent_queue.hpp](https://github.com/qandori/cp-library/blob/fad639cff427b0df6eec2269289322b863ea08fd/data_structure/persistent_queue.hpp)・[persistent_stack.hpp](https://github.com/qandori/cp-library/blob/fad639cff427b0df6eec2269289322b863ea08fd/data_structure/persistent_stack.hpp)・[仕様](https://github.com/qandori/cp-library/blob/fad639cff427b0df6eec2269289322b863ea08fd/docs/persistent_queue.md)（fad639c、[CC0-1.0](https://github.com/qandori/cp-library/blob/fad639cff427b0df6eec2269289322b863ea08fd/LICENSE)）を確認。

- qandori は末尾と長さを版ごとに残し、直前の要素とジャンプ先を各要素に一つずつ持つ。等しい長さのジャンプを二つまとめる方法、空になったら末尾をリセットする処理、末尾・任意位置の参照を採用。C++ のルート型は導入せず、既存の整数の版番号と引数順を維持する。全履歴から木を組み直す一括検索は追加していない。
- [Nyaan の persistent-queue.hpp](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/data-structure/persistent-queue.hpp)（b3981ad、[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）は各頂点に祖先表を持ち、先頭の削除で値と版番号の組を返す。旧 `library` に同名のクラスは見当たらない。`library_codex` の `popleft` は版番号を返すので、戻り値は変更せず値は `front` で読む。
- [PersistentQueue](articles/sequence_structure/PersistentQueue.md) は各版の先頭番号も記録。更新は償却 $$O(1)$$、全履歴は更新数 $$Q$$ に対して $$O(Q+1)$$。版番号を剰余で丸めると存在しない版を読み書きできたため、Python のリストと同じ負の添字だけを許し、範囲外は IndexError にした。[PyPy 比較と不利な条件](PERSISTENT_QUEUE_BENCHMARK.md)。

### 複数の登録語の出現回数

2026-12-26（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [aho_corasick.hpp](https://github.com/qandori/cp-library/blob/bedd29ef7926eda7335f1720d994a658d369c1fa/string/aho_corasick.hpp)・[仕様](https://github.com/qandori/cp-library/blob/bedd29ef7926eda7335f1720d994a658d369c1fa/docs/aho_corasick.md)（bedd29e、[CC0-1.0](https://github.com/qandori/cp-library/blob/bedd29ef7926eda7335f1720d994a658d369c1fa/LICENSE)）を確認。

- qandori の固定文字集合版は遷移を補完し、`occurrences` は本文を読んでから全状態の訪問数を逆順に集約する。登録順、重複、空の語、終了位置を含まない一致区間は同じ。SIMD を使う補完処理や登録のやり直しは採用せず、既存の固定幅・辞書の両方を維持した。
- [kemuniku/cplib](https://github.com/kemuniku/cplib/blob/fc8f17fc18e064f116055a2d4092d80d58a8bbd5/src/cplib/str/aho_corasick.nim)（fc8f17f、[CC0-1.0](https://github.com/kemuniku/cplib/blob/fc8f17fc18e064f116055a2d4092d80d58a8bbd5/LICENSE)）は固定幅の遷移表と状態ごとの終端数を持ち、出力リンクで終点を列挙する。[maspypy の一般の Trie 用](https://github.com/maspypy/library/blob/c32048359ddeba8050cfe734de9848f4f7c3f821/string/aho_corasick_for_general_trie.hpp)（c320483）は整数辺の木で失敗リンクを構築する別用途。版のファイル一覧でライセンスを確認できず、移植していない。
- 旧 `library` に対応する公開クラスは見当たらない。[AhoCorasick](articles/string/AhoCorasick.md) の `count_by_pattern` は登録語の終点間だけを合算する方法と全状態をたどる方法を切り替える。登録数 $$P$$、本文長 $$T$$ に対して構築後は $$O(T+P+1)$$。[PyPy 比較](AHO_CORASICK_COUNTS_BENCHMARK.md)。

### 列の端に近い順位の選択

2026-12-26（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と 56d0e2a のファイル一覧を確認。列全体の一つの順位だけを求める専用項目は見当たらなかった。

- [offline_range_kth_smallest.hpp](https://github.com/qandori/cp-library/blob/56d0e2a56528ce24a09712eba4d329761a0b413f/data_structure/offline_range_kth_smallest.hpp)・[仕様](https://github.com/qandori/cp-library/blob/56d0e2a56528ce24a09712eba4d329761a0b413f/docs/offline_range_kth_smallest.md)（[CC0-1.0](https://github.com/qandori/cp-library/blob/56d0e2a56528ce24a09712eba4d329761a0b413f/LICENSE)）は半開区間ごとに 0 始まりの順位を指定し、答えを入力順で返す。座標圧縮と左右端・順位の配列でまとめて処理する。64 bit 以下の整数で異なる値の数を $$D$$ とすると $$O((N+Q)\log(D+1))$$。一つの値しか要らない場合にはこの前処理を入れない。
- [kemuniku/cplib の kth_element.nim](https://github.com/kemuniku/cplib/blob/fc8f17fc18e064f116055a2d4092d80d58a8bbd5/src/cplib/utils/kth_element.nim)（fc8f17f、[CC0-1.0](https://github.com/kemuniku/cplib/blob/fc8f17fc18e064f116055a2d4092d80d58a8bbd5/LICENSE)）の非破壊版はランダムな基準値と比較結果の配列を使う。元の列を並べ替えず、重複も数える点は共通。旧 `library` に同名の実装は見当たらない。[Search](articles/algorithm/Search.md) は乱数も比較結果の配列も追加せず、両端付近に限って等間隔の標本から候補の上限・下限を決める。分割回数による整列への切り替えは維持する。
- [CPython 3.10.14 の heapq](https://github.com/python/cpython/blob/v3.10.14/Lib/heapq.py)（[PSF-2.0](https://github.com/python/cpython/blob/v3.10.14/LICENSE)）は 1 個なら最小・最大を直接取得し、少数ならヒープを使う。前者を採用。後者は PyPy の標準関数を使って比較し、ほぼ逆順の列で入れ替えが多く遅いため採用しなかった。[PyPy 比較と標本の偏り](KTH_ELEMENT_BENCHMARK.md)。

### 選ぶ個数を大きく変える上位・下位の和

2026-12-26（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [super_multiset.hpp](https://github.com/qandori/cp-library/blob/56d0e2a56528ce24a09712eba4d329761a0b413f/data_structure/super_multiset.hpp)・[仕様](https://github.com/qandori/cp-library/blob/56d0e2a56528ce24a09712eba4d329761a0b413f/docs/super_multiset.md)（56d0e2a、[CC0-1.0](https://github.com/qandori/cp-library/blob/56d0e2a56528ce24a09712eba4d329761a0b413f/LICENSE)）を確認。12 月 18 日の版を調べたときと異なり、この版では上位・下位の和と任意の値の削除を同じ木が扱う。

- qandori は AVL 木の各頂点に重複数、部分木の個数・和・高さを保持する。異なる値の数を $$D$$ とすると更新・順位・和は $$O(\log(D+2))$$。0 始まりの順位、選択数が要素数を超えたら全要素、個数指定の削除は存在する分まで、値の区間は半開とする点を採用した。独自比較・永続化や多数の同義の検索操作は追加していない。
- [SumMultiset](articles/ordered_set/SumMultiset.md) は各配列を頂点番号で参照し、符号で左右を区別した経路をたどって反復で平衡を回復する。削除した領域は再利用する。順位と和は既存の TreapSet、WeightedWaveletMatrix に合わせて `kth`、`sum_k_smallest`、`sum_k_largest`。旧 `library` に同じ用途の公開クラスは見当たらなかった。
- [ei1333 の PrioritySumStructure](https://github.com/ei1333/library/blob/5b877b0d84925a027fafa142d3550f3b74efc0ea/structure/others/priority-sum-structure.hpp)（5b877b0、[Unlicense](https://github.com/ei1333/library/blob/5b877b0d84925a027fafa142d3550f3b74efc0ea/LICENSE)）はヒープの間を移動して選ぶ個数を変更する。[既存の TopKSum](articles/ordered_set/TopKSum.md) は同様に和を定数時間で取得でき、個数の変化が小さい入力で木より速い場合がある。切り替え処理や新たな依存を入れず、用途別に選ぶ。[PyPy 比較](SUM_MULTISET_BENCHMARK.md)。

### 行き先が一つのグラフの移動・距離・合流

2026-12-25（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [functional_graph.hpp](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/graph/functional_graph.hpp)・[level_ancestor.hpp](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/components/level_ancestor.hpp)・[仕様](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/docs/functional_graph.md)・[木への適用例](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/test/functional_graph_jump.test.cpp)（8c2a0e6、[CC0-1.0](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/LICENSE)）を確認。

- qandori は閉路の辺を外した木を行きがけ順に並べる。部分木の区間で距離を判定し、木の形に応じて配列上の移動、短い親たどり、長い経路の分解と標本表を使い分ける。前計算は時間・空間とも $$O(N)$$、64 ビットの移動と LCA は $$O(1)$$。閉路の入口が異なる 2 点に共通祖先はない。
- [Nyaan の functional-graph.hpp](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/graph/functional-graph.hpp)（b3981ad、[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）は Union-Find で閉路を作る辺を検出し、仮想根と重み付き逆辺を使う。本実装では閉路を 1 周分そのまま参照できるよう従来の入次数による分解を残した。旧 `library` に同名のクラスは見当たらない。
- [FunctionalGraph](articles/graph_connectivity/FunctionalGraph.md) では最大深さに合わせた祖先表も試したが、長い鎖では頂点数に応じた旧版とほぼ同じメモリが必要だった。未文書化の `up` を廃止し、重軽分解で構築を線形、距離を定数時間とした。移動と LCA は最悪 $$O(\log N)$$。十進文字列は扱わず、従来の整数の移動回数に対応する。既存の `jump` は保持。新たに `lca`、`subtree`、`vertex_at` を追加した。[PyPy 比較](FUNCTIONAL_GRAPH_BENCHMARK.md)。

### ダブリングの移動と重みの合計

2026-12-25（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [functional_graph.hpp](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/graph/functional_graph.hpp)・[仕様](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/docs/functional_graph.md)・[jump のテスト](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/test/functional_graph_jump.test.cpp)（8c2a0e6、[CC0-1.0](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/LICENSE)）を確認。

- qandori は各頂点から出る辺が 1 本のグラフを閉路と木に分ける。閉路上では移動回数の余りを使い、木では指定の深さの祖先を求める。前処理は時間・空間ともに $$O(N)$$。64 ビットの移動回数なら $$O(1)$$、十進文字列なら桁数に比例する。出発点の重みの合計は扱わない。こちらでは上限なしの移動に既存の `FunctionalGraph.move` があるので、今回この方式は移植していない。
- [Nyaan の doubling.hpp](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/misc/doubling.hpp)（b3981ad、[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）は行き先と累積値の組を持ち、上位から各桁を確認する。遷移先が −1 ならそこで打ち切る。[Doubling](articles/algorithm/Doubling.md) では全頂点に行き先が必要で、終点は自己ループとする。重みを省略したときに和の表を作らず、浮動小数点の加算順も保つため、別々の表を下位から引く設計を維持した。旧 `library` に同名の公開クラスは見当たらない。
- 宣言した上限と同じビット長でも、上限を超えたら拒否する。0 歩でも頂点を確認する。[PyPy 比較](DOUBLING_BENCHMARK.md) で、残りの歩数を右にずらしながら次の 1 まで進む方法を採用した。

### 整数の n 乗根

2026-12-25（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [kth_root.hpp](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/math/kth_root.hpp)・[仕様](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/docs/kth_root.md)・[提出用コード](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/submissions/kth_root_integer.cpp)（8c2a0e6、[CC0-1.0](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/LICENSE)）を確認。

- qandori は非負の 64 ビット整数と正の次数に対し、n 乗根を切り捨てる。固定幅で時間・空間は定数。平方根・低次数の近似を整数で補正し、高次数では小さい底のべき乗を表に持つ。Python では倍精度数のビット操作や逆数の表を使わず、平方根は sqrt、それ以外の近似にはべき乗を使った。最終判定は整数で行う。
- 旧 `library/number_theory/nth_root.py` の `nth_root(x, n, is_64bit=True)` は次数ごとの上限と二分探索で求める。こちらの [integer_nth_root(number, degree)](articles/algorithm/IntegerUtilities.md) はビット長で分岐する。64 ビットを超える場合も指定不要。0 の根は 0、1 乗根は入力そのもの。負の整数や正でない次数は ValueError。
- [Library Checker の公式解答](https://github.com/yosupo06/library-checker-problems/blob/1814c4e5205517e368bb57a8d1127eb961cfeaae/number_theory/kth_root_integer/sol/correct.cpp)（1814c4e、[Apache-2.0](https://github.com/yosupo06/library-checker-problems/blob/1814c4e5205517e368bb57a8d1127eb961cfeaae/LICENSE)）は二分探索。公式の [入力構成](https://github.com/yosupo06/library-checker-problems/blob/1814c4e5205517e368bb57a8d1127eb961cfeaae/number_theory/kth_root_integer/info.toml) と照合し、整数乗根の提出用コードから不要な依存を外した。ほかのモジュールの公開関数や旧名は変更しない。[PyPy 比較](INTEGER_ROOT_BENCHMARK.md)。

### Union-Find の経路圧縮と成分列挙

2026-12-24（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [dsu.hpp](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/data_structure/dsu.hpp)・[union_find_groups.hpp](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/components/union_find_groups.hpp)・[unionfind.cpp](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/submissions/unionfind.cpp)（8c2a0e6、[CC0-1.0](https://github.com/qandori/cp-library/blob/8c2a0e621da945f64194cde8f2c090b3f16a73e7/LICENSE)）を確認。

- qandori は根に負のサイズを持つ配列 1 本を使う。添字を検査し、小さい成分を大きい成分へ、同じ大きさなら第 2 引数側を第 1 引数側へつなぐ。探索中に親を祖父へ付け替える経路半減は、PyPy では連結判定だけの入力で速く、併合との混在で遅かった。成分列挙は根ごとの添字を使う点が共通で、こちらは全頂点を反復で走査し代表元順を保つ。
- [Nyaan の union-find.hpp](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/data-structure/union-find.hpp)（b3981ad、[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）は再帰で全圧縮し、併合の成否を返す。いずれもサイズ併合と経路圧縮で探索・併合は償却 $$O(\alpha(N))$$。こちらでは反復で全圧縮し、親が既に根なら書き戻さない。
- 旧 `library/UnionFind/UnionFind.py` の DSU は親とサイズが別配列で、標準では同じ大きさなら第 2 引数側が残る。既存の `library_codex` の代表元と列挙順は変更しない。添字を検査し、[members の巡回順](articles/union_find/EnumerateUnionFind.md)を例示した。公式問題の解答ではクエリ種別の整数変換を省き、出力を bytearray にまとめた。[PyPy 比較](UNION_FIND_BENCHMARK.md)。

### BIT の添字と区間和

2026-12-24（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [fenwick_tree.hpp](https://github.com/qandori/cp-library/blob/ef606462d4faddcdbb3fe8ec23cb8a7fbd6acb8d/data_structure/fenwick_tree.hpp)（ef60646、[CC0-1.0](https://github.com/qandori/cp-library/blob/ef606462d4faddcdbb3fe8ec23cb8a7fbd6acb8d/LICENSE)）を確認。

- qandori は内部を 1 始まりの配列で持ち、半開区間の和は両端の経路が合流したところで打ち切る。これを採用した。1 点取得は長さ 1 の区間和を呼ばず、その位置で終わる区間から余分な部分だけを引く。配列の間隔を空ける設定や AVX2 向けの実装は PyPy には移していない。
- [Nyaan の binary-indexed-tree.hpp](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/data-structure/binary-indexed-tree.hpp)（b3981ad、[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）は閉区間を累積和の差で扱う。どちらの実装も更新・区間和・境界探索は $$O(\log N)$$。正の目標値に対する lower_bound は要素の位置を返すので、先頭からの個数を返すこちらの bisect_left とは 1 ずれる。
- 旧 `library/SegTree/BIT.py` と共通の引数名・半開区間・探索結果は維持した。負の位置で更新が停止しない問題は [library_codex の BIT](articles/fenwick_tree/BIT.md) で修正。範囲外の位置・端点や逆順の区間は IndexError。[PyPy 比較](BIT_BENCHMARK.md)。

### 接頭辞ごとの出現回数

2026-12-24（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [prefix_function.hpp](https://github.com/qandori/cp-library/blob/ef606462d4faddcdbb3fe8ec23cb8a7fbd6acb8d/string/prefix_function.hpp)・[kmp.hpp](https://github.com/qandori/cp-library/blob/ef606462d4faddcdbb3fe8ec23cb8a7fbd6acb8d/string/kmp.hpp)・[z_algorithm.hpp](https://github.com/qandori/cp-library/blob/ef606462d4faddcdbb3fe8ec23cb8a7fbd6acb8d/string/z_algorithm.hpp)（ef60646、[CC0-1.0](https://github.com/qandori/cp-library/blob/ef606462d4faddcdbb3fe8ec23cb8a7fbd6acb8d/LICENSE)）を確認。

- qandori は接頭辞の表・周期・先頭と末尾の一致長を線形時間で求める。KMP はパターン 1 個の開始位置を重なりも含めて列挙し、空なら本文の長さに 1 を足した件数を返す。これらのファイルに全接頭辞の出現回数を一括で返す関数は見当たらない。
- [Nyaan の Z 配列](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/string/z-algorithm.hpp)（b3981ad、[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）は一致済みの区間を使って各開始位置の一致長を線形時間で求める。空列では空配列。旧 `library/string/Z_algorism.py` も同じ値を扱うが空列では先頭要素への代入ができない。
- [PrefixFunction](articles/string/PrefixFunction.md) に `prefix_counts(sequence, text=None)` を追加。自分自身なら各長さに 1 回分を置き、別の本文なら最長の一致長ごとに集計する。本文と連結する方法も線形時間だが、本文に比例する配列や区切り記号は不要なので採用しなかった。[PyPy 比較と集計方法](PREFIX_COUNTS_BENCHMARK.md)。

### 一次式の余りが指定区間に入る整数の個数

2026-12-23（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [math/floor_sum.hpp](https://github.com/qandori/cp-library/blob/ab0f176010afd7ee90f01f8361c2621b0900f724/math/floor_sum.hpp)（ab0f176、[CC0-1.0](https://github.com/qandori/cp-library/blob/ab0f176010afd7ee90f01f8361c2621b0900f724/LICENSE)）を確認。

- qandori は符号付き係数を正規化して床和を反復で求める。項数 0 の和は 0、法は正。一般化・モノイド版もあるが、通常版には整数と余りの下限を同時に指定する操作は見当たらない。固定幅整数の型切替は用いない。
- [Nyaan の math/floor-sum.hpp](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/math/floor-sum.hpp)（b3981ad、[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）は 0 始まりの 2 区間を、再帰的な床和 2 回の差で処理する。符号付き入力は Python の剰余で正規化し、商ごとの個数を 1 本の反復で数えた。どちらも $$O(\log(m+1))$$ 回の整数演算で、採用版は定数個の整数だけを保持する。
- 旧 `library/number_theory/floor_sum.py` の `floor_sum(n, m, a, b)` と引数の順は同じ。既存のキーワード名は維持した。余りの区間指定は [FloorSum](articles/number_theory/FloorSum.md) の `mod_affine_range_count` に統合し、モーメントや等差数列の列挙は追加しない。[PyPy 比較と数え方](FLOOR_SUM_BENCHMARK.md)。

### トポロジカル順序の一意性と辞書順最小

2026-12-23（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [graph/topological_sort.hpp](https://github.com/qandori/cp-library/blob/4a5655e3741ce03c740cc32dacaa0b17eb8ef8aa/graph/topological_sort.hpp)（4a5655e、[CC0-1.0](https://github.com/qandori/cp-library/blob/4a5655e3741ce03c740cc32dacaa0b17eb8ef8aa/LICENSE)）を確認。

- qandori は通常版で答えをキューとして兼用し、辞書順版では番号を順に走査しながら、通過済みの候補をヒープと整数集合で管理する。空グラフは空列、閉路は解なし。通常 $$O(V+E)$$、辞書順最小 $$O(E+V\log(V+1))$$。一意性の返り値は見当たらない。Python では候補数のしきい値は移植せず、番号 1 個の保持と 32 個ずつまとめたビット列を組み合わせた。
- [Nyaan の topological-sort.hpp](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/graph/topological-sort.hpp)（b3981ad、[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）は再帰 DFS の帰りがけ順を反転し、閉路なら空列。空グラフとの区別、辞書順最小、一意性の判定を同時に扱える入次数方式を保った。
- 旧 `library/graph/topological_sort.py` は受け取った入次数を書き換え、閉路でも途中の列を返す。既存の第 2 引数を保ち、入次数はキーワード `in_deg` で受けてコピーする。[隣接リスト](articles/graph/TopologicalSort.md) と [CSR](articles/graph/CSRGraph.md) の両方で閉路は None、一意性付きなら (None, False)。[PyPy 比較](TOPOLOGICAL_SORT_BENCHMARK.md)。
- [qandori の Dijkstra](https://github.com/qandori/cp-library/blob/4a5655e3741ce03c740cc32dacaa0b17eb8ef8aa/docs/dijkstra.md) は目標までの距離・経路を返す操作を分けている。既存 CSR 版は goal 指定時にも配列を返すため、未確定の頂点が残ることを説明し、打ち切り時のテストを追加した。

### 最長増加部分列の個数

2026-12-23（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [sequence/lis.hpp](https://github.com/qandori/cp-library/blob/f3518fd4c80ba70badd091d2c0623edbb17c4bbe/sequence/lis.hpp)（f3518fd、[CC0-1.0](https://github.com/qandori/cp-library/blob/f3518fd4c80ba70badd091d2c0623edbb17c4bbe/LICENSE)）を確認。

- qandori は狭義・広義を切り替え、各長さの末尾の最小値またはその位置を管理する。長さ・位置別の長さ・添字列の復元があり、空列の長さは 0。最大長を達成する添字列の個数を返す操作は見当たらない。
- [kemuniku の lis.nim](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/utils/lis.nim)（f835598、[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）は狭義の長さを求め、値列・添字列を別々に復元する。どちらも二分探索で全体が $$O(N\log N)$$。旧 `library` に該当する個数の API は見当たらなかった。
- [SequenceAlgorithms](articles/algorithm/SequenceAlgorithms.md) の既存の走査で各位置の長さを求め、同じ長さの次の位置を配列に記録する。狭義・広義とも個数の集計は $$O(N)$$ 回の整数演算。空列は 1 通り。法は個数だけに適用する。値の種類が少ない場合は BIT が有利だった。[PyPy 比較](LIS_COUNT_BENCHMARK.md)。

### グリッドの最寄りの始点・経路復元

2026-12-22（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [グラフの一覧](https://github.com/qandori/cp-library/tree/f3518fd4c80ba70badd091d2c0623edbb17c4bbe/graph)（f3518fd、[CC0-1.0](https://github.com/qandori/cp-library/blob/f3518fd4c80ba70badd091d2c0623edbb17c4bbe/LICENSE)）を確認。

- グリッド専用の BFS は見当たらなかった。[Dijkstra](https://github.com/qandori/cp-library/blob/f3518fd4c80ba70badd091d2c0623edbb17c4bbe/docs/dijkstra.md) は隣接リストまたは CSR を受け取り、全距離と、ゴール指定時の距離・経路を分けている。始点と終点を含め、到達不能なら距離 -1 と空列を返す約束を採用した。単位コストなので優先度付きキューは不要。
- [kemuniku の grid_to_graph](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/graph/grid_to_graph.nim)（f835598、[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）はマスを整数で表し、通行可能な隣接マスを無向辺で結ぶ。既定の 4 方向では整数 ID を使うが、辺は保存しない。任意の移動規則では一方向の移動も許す。
- 旧 `library/DFS・BFS/grid_BFS.py` はゴール到達時に探索を打ち切るが、到達不能だと距離表を返す。打ち切りを取り入れ、[GridBFS](articles/shortest_path/GridBFS.md) は既存の引数順と、距離だけなら -1 を返す仕様を保った。複数始点を同時にキューに入れ、経路は距離が 1 小さいマスを逆向きにたどる。[PyPy 比較](GRID_BFS_BENCHMARK.md)。

### 平行な 2 直線で凸多角形を挟む最小幅

2026-12-22（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と 2a7b1d0（[CC0-1.0](https://github.com/qandori/cp-library/blob/2a7b1d0b18623d9c5be1e57d5496c60bb2973071/LICENSE)）を確認。

- [geometry/convex.hpp](https://github.com/qandori/cp-library/blob/2a7b1d0b18623d9c5be1e57d5496c60bb2973071/geometry/convex.hpp) と [整数版](https://github.com/qandori/cp-library/blob/2a7b1d0b18623d9c5be1e57d5496c60bb2973071/integer_geometry/convex.hpp) の `convex_diameter` は最遠点対の添字と距離の二乗を返す。[共通処理](https://github.com/qandori/cp-library/blob/2a7b1d0b18623d9c5be1e57d5496c60bb2973071/components/packed_convex_hull.hpp) では空なら解なし、1 点なら距離 0。調べた凸包・多角形の API に平行線の最小幅は見当たらなかった。最遠点対は手元に `furthest_pair` がある。
- [kemuniku f835598 の凸多角形](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/geometry/convex_polygon.nim)（[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）の直径は、各辺に対する面積の増分を辺同士の外積で判定する。反対側の頂点を一方向に進める方法を採用した。最小幅は平行辺のどちらの端でも同じなので、同点の 2 頂点を別々に評価しない。
- 旧 `library/geometry/convex_hull.py` は凸包の構築のみ。[ConvexPolygon](articles/geometry/ConvexPolygon.md) の反時計回りの頂点列を流用し、追加配列なしで線形走査する。空・点・線分の幅は 0。整数座標では二乗した幅を厳密に比較し、返却時だけ分数にする。[PyPy 比較](MIN_WIDTH_BENCHMARK.md)。

### 列全体の周期・最小周期・先頭と末尾が一致する長さ

2026-12-22（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と 8903533（[CC0-1.0](https://github.com/qandori/cp-library/blob/89035335463732b57219abac9b03b968dfea31db/LICENSE)）を確認。

- [prefix_function.hpp](https://github.com/qandori/cp-library/blob/89035335463732b57219abac9b03b968dfea31db/string/prefix_function.hpp) は各接頭辞について先頭と末尾で一致する長さを配列に持ち、短い一致へ順にたどる。周期は列長を含み、先頭と末尾の一致長は空列と列全体を除く。空列の最小周期は 0。この定義を使い、列長を割り切る周期だけを返す `exact=True` を加えた。
- [Z 配列](https://github.com/qandori/cp-library/blob/89035335463732b57219abac9b03b968dfea31db/string/z_algorithm.hpp) は先頭との一致長を使い、一部の型や長さで SIMD を利用する。[kemuniku f835598](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/str/zalgorithm.nim)（[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）の一致長を再利用する線形走査は既存の [ZAlgorithm](articles/string/ZAlgorithm.md) と同じ方針。旧 `library/string/Z_algorism.py` は一致区間の両端を管理する。空列に対する先頭要素への代入は引き継がない。
- [run_enumerate.hpp](https://github.com/qandori/cp-library/blob/89035335463732b57219abac9b03b968dfea31db/string/run_enumerate.hpp) と既存の `RunEnumeration` は、同じ並びが 2 回以上続く極大区間と周期の組を求める。文字列全体の周期の列挙は別の操作なので統合しない。
- [PyPy 比較](PERIODS_BENCHMARK.md) では Z 配列の走査より接頭辞の表をたどる方法が周期列挙で有利だった。[PrefixFunction](articles/string/PrefixFunction.md) に既存の `prefix_function` を移し、KMP 検索も同じ関数を使う。従来の `StringSearch` からの import は引き続き可能。周期だけなら接尾辞配列は不要。

### 固定長ビット列で区間の 1 を数える・区間を更新する

2026-12-21（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と 9b7653c（[CC0-1.0](https://github.com/qandori/cp-library/blob/9b7653ccda844d97580d28a0613a6aa0f8fa73c9/LICENSE)）を確認。

- [DynamicBitset](https://github.com/qandori/cp-library/blob/9b7653ccda844d97580d28a0613a6aa0f8fa73c9/data_structure/dynamic_bitset.hpp) は 64 ビット配列で半開区間の両端をマスクし、区間がまたがる語数に比例する時間で数える。空区間は 0。区間の代入と反転もある。[FenwickBitset](https://github.com/qandori/cp-library/blob/9b7653ccda844d97580d28a0613a6aa0f8fa73c9/components/fenwick_bitset.hpp) はブロック別の個数を木で管理する。大きな整数同士の集合演算を保ち、通常利用の更新に別の木を持たせないため後者は採用しなかった。
- [kemuniku の BitVector](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/collections/bitvector.nim)（f835598、[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）と既存の [WaveletMatrix](../range_query/WaveletMatrix.py) は 64 ビットごとの累積個数を使う。後者の `rank(l, r, x)` は整数列中の値 x の頻度を求めるもので、ビット列の直接更新には使えない。
- 旧 `library` に対応するクラスは見当たらない。[BitSet](articles/ordered_set/BitSet.md) は整数のまま保持し、既存の `count()` を区間指定にも対応させた。32 ビットなら符号付き 64 ビット整数に収まるので、前計算を指定したときだけ 32 ビット単位で分けて累積個数を作る。更新時は破棄する。前計算なしでは区間が短くても列全体の長さに比例する場合がある。[PyPy 比較](BIT_SET_BENCHMARK.md)。

### 木の各頂点から最も遠い頂点と距離

2026-12-21（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と bb43218（[CC0-1.0](https://github.com/qandori/cp-library/blob/bb432188e8e2573f14bcabf0f62c1d6d8f53966a/LICENSE)）を確認。

- [tree_diameter](https://github.com/qandori/cp-library/blob/bb432188e8e2573f14bcabf0f62c1d6d8f53966a/tree/tree_diameter.hpp) は辺番号の XOR を使って葉を取り除き、直径の長さと経路を返す。空なら長さ 0 と空列。[tree_center](https://github.com/qandori/cp-library/blob/bb432188e8e2573f14bcabf0f62c1d6d8f53966a/tree/tree_center.hpp) も葉を取り除き、辺数で中心を求める。どちらも線形時間。こちらは隣接リストを直接使い、既存の直径の経路順と中心の返り値を維持した。
- [全方位木 DP の例](https://github.com/qandori/cp-library/blob/bb432188e8e2573f14bcabf0f62c1d6d8f53966a/test/rerooting_diameter.test.cpp) は距離と頂点番号の組の最大を取る。同点では大きい番号を選ぶ。[kemuniku f835598](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/tree/diameter.nim)（[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）は親と辺の重みを配列に記録し、子から順に直径を求める。
- 旧 `library/tree/diameter.py` は経路だけを返す。[TreeDiameter](articles/tree/TreeDiameter.md) に追加した `tree_farthest` は距離と終点を別々の配列で返す。隣接順に依存せず同点は最小番号。負の辺でも使えるように、直径の両端だけを調べる方法は使わず、自分を含めて各方向の候補を比較する。[全方位木 DP との PyPy 比較](TREE_FARTHEST_BENCHMARK.md)。

### 辞書順で隣の順列に移動する・値の重複を除く

2026-12-21（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と bb43218 の [permutation_rank](https://github.com/qandori/cp-library/blob/bb432188e8e2573f14bcabf0f62c1d6d8f53966a/sequence/permutation_rank.hpp)（[CC0-1.0](https://github.com/qandori/cp-library/blob/bb432188e8e2573f14bcabf0f62c1d6d8f53966a/LICENSE)）を確認。順位の変換には既存の `FactorialNumberSystem` があるが、任意の比較可能な値を含む列で一つ進めるだけなら順位を計算する必要はない。旧 `library` に同名の操作は見当たらない。

[kemuniku/cplib f835598](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/utils/itertools.nim)（[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）の `distinct_permutations` はソートして全長の順列を順に作る。[Permutations](articles/combinatorics/Permutations.md) では前後とも末尾の交換と反転でリストを書き換える。端では逆の端へ戻して False を返す。重複を含む部分順列は使える添字を配列でつなぎ、同じ深さでは等しい値を飛ばす。値が異なれば [itertools.permutations](https://docs.python.org/ja/3/library/itertools.html#itertools.permutations) を使う。組合せや直積には標準関数があるのでラッパーは追加しない。

### 整数分割を一つずつ取り出す・項数を指定する

2026-12-21（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と bb43218 の [partition_number](https://github.com/qandori/cp-library/blob/bb432188e8e2573f14bcabf0f62c1d6d8f53966a/math/partition_number.hpp)・[single_partition](https://github.com/qandori/cp-library/blob/bb432188e8e2573f14bcabf0f62c1d6d8f53966a/math/single_partition.hpp)（[CC0-1.0](https://github.com/qandori/cp-library/blob/bb432188e8e2573f14bcabf0f62c1d6d8f53966a/LICENSE)）を確認。前者は上限までの分割数列、後者は一つの分割数を FPS の逆数から求める。0 の分割数は 1。どちらも分割の中身を列挙する関数ではなく、既存の `PartitionNumbers` とは別に扱う。

- [nachia の 82b31d5](https://github.com/NachiaVivias/cp-library/blob/82b31d525be25f066781808f0bbacd0ac1eabd5e/Cpp/Include/nachia/set/enumerate-paritions.hpp)（[CC0-1.0](https://github.com/NachiaVivias/cp-library/blob/82b31d525be25f066781808f0bbacd0ac1eabd5e/LICENSE)）は小さい和の分割を使い、0 から上限までの分割を CSR 形式で保存する。こちらも `integer_partitions_up_to` は上限を含む。和を一つだけ指定したときは、それより小さい和の一覧を持たない。
- 旧 `library` に同名の関数は見当たらない。[IntegerPartitions](articles/combinatorics/IntegerPartitions.md) の返り値と順序を維持し、一つずつ返す操作と項数指定を追加。項数を K に固定したときは長さ K の配列を直接更新する。出力 1 件あたり O(K+1) 時間で、他の項数は調べない。[PyPy 比較](INTEGER_PARTITIONS_BENCHMARK.md)。

### 固定幅の区間の最小値・最大値とその位置

2026-12-20、[qandori の索引](https://qandori.github.io/cp-library/) と 94ed5b2 の [SlidingWindowAggregation](https://github.com/qandori/cp-library/blob/94ed5b26cdc1a86287622ac4cf25859844b26401/data_structure/sliding_window_aggregation.hpp)・[CC0-1.0](https://github.com/qandori/cp-library/blob/94ed5b26cdc1a86287622ac4cf25859844b26401/LICENSE) を確認。値と集約値を配列で管理し、末尾への追加と先頭の削除は償却定数回の演算、空の積は単位元。旧 `library/data_structure/SWAG.py` と同様に区間を自分で動かす。調べた範囲では、全区間の極値の添字を一度に返す関数は見当たらない。

- [Nyaan の b3981ad](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/data-structure/sliding-window-minimum.hpp)（[CC0-1.0](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/LICENSE)）は deque に候補の添字を保持する。同値なら後の値を残し、幅に達する前の答えと先頭の 0 も含める。こちらは従来どおり指定幅の区間だけを返す。
- [suisen の c49e847](https://github.com/suisen-cp/cp-library-cpp/blob/c49e847ae29ed11510ad9cd7713f5ec77ddf20b1/library/datastructure/sliding_window_minimum.hpp)（[CC0](https://github.com/suisen-cp/cp-library-cpp/blob/c49e847ae29ed11510ad9cd7713f5ec77ddf20b1/README.md#license)）は左右の端を動かし、比較方法によって同値のどちらを選ぶか指定できる。位置を取得する操作を参考にした。既存の [SlidingWindowMinimum](articles/sequence_structure/SlidingWindowMinimum.md) では右端を残す比較を標準とし、左端も選べるようにした。固定幅なので候補は長さ K の配列一つで管理する。[PyPy 比較](SLIDING_WINDOW_BENCHMARK.md)。

### 一般グラフの最大重みマッチング

2026-12-20、[qandori の索引](https://qandori.github.io/cp-library/) と a8a2d35 の [一般グラフの仕様](https://github.com/qandori/cp-library/blob/a8a2d3542b80f0035d192f03fcc4f2fdaa45b43c/docs/general_weighted_matching.md)・[密なグラフ向けの Blossom](https://github.com/qandori/cp-library/blob/a8a2d3542b80f0035d192f03fcc4f2fdaa45b43c/components/weighted_blossom.hpp)・[CC0-1.0](https://github.com/qandori/cp-library/blob/a8a2d3542b80f0035d192f03fcc4f2fdaa45b43c/LICENSE) を確認。自己ループと非正重みを無視し、多重辺の最大値を使う点は共通。参照先の `build()` は重み合計を返す。こちらは従来どおり `run()` が相手の配列を返し、成分ごとの別解法への切り替えや計算後の辺追加は扱わない。

双対変数の変化量を累積し、各候補が選べる時刻を記録する。縮約用の端点は奇閉路が現れたときだけ持つ。未マッチの単独頂点からの候補を次の探索に持ち越し、密なグラフでの全辺の調べ直しを減らした。[PyPy の比較と適用条件](GRAPH_ALGORITHMS_BENCHMARK.md#一般マッチングの再測定)。

### 辺・頂点を一つ除いた後の連結性

2026-12-20（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と 79c2ed5 の [LowLink](https://github.com/qandori/cp-library/blob/79c2ed55a637c5e6b157b86b09ee423c578bbe6e/graph/low_link.hpp)・[BlockCutTree](https://github.com/qandori/cp-library/blob/79c2ed55a637c5e6b157b86b09ee423c578bbe6e/graph/block_cut_tree.hpp)・[CC0-1.0](https://github.com/qandori/cp-library/blob/79c2ed55a637c5e6b157b86b09ee423c578bbe6e/LICENSE) を確認。LowLink は辺番号付き CSR を反復 DFS でたどり O(N+M) で橋と関節点を列挙する。親辺だけを番号で飛ばすので平行な辺は区別できる。BlockCutTree は頂点から森の節点への対応とブロックの頂点列を返す。調べた両ファイルには任意の削除後の連結判定や成分サイズの直接の問い合わせは見当たらない。

- [kemuniku/cplib f835598](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/graph/lowlink.nim)（[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）は親、行きがけ・帰りがけ順、橋の両端を保存する。旧 `library/graph/lowlink.py` は隣接リストを取り関節点と橋の両端を返す。並行する辺を一本ずつ除くには端点だけでは指定できない。
- [CutConnectivity](articles/graph_connectivity/CutConnectivity.md) は既存の `LowLink` の親辺と訪問順を再利用する。通常の橋列挙に新たな配列を負担させず、問い合わせる場合だけ切り離される部分木の区間を平坦な配列にまとめる。辺は O(1)、頂点は次数 d に対して O(log(d+2))。もともと非連結な場合も扱う。橋の列や距離を求める `BridgeForest` は変更しない。[既存の分解・BFS との比較](CUT_CONNECTIVITY_BENCHMARK.md)。

### 凸多角形の極点と接線

2026-12-20（日本時間）、[qandori の索引](https://qandori.github.io/cp-library/) と [79c2ed5 の整数多角形](https://github.com/qandori/cp-library/blob/79c2ed55a637c5e6b157b86b09ee423c578bbe6e/integer_geometry/polygon.hpp)・[多角形](https://github.com/qandori/cp-library/blob/79c2ed55a637c5e6b157b86b09ee423c578bbe6e/geometry/polygon.hpp)・[動的凸包](https://github.com/qandori/cp-library/blob/79c2ed55a637c5e6b157b86b09ee423c578bbe6e/geometry/dynamic_convex_hull.hpp)・[整数版](https://github.com/qandori/cp-library/blob/79c2ed55a637c5e6b157b86b09ee423c578bbe6e/integer_geometry/dynamic_convex_hull.hpp)・[仕様](https://github.com/qandori/cp-library/blob/79c2ed55a637c5e6b157b86b09ee423c578bbe6e/docs/dynamic_convex_hull.md)・[CC0-1.0](https://github.com/qandori/cp-library/blob/79c2ed55a637c5e6b157b86b09ee423c578bbe6e/LICENSE) を確認。調べた静的多角形には接点対の検索は見当たらない。動的凸包の `support` は上下の凸鎖を分け、内積を最大にする頂点を O(log H) で返す。空なら値なし、同点なら任意。H は凸包の頂点数。

- [kemuniku/cplib f835598 の凸多角形](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/geometry/convex_polygon.nim)（[CC0-1.0](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/LICENSE)）では連続する重複と辺の途中の点を除いて内外判定する。こちらは従来の `points`、`n` を保ち、検索用の頂点だけを絞る。既定では従来どおり 3 点以上の全共線入力を拒否する。
- 旧 `library/geometry/convex_hull.py` は凸包の構築用。固定した多角形の検索には更新用の木を持たず、既存の [ConvexPolygon](articles/geometry/ConvexPolygon.md) に統合した。`support` は同点なら辞書順最小。内積値は返した座標から求められるので別名や値専用メソッドは追加しない。`tangents` は外部の点から見える辺の列を探し、両端の座標を返す。[PyPy 比較と境界条件](CONVEX_POLYGON_BENCHMARK.md)。

### 接尾辞配列で出現位置の範囲を求める

2026-12-19、[qandori の索引](https://qandori.github.io/cp-library/) と 998800b の [接尾辞配列](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/string/suffix_array.hpp)、[接尾辞木の仕様](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/docs/suffix_tree.md)・[実装](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/string/suffix_tree.hpp)、[CC0-1.0](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/LICENSE) を確認。検索は配列の構築関数とは別の接尾辞木にある。木は親・深さ・接尾辞配列の区間を保持する。長さ M の文字列の検索は O(M)、整数列は値の種類数を D として O(M log D)。頂点の出現区間は O(1) で、位置の列挙は接尾辞の辞書順。空文字列は末尾も含む N+1 箇所。

- 旧 `library/string/string.py` は接尾辞配列と最長共通接頭辞長を使う。現行の [SuffixArray](articles/string/SuffixArray.md) に既に検索・件数・位置列挙があるので別の木は追加しない。空の接尾辞は含めず、空の検索語は従来どおり N 箇所。[KMP](articles/string/StringSearch.md) では N+1 箇所。
- 本文内の部分文字列は順位が分かるため、一致区間の両端だけを探す。通常の検索語は最悪 O((M+1) log(N+2))、同じ本文の部分文字列は区間最小値の前処理後 O(log(N+2))。[PyPy 比較と不利な条件](SUFFIX_SEARCH_BENCHMARK.md)。

### 整数集合の区間内の個数と順位

2026-12-19、[qandori の索引](https://qandori.github.io/cp-library/) と [998800b の仕様](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/docs/interval_set.md)、[実装](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/data_structure/interval_set.hpp)、[内部木](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/components/interval_tree.hpp)、[CC0-1.0](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/LICENSE) を確認。古い手元の ceec97a では区間を走査するが、この版は高さで平衡を保つ木に部分木の被覆長を持つ。`count(l,r)` は半開区間内の整数の個数で空区間は 0、計算量は O(log I)。区間更新は O(log I + K)。I は区間数、K は触れる区間数。

- 同じ考え方を既存の [RangeSet](articles/ordered_set/RangeSet.md) に適用。左端をキーとする Treap の配列に集計を加える。通常の TreapSet は変更しない。更新は従来と同じ期待 O((K+1) log(I+2)) で、逆向きの区間も空扱い。
- 旧 `library` に同名の区間集合はなく、整数の選択は TreapSet と同じ `kth(index)` にした。参照版の公開操作にはこの順位検索は見当たらず、左部分木の個数と現在の区間幅から選択する。区間の本数は従来どおり `len`、整数の総数は `covered_length`。
- 常時集計は更新が遅くなるため不採用。3 本以上に交わる `count` か有効な `kth` の初回に O(I) で作り、以降は期待 O(log(I+2))。[PyPy での比較](RANGE_COUNT_BENCHMARK.md)。

### 値を入れ替えながら上位・下位の和を取る

2026-12-18に [qandori の索引](https://qandori.github.io/cp-library/) と [998800b のソースとライセンス（CC0-1.0）](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/LICENSE) を確認した。[PyPy の比較とメモリの注意点](TOPK_BOUNDARY_BENCHMARK.md)

- [double_ended_priority_queue.hpp](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/data_structure/double_ended_priority_queue.hpp) は1つの配列で両端の値を管理し、最小・最大の取り出しが対数時間。重複は扱えるが任意の値の削除や上位の和とは操作が異なる。[offline_range_kth_smallest](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/docs/offline_range_kth_smallest.md) は静的な列への一括問い合わせ。調べた索引と data_structure には同じ更新と和を持つ専用構造は見当たらなかった。
- [ei1333 の PrioritySumStructure](https://github.com/ei1333/library/blob/5b877b0d84925a027fafa142d3550f3b74efc0ea/structure/others/priority-sum-structure.hpp)（[Unlicense](https://github.com/ei1333/library/blob/5b877b0d84925a027fafa142d3550f3b74efc0ea/LICENSE)）の境界との比較、個数変更、順位取得を照合。4本の優先度付きキューを直接持つ実装は移植せず、削除予約を自動回収する既存のErasableHeapを2つ使う。順位が存在しない場合はこちらではNoneとした。
- 旧 library には対応する公開操作が見当たらない。既存のTopKSumにset_kとkthを追加。以前不採用だった個数辞書の再構築は再試行せず、辞書自体を廃止した。個数を大きく変える場合は [SumMultiset との比較](SUM_MULTISET_BENCHMARK.md)を参照。

### 固定範囲の整数集合

2026-12-18に同じ qandori 998800b（CC0-1.0）の [PredecessorSet](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/components/predecessor_set.hpp) と[仕様](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/docs/predecessor_set.md) を確認。どちらも64分木で前後を検索し、指定値を含む。参照版は各層を1配列に格納し、nextの不在はn、prevは-1。こちらの[FastSet](articles/ordered_set/FastSet.md)は層ごとの配列で、どちらも不在は-1。空のminとmaxはValueError。検索の戻り値は変えない。

- 同版の一括構築は0/1文字列や64ビット整数列を葉に詰め、非空の語から上の層を構築する。こちらは各層の配列を維持し、`FastSet.from_bits` で文字列かbytesを受ける。64桁ずつ逆順で読み、左端を0番にする。全登録は `range(size)`、まばらな0/1列は1の位置だけを探す。[構築と公式ケースの比較](FAST_SET_BUILD_BENCHMARK.md)
- [旧WordsizeTree](../../library/data_structure/WordsizeTree.py) は上限が固定で空集合からの追加。現在の `FastSet(size, values)` は従来どおり整数の列を受ける。bytesの解釈を途中で変えないため0/1列は別の作り方にした。
- XOR最小・最大はBinaryTrieにあり、重ねて追加しない。

### 次数を満たす木と Prüfer 列

2026-12-18に [qandori の索引](https://qandori.github.io/cp-library/) と [参照版 c8f3cd4 の CC0-1.0](https://github.com/qandori/cp-library/blob/c8f3cd4e551b6c07af050c3dad7dbfe3cdb06626/LICENSE) を確認。旧 `library` には対応する公開 API が見当たらなかった。[PyPy 比較・採用しなかった案](TREE_CONSTRUCTION_BENCHMARK.md)

- [tree/prufer_code.hpp](https://github.com/qandori/cp-library/blob/c8f3cd4e551b6c07af050c3dad7dbfe3cdb06626/tree/prufer_code.hpp) と[仕様](https://github.com/qandori/cp-library/blob/c8f3cd4e551b6c07af050c3dad7dbfe3cdb06626/docs/prufer_code.md) は最小の葉を外す線形の符号化・復号で、標準形式の空列は頂点数の指定で区別する。こちらも復号先の隣接リストに直接追加し、最後の辺を別に扱う。葉の探索は PyPy で開始位置つきの `index` を採用。既存の辺リスト出力と拡張形式も残す。符号化は参照版の隣接頂点の XOR への置換を見送り、連結性も調べる既存の親配列を維持した。
- [construction](https://github.com/qandori/cp-library/tree/c8f3cd4e551b6c07af050c3dad7dbfe3cdb06626/construction) と索引に、次数を指定して直径最大の木を作る専用操作は見当たらなかった。一般グラフの `realize` は連結性を保証しない。次数2以上の頂点を道でつなぎ、両端と各頂点の不足分に葉を付ける `realize_tree` を [DegreeSequence](../graph/DegreeSequence.py) に追加した。符号列を介さず、リスト・タプル入力は出力以外の領域が一定。
- [CP-Algorithms の解説](https://github.com/cp-algorithms/cp-algorithms/blob/00b7b3fa52cb701bb03fdd29aeee89e19139d55a/src/graph/pruefer_code.md)（[本文 CC BY-SA 4.0](https://cp-algorithms.com/graph/pruefer_code.html)）では次数と符号の出現回数の関係を照合した。記述やソースの転用はせず、比較用に番号順の符号を生成した。

符号化は2026-12-19（日本時間）に [qandori 998800b の実装](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/tree/prufer_code.hpp)・[仕様](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/docs/prufer_code.md)・[CC0-1.0](https://github.com/qandori/cp-library/blob/998800b65ffcb20686c492b0933834b9b13d3090/LICENSE) を再確認。標準形式は2頂点以下で空列。最大番号の頂点を最後に残し、最小の葉の探索位置を戻さない線形走査は共通。参照版は次数と隣接番号のXORを持つ。次数の総和とXORだけでは親への逆辺の重複・欠落を区別できないため、この表現は採用しない。

こちらは次数欄に外した葉の親を記録し、逆辺の検査に使う。旧版の親配列・走査順はともに不要。拡張形式も同じ処理で返す。キュー再利用案は平衡二分木ではわずかに速いが、星やランダム木で不利。[符号化の比較と検査の根拠](PRUFER_ENCODE_BENCHMARK.md)。次の別分野の候補は、RangeSetで区間内の被覆個数を求める方法と、通常の更新にかかる追加コストの比較。

### 未整列の半開区間と整列済みのキーの一括構築

2026-12-17に [qandori の索引](https://qandori.github.io/cp-library/) と [参照版 85324ab の CC0-1.0](https://github.com/qandori/cp-library/blob/85324ab3a80df64d5f2e614b1b3f5af152f00c3c/LICENSE) を確認。旧 `library` には同名の API がなく、既存の `RangeSet` と `TreapSet` のコンストラクタに統合した。[PyPy 比較と不利な条件](INTERVAL_BUILD_BENCHMARK.md)

- [interval_set.hpp](https://github.com/qandori/cp-library/blob/85324ab3a80df64d5f2e614b1b3f5af152f00c3c/data_structure/interval_set.hpp) は左端で基数ソートし、接する区間も結合する。[interval_tree.hpp](https://github.com/qandori/cp-library/blob/85324ab3a80df64d5f2e614b1b3f5af152f00c3c/components/interval_tree.hpp) は整列済みの列を中央で分け、部分木の被覆長を持つ。こちらは整数の幅を制限せず、入力中に連続して重なる区間をまとめ、必要なときだけ残った組を左端でソートする。逆向きの区間は参照版の表明と異なり、従来の `add` と同様に無視する。区間内の被覆長の高速取得は通常の集合にも追加領域が必要となるので保留。
- [lazy_reversible_treap.hpp](https://github.com/qandori/cp-library/blob/85324ab3a80df64d5f2e614b1b3f5af152f00c3c/data_structure/lazy_reversible_treap.hpp) は列を優先度順のスタックで構築する。キー集合では昇順・降順の間だけ同じ原理を使い、スタックには既存の親配列を使う。重複を読み飛ばし、順番が崩れた時点でサイズを確定して通常の追加に戻す。全件のコピーも再帰も不要。

### 次数列と0–1行列の構築

2026-12-17に [qandori の索引](https://qandori.github.io/cp-library/) と [参照版 34d6514 の CC0-1.0](https://github.com/qandori/cp-library/blob/34d651419641262a381a249de1cee68f81988aed/LICENSE) を確認。[DegreeSequence](../graph/DegreeSequence.py) の判定と構築で次数の度数表を共有する。旧 `library` に対応する公開関数は見つからなかった。[PyPy 比較](DEGREE_SEQUENCE_BENCHMARK.md)

- [construction/havel_hakimi.hpp](https://github.com/qandori/cp-library/blob/34d651419641262a381a249de1cee68f81988aed/construction/havel_hakimi.hpp) は次数ごとの連結リストから頂点を抜き、選んだ組を再走査して戻す。こちらは既存の `is_graphical` で使う Erdős–Gallai の条件を先に検査し、不可能なら辺を作らない。次数順の配列で、同次数の先頭から選ぶことで再挿入を省いた。構築は `O(N + M)`。辺の組合せと順序は旧ヒープ版と異なり得る。
- [construction/gale_ryser.hpp](https://github.com/qandori/cp-library/blob/34d651419641262a381a249de1cee68f81988aed/construction/gale_ryser.hpp) は行全体を確保し、残り列和の順序を回転で保つ。こちらは左右合計と Gale–Ryser の条件で `O(L + R)` 判定し、同じ次数順の配列で1の位置だけを `O(L + R + M)` で構築。左右の番号は独立。行列を常に作る案は疎な入力で領域が大きく採用しない。
- [maspypy の graph/degree_sequence.hpp](https://github.com/maspypy/library/blob/ede5df59c235e19937893bff5fc59c6f94aa06d4/graph/degree_sequence.hpp) は次数順のグループを使い、選択後に個数をまとめて変更する。参照版にライセンスの明示が見つからず、操作と計算量の照合に限った。こちらは接続先を次数の小さい方から処理し、各グループの先頭を即時に更新する。木に限定した構築は今回の対象外。

次数を指定した木は [Prüfer 列の復号と比較済み](TREE_CONSTRUCTION_BENCHMARK.md)。

### 数列・文字列・木・線形代数と彩色

2026-12-17に[qandori/cp-libraryの参照版](https://github.com/qandori/cp-library/tree/141ca313d713abb95bab42e5a6362bc30497f977)（[CC0-1.0](https://github.com/qandori/cp-library/blob/141ca313d713abb95bab42e5a6362bc30497f977/LICENSE)）で確認した差。PyPyでの比較：[文字列と静的な列](PALINDROME_THRESHOLD_BENCHMARK.md)・[木と区間辺](TREE_INDEX_BENCHMARK.md)。

| 分野・参照ファイル | 手元の実装 | 判断と次の検証 |
| --- | --- | --- |
| 文字列 `string/double_ended_eertree.hpp` | [DequePalindromicTree](../string/DequePalindromicTree.py) | 既存の3値の返り値を維持し、リンクの深さを加減する `palindrome_count` を追加。総出現回数を毎回計算し直すより速く、出現の管理とリンクの参照数は1本の配列にまとめられる。 |
| 静的な列 `data_structure/static_threshold_search.hpp` | [StaticThresholdSearch](../range_query/StaticThresholdSearch.py) | 更新不要なら16要素ごとの極値だけを木で管理する。左右両方向を同じ木で検索でき、比較条件は構築時と検索時に指定する。更新する場合は引き続きSegTreeを使う。 |
| 木 `tree/lca.hpp` | [LCA](../tree/LCA.py)・[EulerTour](../tree/EulerTour.py) | 祖先判定と行きがけ順の部分木区間を追加。往復列の出入りの時刻を流用し、行きがけ順専用の配列は持たない。 |
| 親配列 `tree/subtree_index.hpp` | [SubtreeIndex](../tree_query/SubtreeIndex.py) | 距離や経路が不要なら親配列から直接構築。根が複数の森にも対応し、子・兄弟リンクと結果の配列を兼用する。 |
| 区間辺 `graph/range_edge_graph.hpp` | [RangeEdgeGraph](../graph/RangeEdgeGraph.py) | 元の頂点だけに戻す original_path を追加。補助頂点の番号は固定せず、区間間の辺に必要な中継頂点を最大1個に抑える。 |
| 数列 `sequence/lis.hpp` | [SequenceAlgorithms](../algorithm/SequenceAlgorithms.py) | `lis` の呼び方と復元時の3要素はそのまま。各位置を末尾にする長さを返す `lis_lengths` を追加。末尾が伸びる場合は二分探索を省略し、長さのみなら復元用配列を作らない。 |
| 重み付きの数列 `sequence/weighted_lis.hpp` | [WeightedLIS](../optimization/WeightedLIS.py) | 最大重み、添字と値の復元、各位置で終わる最大重みに対応。空列禁止も指定できる。非正の重みは全体の最大値だけを求める際に省略できるが、各位置を末尾にするときは含める。 |
| 線形代数 `math/xor_basis.hpp` | [XorBasis](../linear_algebra/XorBasis.py) | `count_less`、`lower_bound`、`predecessor` は XOR 後の値で比較する。手元では簡約基底を保持しているので、上位から直接たどり必要な値を取得する。該当しない値は既存の順位検索に合わせて -1。 |
| 彩色 `math/polya.hpp`・`math/burnside.hpp` | [Polya](../combinatorics/Polya.py) | 置換群の巡回型を集計し、彩色数と巡回指標を計算する。余りは群の大きさを掛けた法で計算してから割る。円周だけなら全置換を作らずに済む `necklace` を追加。 |

[LIS・XOR の境界探索・彩色の PyPy 比較](LIS_XOR_POLYA_BENCHMARK.md)

## 初回調査の参照版（2026-11-16）

- [kemuniku/cplib](https://github.com/kemuniku/cplib/tree/f835598fec8e14039cf654a67f0244e0a654d035): `f835598fec8e14039cf654a67f0244e0a654d035`、Nim、CC0-1.0。
- [qandori/cp-library](https://github.com/qandori/cp-library/tree/ceec97a52d734d23f762b9c5e322b2b53df0cf9e): `ceec97a52d734d23f762b9c5e322b2b53df0cf9e`、C++、CC0-1.0。

全ソースの実装監査や、C++/Nim版との実行時間比較は未完了。以下は仕様を照合した機能単位の記録。

## 対応する機能

| 参照機能 | 対応先 | 方針 |
| --- | --- | --- |
| kemuniku `str/edit_distance_bitset.nim`、qand `string/edit_distance.hpp` | `string_sequence/EditDistance.py` | 既存の距離APIを多倍長整数のMyers法へ変更。hash不能な列は従来DPを保持。閾値付き距離も追加 |
| qand `data_structure/mo_with_updates.hpp` | `optimization/MoWithUpdates.py` | 更新前後の値をclassで保持し、利用者のcallbackを追加・削除・答え取得の3つに減らす |
| qand `graph/difference_constraints.hpp` | `shortest_path/DifferenceConstraints.py` | 解復元と差の上下限。負辺を扱い、解のpotentialでDijkstra用の非負辺へ変換 |
| qand `math/linear_diophantine.hpp` | `number_theory/LinearDiophantine.py` | 半開長方形内の解の個数とk番目。全解listを保持しない |
| 既存の対数微分復元の未採用メモ | `fps/SparseFormalPowerSeries.py` | B F'=A Fの係数比較を既存moduleへ追加 |
| [qandori IntervalSet](https://qandori.github.io/cp-library/data_structure/interval_set.hpp.html) | `ordered_set/RangeSet.py` | 指定値を含む前後検索と、半開区間の全包含・交差判定。点のcontainsと区間のcoversを区別 |
| qand `data_structure/interval_map.hpp` | `ordered_set/IntervalMap.py` | 半開区間への値の代入、削除、取得、同値結合。既存TreapSetを使い、削除済み領域を定期回収 |
| qand `math/fixed_size_subset_sum.hpp` | `optimization/FixedSizeSubsetSum.py` | 異なる値をk個選んだ和の集合。補集合・gcd圧縮・等差数列を利用。一般部分は多法NTTではなくbitset DP |
| qand `convolution/ordered_convolution.hpp` | `convolution/OrderedConvolution.py` | i<jの寄与のみ。既存NTT998による分割統治を再帰なしで実装 |
| qand `convolution/max_min_convolution.hpp` | `convolution/MaxMinConvolution.py` | 値順の有効化をPython整数bit集合へ置換。参照先方式のPython移植と同一入力で比較 |
| kemuniku `utils/implicit_dijkstra.nim` | `shortest_path/ImplicitDijkstra.py` | hash可能な状態、多始点、条件付き早期終了、経路復元。通常Dijkstraは変更しない |
| qand `data_structure/priority_search_tree.hpp` | `spatial_structure/PrioritySearchTree.py` | 固定x・動的yの点列挙と最小y。整数IDの配列で保持し、再帰なし。通常の最小値セグ木との速度差を記録 |
| qand `data_structure/offline_range_kth_smallest.hpp` | `range_query/OfflineRangeKth.py` | 静的k番目を各bit段で一括処理。全段は保持せず、単調列は直接回答。既存WaveletMatrixは変更しない |
| qand `data_structure/persistent_deque.hpp` | `sequence_structure/PersistentDeque.py` | 整数IDと32要素以下の葉による永続列。両端操作・一点代入・分割連結。既存PersistentStringと比較 |
| qand `tree/persistent_link_cut_tree.hpp` | `tree/PersistentLinkCutTree.py` | 任意版からのlink/cut・値変更・経路積・k番目。返却版を引き継ぐ場合と古い版へ戻る場合を別測定。経路作用・部分木集約・LCAは含まない |
| kemuniku `collections/retroactive_priority_queue.nim` | `ordered_set/RetroactivePriorityQueue.py` | 固定時刻の整数push/popを編集する部分遡及。最後の値・個数・総和・更新差分。途中時刻の状態や個々のpop結果は保持しない |
| kemuniku `fps/sparse_formal_power_series.nim` | `fps/SparseCoefficient.py`・`polynomial/PolynomialMatrixRecurrence.py` | 逆数/logはBostan–Mori、exp/冪は次数圧縮・疎漸化式・平方分割を使い分ける。一次式の行列漸化式を別用途にも使える関数へ分離 |

## 続く調査候補

回文木のseries linkを使う最小回文分割を`string/PalindromePartition.py`へ追加した。既存の`string/LongestCommonSubsequence.py`には、明示指定の`sparse=True`でHunt–Szymanski法を追加した。既定のbitset方式と入力・出力形式は維持する。[回文分割・疎なLCSの比較](STRING_DP_BENCHMARK.md)に適用条件と不利な入力を記録する。

`kemuniku/cplib`の`utils/knapsack.nim`から、個数制限付きと半分全列挙を追加した。`optimization/BoundedKnapsack.py`は正確な総重量ごとの最大価値、`optimization/KnapsackMeetInMiddle.py`は容量以下の最大価値を返す。既存の0/1DPと引数順を揃え、負の価値・重さ0も独立検証する。[PyPy比較](KNAPSACK_BENCHMARK.md)には遅くなるケースも残す。

前回残っていた4候補は、上記の範囲を実装・比較した。参照先の全APIの移植や、全入力での高速化を意味しない。特に永続動的木の古い版への反復照会、dequeの両端操作だけ、小さい遡及キューは比較器より遅いケースがある。

exp・冪の平方分割は次数の3乗に依存する。圧縮後の有効次数が8以下かつ取得次数が200万超の場合に使用し、それ以外は疎漸化式を使う。将来の閾値調整は同じ比較scriptで確認する。

## 調査メモの訂正・非採用

- kemuniku `str/hamming_distance.nim`は同じ長さの2つのbyte列の距離をSIMDで求める実装。全位置とのHamming距離という旧メモは誤り。標準PythonだけではSIMD部分をそのまま移せず、単純ループのAPIを増やすだけにはしないため今回の追加対象から外した。
- 静的k番目を、名前だけで更新付きの候補へ分類していた点を訂正した。追加したOfflineRangeKthも静的配列用で、更新付きではない。

## 前からの残件

- 2026-12-17にRangeSetの更新と明示的なcompactを検証。PyPyの混合更新は3.14→1.95秒。直後の再分割は回収すると約16%遅く自動化しない。[更新の測定](RANGE_SET_BENCHMARK.md)・[未整列区間からの一括構築](INTERVAL_BUILD_BENCHMARK.md)。区間内の個数は上記のとおり 12 月 19 日に RangeSet で対応した。

- 2026-12-16にTreapSetの配列縮小を明示的なcompact()として追加し、IntervalMapの既存の自動回収を再挿入から詰め直しに変更した。PyPy計100試行で、回収の起きる1区間削除は28.86→9.42ミリ秒、一括削除は58.31→44.90ミリ秒。即座に元の個数まで戻す場合は空き枠再利用より約43%遅く、配列縮小後もRSSが減らない場合があるため、TreapSetのdiscard自体には自動回収を入れない。PyPy関連51件とOrdered Set公式37ケースが成功し、遅い3ケース各5回を再測定した。[比較記録](TREAP_COMPACT_BENCHMARK.md)に条件と不利な入力を記載。次の候補はRangeSetの大量結合後に明示的な縮小を提供する価値の検証、TopKSumの個数辞書の割当調査、残る旧記事。Codon表記差は保留。

WeightedUnionFindの説明整備は、概要の計算量欄の空値を通常testで検出して補正した後、Windows CPython 3.12の差分検査190件と各同期・説明検査も成功した。catalogで変更されたのは対象1moduleだけで、sourceCode・standaloneCodeは変更前と同一。全件test・性能比較は繰り返していない。

- 2026-12-16にWeightedUnionFindを記事へ移行した。RollbackWeightedUnionFind.findの返り値を誤って整数とする説明を(root, offset)へ訂正。差の向き、mergeのTrueは新規併合ではなく整合性、矛盾の制約は不採用、weightは代表基準で変わることを明記した。rollbackは成功・重複・矛盾を含むmerge呼出しを数え、snapshotは永続版IDではないことを実行例で示す。同名methodのmetadata衝突で通常版までO(log N)になっていたため、class別に通常版の償却O(alpha(N))・巻き戻し版のO(log(N+1))を設定し、保守規約へ区別方法を追加。既存2testを専用fileへ移し、独立した差分グラフとのランダム照合・根の交換・自己制約・巨大整数・有理数・履歴・記事例・独立bundle・catalogを検査してPyPy 13件成功。実装・API・bundleは維持し、速度/RSS比較・公式ケース再実行は行わない。同じUnlicenseリポジトリの現行sourceと旧library/UnionFind/WeightedUnionFind.pyを参照した。旧版のdiffがboolと値の組を返すなどの既存差は今回変更しない。残る旧記事、Treap・TopKSumの領域縮小、Codon表記差は未完。普段使うWSLコピーは更新しない。

TopKSum個数dictの比較では、PyPy専用17件とWindowsの通常差分検査137件・同期検査が成功した。両候補を不採用とし、現行実装・catalogは維持して比較用のscript・test・記録を追加した。

- 2026-12-16にTopKSum個数dictの空時clear・定期再構築をPyPyで105試行比較し、両方不採用とした。定期再構築は少数まで削除で約23%、空にして再利用で約42%、小さい窓で約9%遅い。再利用後のRSSは約12MiB減るがピークは約7MiB増え、少数まで削除では終了時RSSも約13MiB増えた。clearも再利用で約29%遅く、RSSの利点がなかった。候補source・全試行・再実行scriptと正しさtestを[比較記録](TOPK_COMPACTION_BENCHMARK.md)へ残した。公開実装・API・catalog・bundleは変更しない。dictの縮小は未解決だが、この2案は検証済みとして同じ試行を繰り返さず、内部割当の計測や別の発動条件を先に検討する。Treapの領域縮小、旧記事、Codon生成表記差も残件。

TopKSumの説明整備はWindows CPython 3.12の通常差分検査も同期・説明検査と関連154件が成功した。実装とstandalone codeは直前版と一致する。全件testと速度比較は繰り返していない。

- 2026-12-15にTopKSumを記事へ移行した。discardの旧説明「要素があれば削除」は実装と異なり、存在する値だけを渡す前提へ訂正。kは順位でなく選ぶ個数、上位・下位、重複、負数、k未満・空・k=0の返り値を明記し、固定長の窓の例を追加。構築O(1)、更新の期待償却と単発最悪、sumのO(1)を分離した。ヒープはO(N+64)だが個数dictの確保領域は必ずしも縮まず、構造全体は過去の最大個数PによるO(P+64)を上界とする。既存の20万回のランダム照合を専用testへ移し、内部の選択値・重複数、再挿入、有理数、長期窓更新、記事例・独立bundle・catalogを追加検査。PyPy関連33件が成功。実装・公開API・bundleは未変更のため新たな速度/RSS比較や公式入力再検証は行っていない。参照は同じUnlicenseリポジトリの現行実装で、旧libraryに同名の対応moduleは見つからなかった。残る旧記事、TopKSum個数dictとTreapの領域縮小、Codon生成表記差は未完。普段使うWSLコピーは更新しない。

ErasableHeapの自動圧縮は、公式18ケースと各5回の再測定も成功し、遅い3ケースの最大中央値は0.574秒だった。Windowsの通常差分検査は同期検査と関連303件が成功、10件skip。全件検査は繰り返していない。

- 2026-12-15にErasableHeapの削除予約を自動圧縮した。予約数が現在の個数Nの8倍+64を超えたらsortして除去し、本体を9N+64以下に保つ。公開API・hash不要の通常操作は維持。最初のN+64案は公式入力で約19%遅くなり不採用。採用版は新旧各5回・計80試行でランダム削除が約37%、長期追加・削除が約42〜43%短縮し、後者のRSSは約25MiB減った。一括削除は約19%、TopKSumは約4.3%遅く、TopKSumのRSS削減は約7MiB。公式3入力の新旧・候補各5回では採用版の差が約-5〜+3%で、公式入力の高速化とは主張しない。PyPy専用・TopKSumの21件が成功。生データ・不採用案・条件は[比較記録](HEAP_COMPACTION_BENCHMARK.md)。残る旧module記事、Treapの領域縮小、Codon生成表記差は未完。普段使うWSLコピーは更新しない。

SWAGDequeの2026-12-15の説明整備では、Windows CPython 3.12の`check_changed.py`も同期検査と関連162件が成功した。全件test・公式ケース・性能比較は実装未変更のため繰り返していない。

- 2026-12-15にSWAGDequeを記事へ移行した。両端更新での最小値と一次関数合成を例に、pop・popleftが削除した要素を返すこと、空ならIndexError、foldの左から右の順序、浅いコピーを明記。構築・各methodの計算量を分離し、opの時間Tと削除の償却O(1+T)・単発最悪O(N(1+T))・再構築の追加領域O(N)を記載した。既存の2万回の非可換照合と表示testを専用fileへ移し、両向きの再構築、奇数・偶数、独立した関数の順次適用、op回数、記事例・単独bundle・catalogの検査を追加。PyPy 7.3.16でSWAGQueueとの関連17件が成功した。実装・公開API・bundleは未変更で、速度・RSS比較や公式ケースの再実行は行っていない。参照は同じUnlicenseリポジトリの現行sourceと旧library/data_structure/SWAG.py。旧APIの改名・alias追加はしていない。残る旧記事、ErasableHeapの削除予約の圧縮、Treapの領域縮小、Codon生成表記差は未完。普段使うWSLコピーは今回更新しない。

- 2026-12-14にErasableHeapの先頭eraseを直接削除へ変更し、topの重複した清掃呼び出しを省いた。公開APIは維持。新旧各5回・計80試行で先頭削除は約19〜20%、重複は約28%短縮、先頭以外の削除はほぼ同等。RSSはランダム削除で約1MiB増えた。記事・返り値・各methodの計算量を整備し、存在しない値をeraseしない前提、最大値優先でもtolistは昇順、削除予約による領域増加を明記。PyPy専用11件、公式double_ended_priority_queue全18ケースが成功、遅い3ケース各5回の最大中央値0.531秒。条件・全試行・不利な点は[比較記録](ERASABLE_HEAP_BENCHMARK.md)。自動圧縮、TopKSumを含む長期利用時のメモリ、残る旧module記事、Codon表記差は未完。普段使うWSLコピーは更新しない。

SWAGQueueの2026-12-14の説明整備では、Windows CPython 3.12の`check_changed.py`も同期検査と関連161件が成功した。全件test・公式ケース・性能比較は実装未変更のため繰り返していない。

- 2026-12-14にSWAGQueueを記事へ移行した。固定長の窓のminと一次関数合成の例を用意し、popleftは削除した要素、foldは全体の集約値を返すこと、空ならidentityまたはIndexError、浅いコピーと可変objectの制約を明記した。構築・各methodの計算量を分離し、opのコストT、削除の償却O(1+T)と単発最悪O(N(1+T))を記載。既存の1万回の非可換演算testと表示testを専用fileへ移し、独立した関数の順次適用、op回数、境界、記事例・standalone・catalog検査を追加してPyPy関連9件通過。source・公開signature・提出bundleは未変更で、性能比較・公式ケース再実行は行っていない。参照は同じUnlicenseリポジトリの旧library/data_structure/SWAG.pyと現行source。旧APIを改名したりaliasを追加する変更はしていない。残る旧module記事、Treapの領域縮小、Codon生成表記差は未完。普段使うWSLコピーは更新しない。

- 2026-12-13にRangeAddRangeSumの配列からの構築をO(N log N)からO(N)へ変更した。新旧各5回・計70試行では長さ1048576のランダム配列が0.149→0.030秒、正負交互が0.126→0.023秒。RSSはほぼ同等だが空配列2000回の構築は約3.3ミリ秒遅かった。既存の更新・集計APIは維持し、tolist・str・repr・lenを追加。半開区間と返り値の実行例を記事にし、旧記事一覧から除いた。PyPy関連10件通過。条件・不利な入力・全試行は[比較記録](RANGE_ADD_BUILD_BENCHMARK.md)。通常操作の定数倍、残る旧moduleの記事整備、Treapの巨大化後の領域縮小、Codon生成の表記差は引き続き候補。普段使うWSLコピーは更新しない。

- Dirichlet積・除算は商の大小によるループ分割に加え、提出driverで大きい入力行のreaderと出力分割を変更した。後者の公式`max_03`各5回比較では、積11.576 → 11.146秒・RSS448 → 210 MiB、逆元9.285 → 8.973秒・RSS369 → 220 MiB。小入力の積は約14ミリ秒、多数ケースは約2〜5%遅くなった。演算本体と公開APIはこの入出力変更では維持する。[比較記録](DIRICHLET_BENCHMARK.md)に入出力変更の60回、以前のループ分割と不採用案を残す。積の10秒切り・逆元の全試行10秒切りは未達。小入力の負担と演算本体の定数倍改善が残件。
- 整数入力は`algorithm/IntegerInput.py`へ汎用化済み。符号付き・list・整数arrayを通常read/splitと比較した。大規模畳み込みの専用driverは置換による速度改善を確認できなかったため維持する。測定条件と小入力での不利な結果は[比較記録](INTEGER_INPUT_BENCHMARK.md)に残す。
- 旧module記事を順次整備する。2026-12-07にPermutationGroupを記事へ移行し、代表元の三重list、固定する点、群の要素数、末尾省略を例とtestで明記した。計算量はsourceから数えた保守的上界O(K N² + N⁶)へ訂正済み。生成元iteratorの消費による誤答も修正済み。2026-12-08の作業配列の遅延確保・共用は140試行で比較して不採用。その後、代表ごとの逆置換を再利用する方式を70試行で比較して採用した。対称群N=64/96で約38〜40%短縮、RSSは約1.9〜2.4 MiB増。小さい群では約1.5〜2.0ミリ秒遅くなる条件がある。公開API・代表の順序は維持。全試行と不利な条件は[比較記録](PERMUTATION_GROUP_BENCHMARK.md)へ保存した。より鋭い計算量評価、生成元の衝突・搬送自体を減らす方式の調査、残る旧module記事は未完。
- PermutationGroupの消去で固定済み末尾を合成・逆置換cacheから省く変更も採用した。直前版`8b794dd`との80試行比較で対称群N=64/96は約35〜40%短縮（N=96: 17.78 → 10.61秒）。先頭32点だけが動くN=128は約14%短縮。多数の恒等置換・回転の約1%差は改善と断定せず、RSS差も1 MiB未満。API・返却表の順序・最悪計算量は維持した。記録は同じ[置換群の比較](PERMUTATION_GROUP_BENCHMARK.md)。群の搬送・衝突の組数を減らす方式と、残る旧module記事は引き続き未完。
- Stirling固定k列は階乗表とFPSの保持範囲を削減し、小さいk・対角付近での改善を確認した。一般のkはほぼ同等か約3%遅く、FPS部分の改善は残件。[PyPy比較](STIRLING_COLUMN_BENCHMARK.md)を参照。
- SPS合成の右辺の変換再利用と、最後の使用直後のcache解放を採用した。20要素denseの同一条件比較では、時間をほぼ維持したままRSSを411.2 → 326.1 MiBへ削減した。左辺prefixの再利用とpower projectionのcacheは比較して不採用。小入力・不利な条件も含め、[比較記録](SET_SERIES_CACHE_BENCHMARK.md)を参照。合成のAPIは維持する。
- 2026-12-05にSetFunction依存の8問題・144ケースと、以前の更新後に結果が古かったStirlingの4問題・48ケースを公式checkerで再検証した。cache保持期間の変更後もSetFunctionの144ケースを再検証済み。残っていた9問題（彩色多項式、SPS exp・log・power projection、部分集合畳み込み、Stirling 4問題）と変更後のSPS合成について、各3ケース×5回、合計150回の反復測定を更新した。[benchmark一覧](../../verify/library_checker/benchmarks/README.md)のsource古さは解消したが、全公式ケースを5回ずつ測ったわけではない。
- SegTreeTraversalの公開APIは維持し、Keyboard例の冪表を数字数で制限した。さらに2026-12-07に区間分割のbit長計算を2回から1回へ減らした。後者の各5回比較では、汎用classのランダム区間取得が約25%短縮。Keyboard最大入力は6種類中5種類で約2〜8%短縮、mixedは約2%遅く、小入力も約12〜13ミリ秒遅かった。RSSはほぼ同等。前日の冪表削減による約20〜30 MiB減とは別の比較。汎用classの結合・更新の定数倍、小入力の負担は引き続き残件。[条件・不利な入力・生データ](SEG_TREE_TRAVERSAL_BENCHMARK.md)を参照。
- 旧[参照一覧](../REFERENCE_INVENTORY.md)の対応先を現行sourceへ照合した。678対応のうち232件が存在しない26種類の旧pathを指す。Geometryには18 modulesがあり、旧保留表示は現在の指示ではないと訂正した。参照sourceが消えた状態で再生成すると一覧を空にする不具合も修正し、失敗時の保持をtestした。`tools/build_reference_inventory.py --audit-local`で再確認できる。移動・分割先のAPI単位の対応付けは残件で、232件を未実装数とは扱わない。
- module追加・削除・名前変更時のcatalog差分生成を修正した。完成品の厳密検査を維持し、未変更moduleを再利用する。PyPyの追加1件比較では426件の再解析が1件になり、27.62秒から8.38秒へ短縮した。全体の検査・fingerprint走査は残る。[条件と回帰検査](CATALOG_INCREMENTAL_BENCHMARK.md)を参照。
- 2026-12-09にRangeSetとMaxIntervalを記事へ移行した。半開区間、追加・削除で変化した個数、区間数と整数の個数の違い、空でない部分配列、各集約属性、更新方法を実行例で説明した。MaxIntervalのconstructor・single・mergeはO(1)、木の構築O(N)、全体取得O(1)とAPI説明を修正した。実行処理と公開signatureは変更せず、性能の再測定は行っていない。専用testへ既存testを移し、全列挙・境界・記事例・standaloneを追加した。RangeSetの内部Treapは削除済みノードの領域を再利用せず、長期の追加・削除で配列が増える点を確認し記事へ明記。領域再利用はPyPyの時間・RSS比較を伴う次の調査候補で、今回未変更。
- 2026-12-09に上記のTreapSet削除領域の再利用を採用した。空きnodeのparent欄を連結し、別配列を増やさない。公開APIと乱数消費順は維持。新旧各5回・計80試行では、RangeSetの結合・分割が0.514 → 0.265秒、RSS220.1 → 85.9 MiB。保持数4096の更新・k番目は約20%短縮。一括全削除は約5.4%遅く、一度確保した配列は縮まない。詳細・不利な入力・再実行方法は[比較記録](TREAP_STORAGE_BENCHMARK.md)。RangeSetの巨大化後の縮小、削除のみの定数倍改善は今後の候補で、IntervalMapの既存再構築は残した。
- 2026-12-11にTreapSetのge・gt・le・ltを1回の下降に変更した。順位計算後のk番目取得を省き、同一PyPy・新旧各5回の比較で空集合以外は約40〜49%短縮した。RangeSetなどの利用先も約9〜20%短縮。一部の検索条件ではRSSが約2〜3MiB増えた。API・比較演算の向き・木の状態は維持し、全110試行を[比較記録](TREAP_NEIGHBOR_BENCHMARK.md)へ保存した。一度増えた領域の縮小、削除だけの定数倍改善は引き続き候補。
- CodonとユーザーのWSL内コピーの同期は後回しという指定を維持する。
- 2026-12-13にDoublingを記事へ移行した。行き先・移動回数上限・頂点値の入力形式、出発ごとの加算、最後の到着時点を加算しないこと、再訪と0回の扱い、values省略時のValueErrorを明記。返り値をvertex_afterとtotalへ分け、式と実行例を追加した。構築と各methodの計算量も分離し、0回でも定義できる表記に修正した。実装・公開signature・bundleは変更せず、性能は再測定していない。既存の3000回の単純解照合を専用testへ移し、境界・入力listのコピー・独立bundle・catalogを追加してPyPy関連16件が通過した。Windows CPython 3.12のcheck_changed.pyも同期検査と156 testが成功。全件test・公式ケース・性能比較は実装未変更のため繰り返していない。残るlegacy記事の整備、Treapの巨大化後の領域縮小、Codonの生成表記差は未完。
- 2026-12-13にTreapSetの削除で片側の子を直接つなぎ、葉までの不要な回転を省いた。公開APIは維持。PyPyの新旧各5回・計120試行では、最小・最大からの削除が約33%・19%、4096個を保つ更新が約11%、RangeSetの分割・結合が約7%短縮した。構築込み全削除は約2%遅く、追加だけの対照条件にも約9%の揺れがある。[比較条件・生データ](TREAP_DELETE_BENCHMARK.md)を参照。一度増えた配列の縮小と、残る旧moduleの記事整備は未完。普段使うWSLコピーはこの定期作業では更新しない。
- 2026-12-12にOrderedMapを記事へ移行し、findの返り値が整数ではなく(key, value)またはNoneであること、境界検索が順位を返すこと、obj[key]だけが初期値を登録すること、全methodの計算量を明記した。factoryが例外を出したとき木だけにkeyが残る不具合を修正し、専用testへ既存の2万回照合と境界・例外・記事・standalone検査をまとめた。PyPyで関連24件通過。新旧30試行では中央値の悪化は見られなかったが、ばらつきと約520KiBのRSS増があり、高速化とは扱わない。[比較記録](ORDERED_MAP_BENCHMARK.md)を参照。残る旧moduleの記事整備、Codonの表記差、Treapの巨大化後の領域縮小は未完。
- 2026-12-12にPyPy 7.3.16 / Python 3.10とWindows CPython 3.12のAPI表示差を、引数なしlambdaとtupleの表示を生成側で揃えて解消した。OrderedMap・DimensionExpandedGraph・InclusionTreeを含む423 modulesのAPI文書は既存の内容を維持し、source・bundle・公開APIは変更していない。式のAST一致、文字列内の空白保持、入れ子のtuple・lambda・内包表記を専用testへ追加し、両処理系で29件通過。Windowsの`check_changed.py`は161件と同期検査が通過した。全件test・性能比較は未実施。今後の処理系更新時も[保守手順](CONTRIBUTING.md)の両処理系検査を行う。
- PyPyの通常検査はAPI同期の先へ進んだが、Codon用SCC・2-SATの提出コード生成でも同じtuple括弧差が発生し同期検査が止まる。for文・代入・内包表記のtupleに括弧が付く差分で、既存生成物を上書きしていない。Codon後回しの指定に従い別件として残す。将来Codon生成の表示も揃える場合は、Python ASTの一致だけでなくCodon実機で検証する。

2026-12-11にTreapSetを記事へ移行した。初期値は整数sizeではなくiterable、重複は除去されることを明記し、順位の個数と前後の値を区別した。境界の包含関係、検索失敗時のdefault、空集合・負の添字の例外、浅いlistコピー、内部領域の保持も専用testと説明へ追加した。全公開methodとconstructorに計算量を付けた。実装とAPIは変更せず、速度・メモリは再測定していない。残る旧moduleの記事整備は引き続き未完。

検証結果と速度・RSSは [編集距離・疎FPS](REFERENCE_EXPANSION_BENCHMARK.md)、[区間map・暗黙最短路・畳み込み](REFERENCE_ALGORITHMS_BENCHMARK.md)、[点列挙・一括k番目](OFFLINE_SPATIAL_BENCHMARK.md)、[永続構造・遡及キュー・遠い係数](PERSISTENT_RETROACTIVE_COEFFICIENT_BENCHMARK.md) に記録する。新しい候補を見つけたことと、実装・検証・公開の完了を分けて管理する。
