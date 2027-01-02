"""Human-authored semantics used by the source-derived API reference.

The implementation modules stay annotation-light for contest use.  Details
that cannot be recovered safely from the AST live here so the generated docs
and the website share one reviewable source of truth.
"""


PROTOCOL_METHODS = {
    "__bool__": "bool(obj) と真偽値文脈",
    "__call__": "obj(...) として呼び出す",
    "__contains__": "value in obj",
    "__enter__": "with 文へ入る",
    "__exit__": "with 文から出る",
    "__getitem__": "obj[key] で取得する",
    "__iter__": "iter(obj)・for 文",
    "__len__": "len(obj)",
    "__next__": "next(obj)",
    "__setitem__": "obj[key] = value で更新する",
    "__str__": "str(obj)・print(obj)で論理内容を表示する",
    "__repr__": "対話環境・debugger向けに型名付きで表示する",
    "__delitem__": "del obj[key] で削除する",
    "__reversed__": "reversed(obj)",
    "__add__": "obj + other",
    "__radd__": "other + obj",
    "__iadd__": "obj += other",
    "__sub__": "obj - other",
    "__rsub__": "other - obj",
    "__isub__": "obj -= other",
    "__mul__": "obj * other",
    "__rmul__": "other * obj",
    "__imul__": "obj *= other",
    "__truediv__": "obj / other",
    "__floordiv__": "obj // other",
    "__mod__": "obj % other",
    "__pow__": "obj ** exponent",
    "__neg__": "-obj",
    "__pos__": "+obj",
    "__invert__": "~obj",
    "__and__": "obj & other",
    "__or__": "obj | other",
    "__xor__": "obj ^ other",
    "__lshift__": "obj << amount",
    "__rshift__": "obj >> amount",
    "__eq__": "obj == other",
    "__ne__": "obj != other",
    "__lt__": "obj < other",
    "__le__": "obj <= other",
    "__gt__": "obj > other",
    "__ge__": "obj >= other",
    "__int__": "int(obj)",
    "__index__": "整数indexとして使う",
    "__hash__": "hash(obj)",
}


SEARCH_TERMS_BY_MODULE = {
    "combinatorics/BinomialQueries.py": ("パスカルの三角形", "組合せの和", "binomial prefix sum"),
    "algorithm/IntegerUtilities.py": ("整数乗根", "整数平方根", "立方根", "kth_root_integer"),
    "convolution/LargeConvolution.py": ("大規模畳み込み", "長い畳み込み", "overlap add"),
    "convolution/BinaryFieldConvolution.py": ("GF(2^64)", "F_2_64", "二元拡大体", "加法FFT", "additive FFT"),
    "fps998/MultipointEvaluation.py": (
        "高速多点評価",
        "multipoint evaluation",
        "積木",
        "subproduct tree",
    ),
    "segment_tree/LazySegTree.py": (
        "遅延セグ木",
        "lazy segtree",
        "区間更新",
        "遅延評価",
    ),
    "fenwick_tree/BIT.py": (
        "BIT",
        "binary indexed tree",
        "累積和",
    ),
    "convolution/MinPlusConvolution.py": (
        "高速minplus",
        "min-plus convolution",
        "凸畳み込み",
        "凹畳み込み",
        "Monge",
    ),
}


SEARCH_TERMS_BY_SYMBOL = {
    ("algorithm/PermutationGroup.py", "permutation_group_order"): (
        "置換群の位数", "置換群の大きさ", "Schreier-Sims", "安定化群",
    ),
    ("combinatorics/Combination.py", "catalan"): (
        "カタラン数",
        "投票問題",
        "ballot path",
    ),
    ("segment_tree/LazySegTree.py", "max_right"): (
        "境界探索",
        "右端二分探索",
        "区間二分探索",
    ),
    ("segment_tree/LazySegTree.py", "min_left"): (
        "境界探索",
        "左端二分探索",
        "区間二分探索",
    ),
    ("convolution/MinPlusConvolution.py", "minplus_conv"): (
        "一般列 凸列",
        "monotone minima",
        "argmin",
    ),
    ("convolution/MinPlusConvolution.py", "minplus_conv_convex"): (
        "凸列 凸列",
        "線形時間",
        "差分merge",
    ),
}


MODULE_CAPABILITIES = {
    "fps998/MultipointEvaluation.py": (
        "998244353 上の多項式を、与えられたすべての点で一括評価できる。",
        "積多項式を NTT 表現のまま保持し、root の逆数を一度だけ作って評価情報を積木へ伝播する。",
    ),
    "algorithm/DynamicProgramming.py": (
        "0/1 knapsackの各重さに対する最大価値と、容量以内の最大価値を求められる。",
        "非負整数のsubset sumをPython整数bitsetで判定し、実際に選ぶ添字も復元できる。",
    ),
    "algorithm/SequenceAlgorithms.py": (
        "最長増加部分列の長さと個数を求め、実際に選べる添字と値を 1 組復元する。",
        "各位置で終わる最長増加部分列の長さや、列全体の転倒数を求める。",
        "値を大小関係を保つ順位へ圧縮し、重なる区間を併合できる。",
    ),
    "random/Random.py": (
        "seedから再現可能な整数・真偽値・実数を高速に生成できる。",
        "テスト用の配列・bit列・行列・文字列・置換・重複なし標本を直接作れる。",
        "合計値を固定した非負または正の整数列を一様なcompositionとして生成できる。",
    ),
    "random/RandomGraph.py": (
        "ランダム木・path・star・cycle・forestをedge-listで生成できる。",
        "辺数を固定した単純・連結・二部graph、Erdős–Rényi graph、単閉路graphを生成できる。",
        "生成結果を隣接list・隣接行列・競プロ入力用文字列へ変換できる。",
    ),
    "fps/FormalPowerSeries.py": (
        "昇冪係数列で形式的冪級数の加減乗除・微分・積分を行える。",
        "逆数・対数・指数・冪・平方根を指定した次数まで計算できる。",
        "法998244353ではroot表と逆変換係数を再利用するradix-4 NTT高速経路が自動で使われる。",
        "多項式除算、Taylor shift、合成などの高水準処理へそのまま渡せる係数列を返す。",
    ),
    "convolution/NTT998.py": (
        "998244353固定の係数畳み込みを、汎用mod判定やCRTを通さずradix-4 NTTで計算できる。",
        "順NTTと正規化済み逆NTTを破壊的に適用し、変換済み係数列を再利用できる。",
        "同じ係数列同士では専用のsquareを使い、順変換を1回に減らせる。",
    ),
    "fps998/FPS.py": (
        "998244353固定のFPSについて、加減算・微分・積分・評価・多項式除算を計算できる。",
        "逆元・対数・指数・整数冪・平方根を指定した係数数まで高速に求められる。",
        "Taylor shiftと複数多項式の一括積も、固定NTTだけを使って計算できる。",
    ),
    "fps998/Composition.py": (
        r"998244353上でFPS合成 $f(g(x))$ と合成逆関数を計算できる。",
    ),
    "fps998/PowerProjection.py": (
        r"多項式 $f$ の各冪 $f^i$ と重み列の係数内積を、複数の $i$ についてまとめて計算できる。",
    ),
    "fps998/LinearRecurrence.py": (
        "Berlekamp--Masseyで列から最短線形漸化式を推定できる。",
        "Bostan--Moriで有理FPSの巨大添字係数や線形漸化式の第n項を求められる。",
        "指定した添字から連続する複数項を、第n項計算の繰り返しをせず一括取得できる。",
    ),
    "fps998/SubsetSum.py": (
        "重さごとの種類数から、部分集合または多重集合の総重さ別の選び方を生成できる。",
    ),
    "fps998/NTT2D.py": (
        "2次元係数行列へ順NTT・正規化済み逆NTTを適用できる。",
        "2変数多項式の係数畳み込みを長方形の2次元listで計算できる。",
    ),
    "fps/IncreasingSequences.py": (
        r"各位置で $\mathrm{lower}_i \le x_i < \mathrm{upper}_i$ を満たす広義単調増加列 $x_0 \le \cdots \le x_{N-1}$ の個数を求める。",
    ),
    "combinatorial_series/StirlingNumbers.py": (
        r"固定した $n$ に対する第一種・第二種 Stirling 数の行を $0 \le k \le n$ の順に生成できる。",
        r"固定した $k$ に対する第一種・第二種 Stirling 数を $0 \le n \le \mathrm{upper}$ の順に生成できる。",
    ),
    "convolution/NTT.py": (
        "NTT可能な法の上で係数列を高速に畳み込める。",
        "順変換・逆変換を明示的に実行し、変換済み配列を再利用できる。",
        "法と原始根を指定して、標準設定以外のNTTも構築できる。",
    ),
    "convolution/MinPlusConvolution.py": (
        "一方が凸または凹な列のmin-plus畳み込みを高速に計算する。",
        "一般列×凸列はmonotone minima、凸列×凸列は差分列のmergeで処理する。",
        "一般列×凹列は候補の有効範囲を二分探索して処理する。",
        "一般列との畳み込みでは、必要なら最小値を作った凸列・凹列側の添字も返せる。",
    ),
    "optimization/ConvexConcaveConvolution.py": (
        "凹列と一般列のmax-plus畳み込みを高速に計算する。",
        "空でない入力には長さlen(concave)+len(arbitrary)-1の列を返す。",
        "必要なら最大値を作った凹列側の添字も同時に返せる。",
    ),
    "fenwick_tree/BIT.py": (
        "add で一つの要素に加算し、set で値を置き換える。",
        "sum0(r) で先頭 r 個の和、sum(l, r) で半開区間 [l, r) の和を求める。",
        "全要素が非負なら、先頭から何個足すと指定の値に届くかを探索できる。",
    ),
    "segment_tree/SegTree.py": (
        "任意の結合的演算で一点更新・半開区間集約を O(log N) で処理できる。",
        "add(i, x)で一点をop(x, current)へ更新でき、非可換演算でも順序が固定される。",
        "文字列結合や行列積のような非可換演算でも、左から右の順序を保って集約できる。",
        "prefixの集約値に対する単調な条件を使い、条件が崩れる最初の境界を O(log N) で探せる。",
    ),
    "segment_tree/LazySegTree.py": (
        "半開区間全体への作用と、半開区間の集約値取得をどちらも O(log N) で処理できる。",
        "add(index, value)で遅延作用を反映してから一点をop(value, current)へ更新できる。",
        "区間加算・区間和、区間代入・区間最小などを、mapping・composition・作用の単位元idを指定して構成できる。",
        "一点更新・一点取得に加え、max_right・min_leftによる集約値の境界探索も使える。",
    ),
    "segment_tree/DualSegTree.py": (
        "半開区間全体へ作用を適用し、指定した一点の現在値を O(log N) で取得できる。",
        "区間集約を保持しないため、区間更新と一点取得だけが必要な場合にLazy Segment Treeより単純で軽い。",
        "複数の作用はcompositionで順序を保って合成し、何もしない作用をidで明示できる。",
    ),
    "segment_tree/MaxInterval.py": (
        "数列の区間和、最大部分配列和、最小部分配列和を1つのマージ可能な値として保持できる。",
        "max_interval_segment_treeでO(N)構築し、一点代入はO(log N)、全体の集約値はall_prod()でO(1)取得できる。",
        "prod(l, r)で半開区間[l, r)をO(log N)で集約し、maximum・minimumから空でない部分配列の和の最大・最小値を取得できる。",
    ),
    "segment_tree/DynamicSegmentTree.py": (
        "巨大な整数座標区間で一点更新と半開区間集約を O(log W) で処理できる。Wは座標幅。",
        "add(index, value)で一点をop(value, current)へ更新でき、更新経路を1回だけ辿る。",
        "更新で通った経路だけnodeを確保するため、実際に触る座標が少ない問題でmemoryを節約できる。",
        "未設定の位置はidentityとして扱い、座標圧縮なしで疎な値を保持できる。",
    ),
    "segment_tree/DynamicLazySegmentTree.py": (
        "巨大な整数座標区間で区間作用と区間集約を O(log W) で処理できる。Wは座標幅。",
        "必要になったnodeだけを生成し、疎な座標空間へ区間加算・区間和などを適用できる。",
        "通常のLazy Segment Treeと同じop・mapping・compositionの形で構成できる。",
    ),
    "segment_tree/PersistentLazySegmentTree.py": (
        "巨大な整数座標区間への区間作用ごとに新しいversionを作り、過去versionを壊さず保持できる。",
        "任意versionから枝分かれした更新を作り、指定versionの半開区間集約を取得できる。",
        "変更経路だけをcopyするため、配列全体をversionごとに複製せず履歴を保存できる。",
    ),
    "union_find/UnionFind.py": (
        "辺を追加しながら、2 頂点が連結かどうかを調べる。",
        "各成分の代表元と要素数、現在の成分数を取得する。",
    ),
    "range_query/WaveletMatrix.py": (
        "静的な数列に対するk番目、順位、頻度、前後の値を対数時間で取得できる。",
        "位置の半開区間と値域を同時に指定した問い合わせを処理できる。",
        "圧縮版を使えば大きな整数座標を値の種類数に応じたbit幅で保持できる。",
    ),
    "graph/CSRGraph.py": (
        "辺列や隣接リストからグラフを作り、最短路・強連結成分・橋・関節点を求める。",
        "有向グラフのトポロジカル順序を求め、順序が一意か調べる。",
    ),
    "graph/ShortestPath.py": (
        "BFS・0-1 BFS・Dijkstra・Bellman–Fordなどを入力グラフに合わせて選べる。",
        "最短距離だけでなく直前頂点も取得し、始点からの経路を復元できる。",
        "全点対最短路や負閉路を含む問題にも対応できる。",
    ),
    "graph_flow/MaxFlow.py": (
        "容量付き有向グラフの最大流を計算できる。",
        "辺ごとの流量と残余容量を確認し、最小カット側の頂点集合を取得できる。",
    ),
    "linear_algebra/Matrix.py": (
        "list of listsで表した行列の加減算・乗算・累乗を行える。",
        "行列式、逆行列、線形方程式を法上または通常の数値上で計算できる。",
    ),
    "optimization/Optimization.py": (
        "monotone minima、SMAWK、divide-and-conquer DP最適化を使える。",
        "ヒストグラム・二値行列の最大長方形を線形時間で求められる。",
        "黄金分割探索とConvex Hull Trickで1変数最適化を高速化できる。",
    ),
    "prime/Factorization.py": (
        "64bit整数の素数判定とPollard's rhoによる素因数分解を行える。",
        "素因数の重複列・指数表・約数列を用途に応じて取得できる。",
        "Eulerのφ関数とMöbius関数を素因数分解結果から計算できる。",
    ),
    "string/SuffixArray.py": (
        "接尾辞を辞書順に並べ、隣同士が先頭から何文字一致するかを求める。",
        "本文中の部分文字列をコピーせずに検索し、同じ文字列が現れる位置を列挙する。",
    ),
    "string/StringSearch.py": (
        "KMP 法で重なる出現も含めて開始位置を昇順に列挙する。",
        "同じ本文を繰り返し検索するときは、接尾辞配列を使って出現回数を求める。",
    ),
    "tree/HeavyLightDecomposition.py": (
        "木をheavy pathへ分解し、頂点path・辺pathを少数の半開区間へ変換できる。",
        "LCA、頂点間距離、k個先の頂点、部分木区間を取得できる。",
        "Segment Treeなどと組み合わせてpath query・subtree queryを処理できる。",
    ),
    "tree/LCA.py": (
        "木や森で最小共通祖先と2頂点間の辺数を求める。",
        "祖先関係を判定し、部分木を深さ優先順の半開区間で取り出す。",
        "経路上にある頂点の判定と、2本の経路の共通部分の取得ができる。",
    ),
}

MODULE_CAPABILITIES.update({
    "algorithm/PermutationGroup.py": (
        "与えた置換を何度でも合成して作れる、異なる置換の個数を求める。",
        "大きな番号の点から順に固定し、次の点の移り先ごとに代表元を取り出す。",
    ),
    "convolution/MiddleProduct.py": (
        r"長い列 $a$ と短い列 $b$ から、$c_i=\sum_j b_j a_{i+j}$ をまとめて計算できる。",
        "998244353では、長い列の長さ以上の最小の2冪だけを使う循環NTTで計算する。",
    ),
    "ordered_set/RangeSet.py": (
        r"整数集合を、互いに交わらない半開区間 $[\mathrm{left},\mathrm{right})$ の列として保持できる。",
        "順不同の初期区間をまとめて渡すと、重なる区間や端点が接する区間を結合してから保持する。",
        "半開区間を一括更新し、全体が登録済みか、1個でも登録済みかを判定できる。",
        "指定した区間内の整数の個数と、集合全体で小さい方から k 番目の整数を求める。",
        "指定値の前後の登録済み整数と、指定値以上の最初の空き番号を探せる。",
    ),
    "algorithm/IntegerUtilities.py": (
        "平方根・立方根などの小数部分を切り捨てて整数で返す。64 ビットを超える整数にも対応する。",
    ),
    "geometry/Orientation.py": (
        "2本の2次元ベクトルの符号付き外積を求められる。",
        "3点が反時計回り・時計回り・一直線のどれかを判定できる。",
    ),
    "geometry/SegmentIntersection.py": (
        "2本の閉線分が交差・接触・重複するかを判定できる。",
        "touch=Falseなら端点で触れるだけの場合を交差から除外できる。",
    ),
    "geometry/ConvexHull.py": (
        "2次元点集合の凸包を反時計回りの頂点列として構築できる。",
        "重複点を除去し、必要なら凸包の辺上にある点も残せる。",
    ),
    "geometry/ArgumentSort.py": (
        "2次元ベクトルを正のx軸から反時計回りの偏角順に並べられる。",
        "浮動小数点数を使わないため、整数座標なら誤差なく比較できる。",
    ),
    "combinatorics/GrayCode.py": (
        "整数とGray codeを相互変換できる。",
        "指定したstartからgoalまで全bitmaskを一度ずつ通るHamilton pathを生成できる。",
    ),
    "combinatorics/BinomialQueries.py": (
        "n 個から m 個以下を選ぶ方法の総数を求める。",
        "選ぶ個数を半開区間で指定できる。近くの n, m へ移動しながら計算することもできる。",
    ),
    "tree/ZeroOneTree.py": (
        "親を子より先に並べる制約の下で、0/1ラベル列の転倒数を最小化できる。",
        "各頂点が複数の0と1を持つblock版も同じAPIで処理できる。",
    ),
})


PURPOSE_BY_NAME = {
    "best": "現在の評価が最大の候補番号を返す。",
    "bfs_csr": "重みなしグラフでstartから各頂点までの最短辺数と直前頂点を求める。",
    "comb_small_k": "nが大きくkが小さいときに、階乗表を作らず乗法式で二項係数を求める。分母がmodで可逆な範囲で使う。",
    "circuit": "要素を加えたときに生じるmatroidの基本回路を返す。",
    "component_size": "指定頂点が属する連結成分の頂点数を返す。",
    "connected_components_csr": "無向グラフを連結成分へ分け、各頂点の成分IDと頂点groupを返す。",
    "dijkstra_csr": "非負重みグラフでstartからの最短距離と経路復元用の直前頂点を求める。",
    "divisors": "正の約数を昇順で列挙する。",
    "euler_phi": "1以上number以下でnumberと互いに素な整数の個数を返す。",
    "factor_count_pairs": "素因数と指数の組を素因数順に返す。",
    "factorial": "n!を指定した法で計算する。",
    "from_adjacency": "隣接listを検証し、同じ辺をCSR形式へ変換する。",
    "get_edge": "edge_idに対応する辺情報を返す。",
    "lower_string": "英小文字からなる指定長のランダム文字列を生成する。",
    "mobius": "整数numberに対するMöbius関数の値を返す。",
    "merge_max_interval": "隣り合う2区間の集約値を結合し、結合後の区間和・最大部分配列和・最小部分配列和を返す。",
    "max_interval_segment_tree": "数列から、各区間の最大・最小部分配列和を取得できるSegTreeを構築する。",
    "normalize": "保持中の候補を評価順に整理し、上位だけを残す。",
    "pairs": "matchingに含まれる頂点pairを列挙する。",
    "play": "次に試す候補を選び、その番号を返す。",
    "pollard_rho": "合成数numberの非自明な因数を1つ探す。",
    "prime_factors": "素因数を重複込みで昇順に列挙する。",
    "reward": "直前に選んだ候補へ観測した報酬を反映する。",
    "scc_ids_csr": "強連結成分数と頂点ごとの成分IDをトポロジカル順で返す。",
    "scc": "有向グラフを強連結成分へ分け、各頂点の成分IDと頂点groupを返す。",
    "scc_csr": "CSR有向グラフを強連結成分へ分け、各頂点の成分IDと頂点groupを返す。",
    "top_k": "現在の範囲で値が大きい順にk件の集計結果を返す。",
    "transpose": "全ての辺の向きを反転したCSRグラフを返す。",
    "zero_one_bfs_csr": "重みが0または1のグラフでstartからの最短距離と直前頂点を求める。",
    "berlekamp_massey_poly": "最短線形漸化式の特性多項式 [1,-c1,...,-cD] を求める。",
    "ancestors": "指定頂点から重心分解木の祖先へ向かう経路情報を返す。",
    "binary_search_float": "判定条件が切り替わる実数境界を指定回数の二分探索で近似する。",
    "binary_search_int": "判定条件が切り替わる整数境界を二分探索する。",
    "bit_indices": "整数の2進表現で1になっているbit位置を昇順に列挙する。",
    "bucket_sort": "非負整数keyを使ってvaluesを安定sortした列を返す。",
    "bucket_sort_permutation": "非負整数keyを安定sortしたときの元の添字順を返す。",
    "coordinate_compress": "値の大小関係を保った0始まりの順位へ座標圧縮する。",
    "count_increasing_sequences": "lower[i]以上upper[i]未満を満たす広義単調増加列の個数を求める。",
    "count_spanning_trees": "無向グラフの全域木の個数をMatrix-Tree theoremで求める。",
    "minplus_conv_convex": "2つの凸列のmin-plus畳み込みを差分列のmergeで求める。",
    "concave_max_plus_convolution": "凹列と一般列のmax-plus畳み込みを求める。",
    "ensure_permutation": "列が0からn-1までを1回ずつ含む置換か判定する。",
    "fibonacci": "index番目のFibonacci数を高速doublingで求める。",
    "lis": "最長増加部分列の長さを求め、必要なら添字列と値列も復元する。",
    "lsb_index": "正整数の最下位1-bitの位置を0-indexedで返す。",
    "mcs_order": "最大重み探索（MCS）で頂点を選ぶ順序を返す。",
    "minplus_conv": "一般列と凸列のmin-plus畳み込みを高速に求める。",
    "msb_index": "正整数の最上位1-bitの位置を0-indexedで返す。",
    "multiplicative_convolution": "素数modの乗法に沿った畳み込みを計算する。",
    "replacement_paths": "各辺を1本ずつ除いた場合のsource-target最短距離をまとめて求める。",
    "split_mod_progression": "(multiplier*i+addend) mod modulusを等差な区間へ分割する。",
    "tree_distance_counts": "木の頂点pair数を距離ごとに数える。",
    "fps_shrink": "昇冪係数列を法で正規化し、末尾の0を除いた新しいlistを返す。",
    "fps_subtract": "第1の形式的冪級数から第2の級数を係数ごとに減算する。",
    "fps_negate": "形式的冪級数の全係数の符号を法の上で反転する。",
    "fps_multiply": "2つの昇冪係数列を畳み込み、積の係数列を返す。法998244353では専用NTT経路を使う。",
    "fps_derivative": "昇冪係数列で表した形式的冪級数を微分する。",
    "fps_evaluate": "昇冪係数列で表した多項式を指定した値へ代入する。",
    "fps_inverse": "形式的冪級数の乗法逆数を指定した係数数まで求める。",
    "fps_logarithm": "定数項が1の形式的冪級数の対数を指定した係数数まで求める。",
    "fps_exponential": "定数項が0の形式的冪級数の指数を指定した係数数まで求める。",
    "fps_power": "形式的冪級数の整数乗を指定した係数数まで求める。",
    "fps_square_root": "形式的冪級数の平方根を指定した係数数まで求め、存在しなければNoneを返す。",
    "fps_taylor_shift": "多項式f(x)からf(x+shift)の昇冪係数列を求める。",
    "inversion_count": "列で i < j かつ values[i] > values[j] となる組数を求める。",
    "knapsack_01": "各品物を高々1回選ぶ0/1 knapsackの到達可能状態を計算する。",
    "knapsack_01_max": "各品物を高々1回選ぶ0/1 knapsackの最大価値を求める。",
    "kth_on_path": "2頂点間のpath上で始点からk個進んだ頂点を返す。",
    "merge_intervals": "重なる区間を併合し、互いに交わらない半開区間列を返す。",
    "num_vertices": "現在登録されている頂点数を返す。",
    "parent_edge_of": "指定頂点と親を結ぶ辺IDを返す。",
    "parent_of": "指定頂点の親頂点を返す。",
    "permute": "permutationに従ってvaluesを並べ替えた新しいlistを返す。",
    "permute_in_place": "permutationに従ってvalues自体を破壊的に並べ替える。",
    "radix_sort_nonnegative": "非負整数列をradix sortで昇順に並べる。",
    "submasks": "maskの部分maskを大きい順に列挙する。",
    "supermasks": "指定bit幅の範囲でmaskを含む上位maskを列挙する。",
    "choice": "空でない列から1要素を一様に選ぶ。",
    "next_u64": "内部状態を1回進め、符号なし64bit整数を返す。",
    "randrange": "半開区間から偏りのないランダム整数を1個返す。",
    "uniform": "両端を含む閉区間から偏りのないランダム整数を1個返す。",
    "uniform_bool": "FalseとTrueを同じ確率で返す。",
    "uniform01": "0以上1未満の実数を53bit精度で生成する。",
    "shuffle": "mutableな列をFisher–Yates法で破壊的に並べ替える。",
    "permutation": "連続する整数を一様ランダムに並べ替えた置換を返す。",
    "sample": "列から重複なしで指定個数を一様に選ぶ。",
    "sample_range": "閉区間内の整数から重複なしで指定個数を一様に選ぶ。",
    "string": "指定alphabetから独立に文字を選んだ文字列を生成する。",
    "edge_count": "保持している辺の本数を返す。",
    "add_directed_edge": "有向辺をedge-listへ追加し、その位置を返す。",
    "add_undirected_edge": "無向辺をedge-listへ追加し、その位置を返す。",
    "to_adjacency_list": "edge-listを頂点ごとの隣接辺listへ変換する。",
    "to_adjacency_matrix": "edge-listを辺重み入りの隣接行列へ変換する。",
    "format_edges": "辺を競プロ入力で使える改行区切り文字列へ整形する。",
    "set_seed": "乱数状態を指定seedから作り直し、generator自身を返す。",
    "single": "1要素だけを含む区間のMaxIntervalを作る。",
    "tree": "Prüfer codeからラベル付き木を一様ランダムに生成する。",
    "star": "中心頂点を一様に選んだstar graphを生成する。",
    "complete": "n頂点の完全単純graphを生成する。",
    "simple": "n頂点m辺の単純無向graphを一様に生成する。",
    "erdos_renyi": "各辺を独立に指定確率で含めたG(n,p)を生成する。",
    "unicyclic": "n頂点n辺でcycleをちょうど1個持つ連結graphを生成する。",
    "tree_center": "木の直径に対する中心頂点を1個または2個返す。",
    "tree_centroid": "取り除いた後の各成分が元の半分以下になる重心を返す。",
}


# These names are intentionally shared because their user-facing operation is
# identical across modules. Other repeated names belong in API_DETAILS_BY_SYMBOL.
SHARED_PURPOSE_NAMES = {
    "component_size",
    "get_edge",
    "kth_on_path",
    "pairs",
    "parent_of",
}


ARGUMENT_DETAILS = {
    "adjacency": "各頂点の隣接辺を並べた隣接list",
    "arm_count": "選択肢（arm）の個数",
    "block_size": "1ブロックに含める要素数",
    "build": "初期化時に前処理まで実行するか",
    "build_dag": "強連結成分を縮約したDAGも構築するか",
    "check_nonnegative": "負の辺重みがないことを検査するか",
    "check_weights": "全ての辺重みが0または1か検査するか",
    "combine": "2つの集約値をまとめる二項関数",
    "duration": "探索を続ける秒数",
    "end_temperature": "焼きなまし終了時の温度",
    "exact": "近似を使わず厳密な条件で処理するか",
    "fill_frequency": "初期値を何個あるものとして数えるか",
    "fill_value": "未設定位置に入れる初期値",
    "hash_function": "候補を同一判定するためのhash関数",
    "include_left": "左端を結果に含めるか",
    "include_right": "右端を結果に含めるか",
    "increasing_slopes": "直線の傾きを昇順で追加するか",
    "initialize": "初期状態を作って返す関数",
    "insert": "要素を現在の状態へ追加する関数",
    "k": "選ぶ個数または0-indexedの順位",
    "lazy_identity": "遅延作用を何もしない値",
    "lexicographical": "頂点番号が小さい順を優先するか",
    "lower_bound": "探索対象とする値の下限",
    "max_iterations": "反復回数の上限。Noneなら時間だけで終了判定する",
    "minimum": "値の下限。Noneなら入力から決める",
    "output": "各queryの現在の答えを返す関数",
    "p": "操作する位置（0始まり）または、このAPIで使う法",
    "propose": "現在状態から次の候補状態と評価差を作る関数",
    "python_int_sum": "区間和をPythonの任意精度整数で保持するか",
    "return_argmax": "最大値に加えて選んだ添字も返すか",
    "return_argmin": "最小値に加えて選んだ添字も返すか",
    "rollback": "snapshotで保存した状態まで巻き戻す関数",
    "snapshot": "現在状態を保存し、巻き戻し位置を返す関数",
    "start_temperature": "焼きなまし開始時の温度",
    "state_max": "同時に保持する候補状態数",
    "update": "候補状態を1回更新し、状態と評価を返す関数",
    "with_distance": "頂点番号だけでなく距離も返すか",
    "zero_indexed": "頂点番号を0始まりで出力するか",
    "target_depth": "祖先として取得したい根からの深さ",
    "alphabet": "生成文字の候補を並べた空でない文字列または列",
    "allow_empty": "長さ0の半開区間も許すか",
    "edge_count": "生成する辺の本数",
    "positive": "各要素を1以上に制限するか",
    "probability": "各候補を選ぶ確率（0.0以上1.0以下）",
    "sort_result": "選んだ整数を昇順へsortして返すか",
    "weight_min": "生成する辺重みの下限（含む）",
    "weight_max": "生成する辺重みの上限（含む）",
    "weighted": "辺重みを生成し、出力にも含めるか",
}


RETURN_DETAILS = {
    "bfs_csr": "tuple[list[int], list[int]] — 1つ目は各頂点までの辺数（未到達は-1）、2つ目は経路復元用の直前頂点（未設定は-1）",
    "bipartite_coloring_csr": "list[int] | None — 各頂点の色0/1。二部グラフでなければNone",
    "connected_components_csr": "tuple[list[int], list[list[int]]] — 1つ目は頂点ごとの成分ID、2つ目は各成分に属する頂点の列",
    "comb_small_k": (
        r"int — 二項係数 $\binom{n}{k}$ を $\mathrm{mod}$ で割った余り。"
        r"$0 \le k \le n$ でなければ0"
    ),
    "concave_max_plus_convolution": (
        r"list[number]、return_argmax=Trueならtuple[list[number], list[int]] — "
        r"値の列 $c$ は $c_k=\max_{i+j=k}(\mathrm{concave}_i+\mathrm{arbitrary}_j)$。"
        r"長さは $\lvert\mathrm{concave}\rvert+\lvert\mathrm{arbitrary}\rvert-1$。"
        r"添字列の $k$ 番目は最大値を作った $i$"
    ),
    "count_increasing_sequences": "int — 条件を満たす列の個数をmodで割った0以上mod未満の値",
    "count_spanning_trees": "int — 無向全域木の重み付き個数をmodで割った値",
    "dijkstra_csr": "tuple[list[number], list[int]] — 1つ目は各頂点への最短距離（未到達はinf）、2つ目は経路復元用の直前頂点（未設定は-1）",
    "divisors": "list[int] — numberの正の約数を昇順に並べた列",
    "euler_phi": "int — 1以上number以下でnumberと互いに素な整数の個数",
    "factor_count_pairs": "list[tuple[int, int]] — (素因数, 指数)を素因数の昇順に並べた列",
    "mobius": "int — numberのMöbius関数値（-1、0、1のいずれか）",
    "mcs_order": "list[int] — MCSで選ばれた頂点番号を先頭から並べた長さnの列",
    "minplus_conv": (
        r"list[number] または tuple[list[number], list[int]] — "
        r"$c_k=\min_{i+j=k}(\mathrm{arbitrary}_i+\mathrm{convex}_j)$ と、"
        "return_argmin=Trueでは最小値を作る凸列側の添字"
    ),
    "minplus_conv_convex": (
        r"list[number] — $c_k=\min_{i+j=k}(\mathrm{first}_i+\mathrm{second}_j)$ "
        r"を格納した長さ $\lvert\mathrm{first}\rvert+\lvert\mathrm{second}\rvert-1$ の列"
    ),
    "multiplicative_convolution": (
        r"list[int] — $c_k=\sum_{ij\equiv k\pmod p} "
        r"\mathrm{first}_i\mathrm{second}_j$ を格納した長さ $p=\mathrm{prime}$ の列"
    ),
    "pollard_rho": "int — numberの非自明な因数。numberが素数ならnumber自身",
    "prime_factors": "list[int] — 素因数を重複込みで昇順に並べた列",
    "replacement_paths": "list[number] — index iはedges[i]を除いたsource-target最短距離。到達不能ならinf",
    "scc_ids_csr": "tuple[int, list[int]] — 強連結成分数と、頂点ごとの成分ID",
    "scc": "tuple[list[int], list[list[int]]] — 頂点ごとの成分IDと、各成分に属する頂点の列",
    "scc_csr": "tuple[list[int], list[list[int]]] — 頂点ごとの成分IDと、各成分に属する頂点の列",
    "split_mod_progression": "list[tuple[int, int, int, int, int]] — (開始index, 開始値, index差, 値の差, 長さ)の列",
    "tree_distance_counts": (
        r"list[int] — $\mathrm{result}[d]$ は距離が $d$ の頂点のunordered pair数。"
        r"include_same=Trueなら $\mathrm{result}[0]$ は頂点数"
    ),
    "zero_one_bfs_csr": "tuple[list[int], list[int]] — 1つ目は各頂点への最短距離（未到達はinf）、2つ目は経路復元用の直前頂点（未設定は-1）",
    "permute": "list[object] — permutationの順にvaluesの要素を並べた新しいlist",
    "permute_in_place": "list[object] — permutationの順へ並べ替えた入力valuesと同じobject",
    "tree_center": "list[int] — 木の中心頂点番号を昇順に並べた長さ1または2のlist",
    "tree_centroid": "list[int] — 木の重心頂点番号を昇順に並べた長さ1または2のlist",
    "fps_shrink": "list[number] — 法で正規化し末尾の0を除いた昇冪係数列",
    "fps_subtract": "list[number] — 第1入力から第2入力を引いた昇冪係数列",
    "fps_negate": "list[number] — 各係数の符号を反転した昇冪係数列",
    "fps_multiply": (
        r"list[number] — 積 $f(x)g(x)$ を表す長さ "
        r"$\lvert f\rvert+\lvert g\rvert-1$ の昇冪係数列"
    ),
    "fps_derivative": (
        r"list[number] — 導関数 $f'(x)$ を表す長さ "
        r"$\max(0,\lvert f\rvert-1)$ の昇冪係数列"
    ),
    "fps_evaluate": (
        r"int — $f(\mathrm{value})\bmod\mathrm{mod}$。"
        r"$0 \le \mathrm{answer}<\mathrm{mod}$"
    ),
    "fps_inverse": (
        r"list[number] — $f(x)g(x)\equiv1\pmod{x^{\mathrm{degree}}}$ を満たす "
        r"$g(x)$ の、長さ $\mathrm{degree}$ の昇冪係数列"
    ),
    "fps_logarithm": (
        r"list[number] — $\log f(x)\bmod x^{\mathrm{degree}}$ の、"
        r"長さ $\mathrm{degree}$ の昇冪係数列"
    ),
    "fps_exponential": (
        r"list[number] — $\exp f(x)\bmod x^{\mathrm{degree}}$ の、"
        r"長さ $\mathrm{degree}$ の昇冪係数列"
    ),
    "fps_power": (
        r"list[number] — $f(x)^{\mathrm{exponent}}\bmod x^{\mathrm{degree}}$ の、"
        r"長さ $\mathrm{degree}$ の昇冪係数列"
    ),
    "fps_square_root": (
        r"list[number] | None — $g(x)^2\equiv f(x)\pmod{x^{\mathrm{degree}}}$ を満たす "
        r"$g(x)$ の係数列。存在しなければNone"
    ),
    "fps_taylor_shift": (
        r"list[number] — $f(x+\mathrm{shift})$ を表す入力と同じ長さの昇冪係数列"
    ),
    "choice": "object — 入力列から一様に選んだ1要素",
    "shuffle": "mutable sequence — 並べ替え後の入力と同じobject",
    "permutation": (
        r"list[int] — $\mathrm{start}$ から $\mathrm{start}+\mathrm{size}-1$ までを"
        r"1回ずつ含むランダムな列"
    ),
    "sample": "list[object] — 入力列から重複なしで選んだcount要素",
    "sample_range": "list[int] — 指定閉区間から重複なしで選んだcount個の整数",
    "string": "str — alphabetから生成したlength文字の文字列",
    "edge_count": "int — Graphが保持している辺の本数",
    "add_directed_edge": "int — 追加した辺のedge-list内の0-indexed位置",
    "add_undirected_edge": "int — 追加した辺のedge-list内の0-indexed位置",
    "to_adjacency_list": "list[list[Edge]] — 頂点ごとに外向きEdgeを並べた隣接list",
    "to_adjacency_matrix": (
        r"list[list[number]] — 行を始点、列を終点とする $n\times n$ の辺重み行列"
    ),
    "format_edges": "str — 1辺1行の改行区切り文字列（末尾改行なし）",
    "set_seed": "UndirectedGraphGenerator — 状態をresetしたgenerator自身",
    "tree": r"Graph — $n$ 頂点 $n-1$ 辺の連結な木",
    "star": r"Graph — $n$ 頂点 $\max(0,n-1)$ 辺のstar graph",
    "complete": r"Graph — $n$ 頂点 $n(n-1)/2$ 辺の完全graph",
    "simple": "Graph — n頂点edge_count辺で自己loop・多重辺のないgraph",
    "erdos_renyi": "Graph — 各候補辺を独立にprobabilityで含めた単純graph",
    "unicyclic": "Graph — n頂点n辺でcycleを1個だけ持つ連結単純graph",
}


# API names such as ``get`` and ``query`` are reused throughout the library.
# Details that cannot be inferred from the name or AST are therefore keyed by
# source module, owning class (None for a top-level function), and symbol name.
API_DETAILS_BY_SYMBOL = {
    ("fps998/MultipointEvaluation.py", None, "multipoint_evaluation"): {
        "description": "998244353 上の多項式を、すべての評価点で高速に一括評価する。",
        "argumentDescriptions": {
            "polynomial": "昇べき順の係数列。polynomial[i] は x^i の係数。",
            "points": "評価する点を並べた列。",
        },
        "returnFormat": "list[int]",
        "returnDescription": (
            "points と同じ長さの列 result。"
            "result[i] = polynomial(points[i]) mod 998244353。"
        ),
    },
    ("fps998/MultipointEvaluation.py", None, "polynomial_interpolation"): {
        "description": "998244353 上で、相異なる点と値から多項式を復元する。",
        "argumentDescriptions": {
            "points": "互いに異なる補間点を並べた列。",
            "values": "values[i] が points[i] における値となる列。",
        },
        "returnFormat": "list[int]",
        "returnDescription": (
            "長さ len(points) の昇べき順係数列 result。"
            "result(points[i]) = values[i] mod 998244353。"
        ),
    },
    ("fps/IncreasingSequences.py", None, "count_increasing_sequences"): {
        "description": (
            r"各位置で $\mathrm{lower}_i \le x_i < \mathrm{upper}_i$ を満たす"
            r"広義単調増加列 $x_0 \le \cdots \le x_{N-1}$ の個数を求める。"
        ),
        "argumentDescriptions": {
            "lower": (
                r"各位置の下限を並べた列 $\mathrm{lower}$。位置 $i$ では "
                r"$\mathrm{lower}_i$ を含む。"
            ),
            "upper": (
                r"各位置の上限を並べた列 $\mathrm{upper}$。位置 $i$ では "
                r"$\mathrm{upper}_i$ を含まない。lowerと同じ長さ。両列は未整列でもよく、負数も使える。"
            ),
            "mod": "正の法。998244353では分割統治とNTT、それ以外では値域を走査するDPを使う。",
        },
        "returnFormat": "int",
        "returnDescription": (
            r"条件を満たす列の個数を $\mathrm{mod}$ で割った余り。"
            r"$0 \le \mathrm{answer} < \mathrm{mod}$。同じ値が続く列も数える。"
            "条件を満たす列がなければ0、空列は1通りとして数える。入力列は変更しない。"
        ),
    },
    ("combinatorial_series/StirlingNumbers.py", None, "stirling_first_row"): {
        "description": (
            r"固定した $n=\mathrm{order}$ について、第一種 Stirling 数を "
            r"$0 \le k \le n$ の順に求める。"
        ),
        "argumentDescriptions": {
            "order": r"固定する第1引数 $n$。",
            "signed": (
                r"Falseなら符号なし $c(n,k)$、Trueなら符号付き $s(n,k)$ を返す。"
            ),
            "mod": "法。orderより大きい素数を指定する。",
        },
        "returnFormat": "list[int]",
        "returnDescription": (
            r"長さ $\mathrm{order}+1$ の列 $\mathrm{result}$。"
            r"$\mathrm{result}[k]$ は指定した符号規約の第一種 Stirling 数。"
        ),
    },
    ("combinatorial_series/StirlingNumbers.py", None, "stirling_second_row"): {
        "description": (
            r"固定した $n=\mathrm{order}$ について、第二種 Stirling 数 "
            r"$S(n,k)$ を $0 \le k \le n$ の順に求める。"
        ),
        "argumentDescriptions": {
            "order": r"固定する第1引数 $n$。",
            "mod": "法。orderより大きい素数を指定する。",
        },
        "returnFormat": "list[int]",
        "returnDescription": (
            r"長さ $\mathrm{order}+1$ の列 $\mathrm{result}$。"
            r"$\mathrm{result}[k]=S(\mathrm{order},k)$。"
        ),
    },
    ("combinatorial_series/StirlingNumbers.py", None, "stirling_first_column"): {
        "description": (
            r"固定した $k=\mathrm{column}$ について、符号なし第一種 Stirling 数 "
            r"$c(n,k)$ を $0 \le n \le \mathrm{upper}$ の範囲で求める。"
        ),
        "argumentDescriptions": {
            "column": r"固定する第2引数 $k$。",
            "upper": r"求める最大の第1引数 $n$。この値を含む。",
            "mod": "法。upperより大きい素数を指定する。",
        },
        "returnFormat": "list[int]",
        "returnDescription": (
            r"長さ $\mathrm{upper}+1$ の列 $\mathrm{result}$。"
            r"$\mathrm{result}[n]=c(n,\mathrm{column})$ で、"
            r"$n<\mathrm{column}$ の要素は0。upper < columnなら空list。"
        ),
    },
    ("combinatorial_series/StirlingNumbers.py", None, "stirling_second_column"): {
        "description": (
            r"固定した $k=\mathrm{column}$ について、第二種 Stirling 数 "
            r"$S(n,k)$ を $0 \le n \le \mathrm{upper}$ の範囲で求める。"
        ),
        "argumentDescriptions": {
            "column": r"固定する第2引数 $k$。",
            "upper": r"求める最大の第1引数 $n$。この値を含む。",
            "mod": "法。upperより大きい素数を指定する。",
        },
        "returnFormat": "list[int]",
        "returnDescription": (
            r"長さ $\mathrm{upper}+1$ の列 $\mathrm{result}$。"
            r"$\mathrm{result}[n]=S(n,\mathrm{column})$ で、"
            r"$n<\mathrm{column}$ の要素は0。upper < columnなら空list。"
        ),
    },
    ("tree/AuxiliaryTree.py", "AuxiliaryTree", "get"): {
        "description": (
            "verticesと、それらを結ぶために必要なLCAだけを含む圧縮木を構築する。"
            "圧縮木の頂点は0から振り直される。"
        ),
        "returnFormat": "(auxiliary, original_vertices)",
        "returnDescription": (
            "親から子へ向かう圧縮木の隣接リストと、圧縮後の各頂点を"
            "元の木の頂点番号へ戻す対応表。入力が空なら両方とも空のlist。"
        ),
        "returnParts": (
            {
                "name": "auxiliary",
                "format": "list[list[int]] | list[list[tuple[int, int]]]",
                "description": (
                    "auxiliary[i]は圧縮木の頂点iの子indexを並べたlist。"
                    "空でなければ根はindex 0。with_distance=Trueでは各要素が"
                    "(child_index, distance)になり、distanceは元の木で親子間に"
                    "ある辺の本数。"
                ),
            },
            {
                "name": "original_vertices",
                "format": "list[int]",
                "description": (
                    "original_vertices[i]は、圧縮木の頂点iに対応する元の木の"
                    "頂点番号。指定した頂点に加えて、構築に必要なLCAも含む。"
                ),
            },
        ),
    },
    ("tree/CentroidDecomposition.py", "CentroidDistanceFenwick", "add"): {
        "description": "頂点vertexに保存されている値へdeltaを加える。",
        "returnDescription": "値は返さない。以後のqueryへ加算後の値を反映する。",
    },
    ("tree/CentroidDecomposition.py", "CentroidDistanceFenwick", "set"): {
        "description": "頂点vertexに保存されている値をvalueへ置き換える。",
        "returnDescription": "値は返さない。以後のqueryへ新しい値を反映する。",
    },
    ("tree/CentroidDecomposition.py", "CentroidDistanceFenwick", "query"): {
        "description": (
            r"vertexからの距離が半開区間 $[\mathrm{lower},\mathrm{upper})$ に入る"
            "頂点の値を合計する。"
            "upper=Noneなら距離の上限を設けない。"
        ),
        "returnFormat": "number",
        "returnDescription": (
            r"$\mathrm{lower}\le\operatorname{dist}(\mathrm{vertex},u)<\mathrm{upper}$ を"
            r"満たすすべての頂点 $u$ に対する $\sum_u\mathrm{values}[u]$。"
            "query(vertex)は木全体の値の合計を返す。"
        ),
    },
    ("algorithm/IntegerUtilities.py", None, "integer_nth_root"): {
        "description": "n 乗しても N を超えない最大の非負整数を求める。",
        "argumentDescriptions": {"number": "非負整数 N。", "degree": "正整数 n。平方根なら 2、立方根なら 3。"},
        "returnFormat": "int",
        "returnDescription": r"$$r^n \le N < (r+1)^n$$ を満たす整数 r。N が負、または n が 0 以下なら ValueError。",
    },
    ("convolution/MinPlusConvolution.py", None, "minplus_conv"): {
        "description": (
            r"一般列 $a=\mathrm{arbitrary}$ と凸列 $b=\mathrm{convex}$ のmin-plus畳み込み "
            r"$c_k=\min_{i+j=k}(a_i+b_j)$ をmonotone minimaで高速に求める。"
        ),
        "argumentDescriptions": {
            "arbitrary": "任意の数列a。凸性は不要。",
            "convex": (
                r"離散凸な数列b。差分 $b_{i+1}-b_i$ が広義単調増加であること。"
            ),
            "return_argmin": "最小値に加えて、選ばれた凸列側の添字jも返すか",
        },
        "returnFormat": "list[number] | tuple[list[number], list[int]]",
        "returnDescription": (
            r"values[k]は $\min_{i+j=k}(a_i+b_j)$。return_argmin=Trueでは "
            r"$(\mathrm{values},\mathrm{indices})$ を返し、"
            r"$\mathrm{indices}[k]=j$ は最小値を作った凸列側の添字。"
        ),
        "returnParts": (
            {
                "name": "values",
                "format": "list[number]",
                "description": r"$\mathrm{values}[k]=\min_{i+j=k}(a_i+b_j)$。",
            },
            {
                "name": "indices",
                "format": "list[int]",
                "description": "return_argmin=Trueのときだけ返す、最小値を作った凸列側の添字j。",
            },
        ),
    },
    ("convolution/MinPlusConvolution.py", None, "minplus_conv_convex"): {
        "description": (
            r"2つの凸列 $a=\mathrm{first}$、$b=\mathrm{second}$ のmin-plus畳み込み "
            r"$c_k=\min_{i+j=k}(a_i+b_j)$ を差分列のmergeで求める。"
        ),
        "argumentDescriptions": {
            "first": r"離散凸な数列a。差分 $a_{i+1}-a_i$ が広義単調増加であること。",
            "second": r"離散凸な数列b。差分 $b_{i+1}-b_i$ が広義単調増加であること。",
        },
        "returnFormat": "list[number]",
        "returnDescription": (
            r"長さ $\lvert a\rvert+\lvert b\rvert-1$ の列c。"
            r"$c_k=\min_{i+j=k}(a_i+b_j)$。"
        ),
    },
    ("convolution/MinPlusConvolution.py", None, "minplus_conv_concave"): {
        "description": r"一般列aと凹列bから $c_k=\min_{i+j=k}(a_i+b_j)$ を求める。入力列は変更しない。",
        "argumentDescriptions": {
            "arbitrary": "任意の有限な数値の列a。凹性・単調性は不要。",
            "concave": r"有限な数値の凹列b。差分 $b_{j+1}-b_j$ が広義単調減少であること。凸列はminplus_convへ渡す。",
            "return_argmin": "最小値を作る凹列側の添字jも返すか。同じ最小値を作る候補の選び方は保証しない。",
        },
        "returnFormat": "list[number] | tuple[list[number], list[int]]",
        "returnDescription": "両方が空でないとき、長さlen(arbitrary)+len(concave)-1の最小値列。return_argmin=Trueでは(values, indices)。どちらかが空なら[]、添字も要求した場合は([], [])。",
        "returnParts": (
            {"name": "values", "format": "list[number]", "description": r"values[k]は $\min_{i+j=k}(a_i+b_j)$。"},
            {"name": "indices", "format": "list[int]", "description": "return_argmin=Trueのときだけ返す。j=indices[k]としてarbitrary[k-j]+concave[j]==values[k]となる。"},
        ),
    },
    (
        "arithmetic_convolution/MultiplicativeConvolutionModPrime.py",
        None,
        "multiplicative_convolution",
    ): {
        "description": (
            r"素数 $p=\mathrm{prime}$ の剰余類の乗法に沿った畳み込み "
            r"$c_k=\sum_{ij\equiv k\pmod p}\mathrm{first}_i\mathrm{second}_j$ を求める。"
        ),
    },
    ("combinatorics/Combination.py", None, "comb_small_k"): {
        "description": (
            r"$n$ が大きく $k$ が小さいとき、二項係数 $\binom{n}{k}$ を乗法式で求める。"
        ),
    },
    ("combinatorics/Combination.py", "Comb", "F"): {
        "argumentDescriptions": {"a": "階乗を求める整数。0以上mod未満。"},
        "description": r"階乗 $a!\bmod\mathrm{mod}$ を返す。",
        "returnFormat": "int",
        "returnDescription": r"$a!\bmod\mathrm{mod}$。",
    },
    ("combinatorics/Combination.py", "Comb", "Fi"): {
        "argumentDescriptions": {"a": "逆階乗を求める整数。0以上mod未満。"},
        "description": r"逆階乗 $(a!)^{-1}\bmod\mathrm{mod}$ を返す。",
        "returnFormat": "int",
        "returnDescription": r"$a!\,x\equiv1\pmod{\mathrm{mod}}$ を満たす $x$。",
    },
    ("combinatorics/Combination.py", "Comb", "inv"): {
        "description": r"正の整数 $n$ の乗法逆元 $n^{-1}\bmod\mathrm{mod}$ を返す。",
        "argumentDescriptions": {
            "n": r"逆元を求める整数。$1\le n<\mathrm{mod}$。",
        },
        "returnFormat": "int",
        "returnDescription": r"$n\,x\equiv1\pmod{\mathrm{mod}}$ を満たす $x$。",
    },
    ("combinatorics/Combination.py", "Comb", "P"): {
        "argumentDescriptions": {"a": "区別できるものの総数。", "b": "選んで並べる個数。"},
        "description": r"順列数 $P(a,b)=a!/(a-b)!$ を $\mathrm{mod}$ で割った余りを返す。",
        "returnFormat": "int",
        "returnDescription": (
            r"$P(a,b)\bmod\mathrm{mod}$。$0\le b\le a$ でなければ0。"
        ),
    },
    ("combinatorics/Combination.py", "Comb", "H"): {
        "argumentDescriptions": {"a": "種類数。", "b": "重複を許して選ぶ個数。"},
        "description": (
            r"$a$ 種類から重複を許して $b$ 個選ぶ重複組合せ "
            r"$H(a,b)=\binom{a+b-1}{b}$ を返す。"
        ),
        "returnFormat": "int",
        "returnDescription": r"$H(a,b)\bmod\mathrm{mod}$。",
    },
    ("combinatorics/Combination.py", "Comb", "M"): {
        "description": "各種類の個数を渡して、区別できる並べ方の総数を求める。",
        "argumentDescriptions": {"k": "種類ごとの個数を可変長引数で渡す。例: M(2, 1, 3)。"},
        "returnFormat": "int",
        "returnDescription": r"$(\sum_i k_i)!/\prod_i k_i!$ をmodで割った余り。負の個数を含むなら0、引数なしなら1。",
    },
    ("tree/LCA.py", "LCA", "__call__"): {
        "description": "u と v の共通の祖先のうち、最も深い頂点を求める。",
        "returnFormat": "int",
        "returnDescription": "uとvの最小共通祖先の頂点番号。異なる連結成分なら-1。",
    },
    ("tree/LCA.py", "LCA", "dis"): {
        "description": "uからvまでの単純路に含まれる辺数を返す。",
        "returnFormat": "int",
        "returnDescription": "辺数距離。同じ頂点なら0、異なる連結成分なら-1。",
    },
    ("combinatorics/Combination.py", "Comb", "catalan"): {
        "description": (
            r"$(0,0)$ から右へ $n$ 回、上へ $m$ 回進み、途中の全ての点で "
            r"$y\le x+k$ を保つ格子路の本数を求める。境界 $y=x+k$ 上は通れる。"
        ),
        "argumentDescriptions": {
            "n": "右へ進む回数。0以上。",
            "m": "上へ進む回数。0以上。",
            "k": r"許す高さの差。経路は $y\le x+k$ を満たす。",
        },
        "returnFormat": "int",
        "returnDescription": (
            r"条件を満たす格子路数をmodで割った余り。終点が境界より上なら0。"
        ),
    },
    ("combinatorics/BinomialQueries.py", None, "comb_prefix_sums"): {
        "description": "n 個から m 個以下を選ぶ方法を一括で数える。0 個の選び方も含む。",
        "argumentDescriptions": {
            "queries": "整数の組 `(n, m)` の列。0 ≤ m ≤ n < mod。右端 m を含む。",
            "mod": "答えを割る奇素数。既定値は 998244353。",
        },
        "returnFormat": "list[int]",
        "returnDescription": r"入力順に各組の $\sum_{k=0}^{m}\binom{n}{k}$ を mod で割った余りを並べたリスト。",
    },
    ("combinatorics/BinomialQueries.py", None, "comb_range_sums"): {
        "description": "n 個から l 個以上 r 個未満を選ぶ方法を一括で数える。",
        "argumentDescriptions": {
            "queries": "整数の組 `(n, l, r)` の列。0 ≤ n < mod、l ≤ r。半開区間 [l, r) のうち 0 ≤ k ≤ n の項だけを足す。",
            "mod": "答えを割る奇素数。既定値は 998244353。",
        },
        "returnFormat": "list[int]",
        "returnDescription": r"入力順に各組の $\sum_{l\le k<r}\binom{n}{k}$ を mod で割った余りを並べたリスト。空区間は 0。",
    },
    ("combinatorics/BinomialQueries.py", "BinomialPrefix", "move"): {
        "argumentDescriptions": {"n": "全体の個数。0 ≤ n < mod。", "m": "選ぶ個数の上限。0 ≤ m ≤ n。m を含む。"},
        "description": (
            r"現在位置から $(n,m)$ へ移動し、$\sum_{k=0}^{m}\binom{n}{k}$ を返す。"
        ),
        "returnFormat": "int",
        "returnDescription": r"移動後の $\sum_{k=0}^{m}\binom{n}{k}\bmod\mathrm{mod}$。",
    },
    ("combinatorics/BinomialQueries.py", "BinomialPrefix", "get"): {
        "description": r"現在位置 $(n,m)$ の $\sum_{k=0}^{m}\binom{n}{k}$ を返す。",
        "returnFormat": "int",
        "returnDescription": r"現在位置の $\sum_{k=0}^{m}\binom{n}{k}\bmod\mathrm{mod}$。",
    },
    ("fenwick_tree/BIT.py", "BIT", "add"): {
        "description": "a[p] に x を加える。",
        "argumentDescriptions": {"p": "加算する位置。0 以上 n 未満。", "x": "加算量。負数も可。"},
        "returnFormat": "None",
        "returnDescription": "値は返さない。範囲外の位置は IndexError。",
    },
    ("fenwick_tree/BIT.py", "BIT", "build"): {
        "description": "長さnのarrで全要素を置き換える。以前の加算は残さない。",
        "argumentDescriptions": {"arr": "現在の要素数nと同じ長さの列。"},
        "returnFormat": "None",
        "returnDescription": "値は返さない。以後の更新・取得はarrの内容を基準にする。",
    },
    ("fenwick_tree/BIT.py", "BIT", "sum0"): {
        "argumentDescriptions": {"r": "先頭から取る個数。0 以上 n 以下。"},
        "description": r"半開区間 $[0,r)$ の和を返す。",
        "returnFormat": "number",
        "returnDescription": r"$\sum_{i=0}^{r-1}a_i$。空区間なら0。",
    },
    ("fenwick_tree/BIT.py", "BIT", "sum"): {
        "argumentDescriptions": {"l": "左端。0 以上 r 以下。", "r": "右端。含めない。n まで指定できる。"},
        "returnFormat": "number",
        "description": (
            r"半開区間 $[l,r)$ の和を返す。"
        ),
        "returnDescription": (
            r"$\sum_{i=l}^{r-1}a_i$。空区間なら0。"
        ),
    },
    ("fenwick_tree/BIT.py", "BIT", "get"): {
        "argumentDescriptions": {"p": "取得する位置。0 以上 n 未満。"},
        "returnFormat": "number",
        "description": "位置 p の現在の値を返す。",
        "returnDescription": r"これまでの更新を反映した $a_p$。",
    },
    ("fenwick_tree/BIT.py", "BIT", "set"): {
        "description": "a[index] を value に置き換える。",
        "argumentDescriptions": {"index": "代入する位置。0 以上 n 未満。", "value": "代入後の値。負数も可。"},
        "returnFormat": "None",
        "returnDescription": "値は返さない。範囲外の位置は IndexError。",
    },
    ("fenwick_tree/BIT.py", "BIT", "__str__"): {
        "description": "配列の現在の値を表示する。",
        "returnFormat": "str",
        "returnDescription": "例: [2, 0, 3]。",
    },
    ("fenwick_tree/BIT.py", "BIT", "__repr__"): {
        "description": "配列の現在の値をクラス名付きで表示する。",
        "returnFormat": "str",
        "returnDescription": "例: BIT([2, 0, 3])。",
    },
    ("fenwick_tree/BIT.py", "BIT", "bisect_left"): {
        "argumentDescriptions": {"w": "累積和で到達したい値。"},
        "description": (
            "sum0(r)がw以上になる最小の右端rを返す。全要素が非負のときに使う。"
        ),
        "returnFormat": "int",
        "returnDescription": (
            "要素番号ではなく先頭からの要素数r。w<=0なら0、合計がw未満ならn+1。"
            "例: [2,3]に対するbisect_left(3)は2。"
        ),
    },
    ("fenwick_tree/BIT.py", "BIT", "bisect_right"): {
        "description": "sum0(r)がw以下になる最大の右端rを返す。全要素が非負のときに使う。",
        "argumentDescriptions": {"w": "和の上限。0以上。"},
        "returnFormat": "int",
        "returnDescription": "0以上n以下の要素数r。末尾の0も含めて最大のrを返す。例: [2,0,3]でbisect_right(2)は2。",
    },
    ("fenwick_tree/DynamicFenwickTree.py", "DynamicFenwickTree", "prefix_sum"): {
        "description": r"先頭からright未満までの和 $\sum_{i=0}^{\mathrm{right}-1}a_i$ を返す。",
        "returnDescription": r"$\sum_{i=0}^{\mathrm{right}-1}a_i$。",
    },
    ("fenwick_tree/DynamicFenwickTree.py", "DynamicFenwickTree", "sum"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ の和を返す。",
        "returnDescription": r"$\sum_{i=\mathrm{left}}^{\mathrm{right}-1}a_i$。",
    },
    ("segment_tree/SegTree.py", "SegTree", "prod"): {
        "returnFormat": "入力要素型",
        "description": "半開区間[l, r)をopで左から畳み込む。",
        "argumentDescriptions": {"l": "区間の左端。0以上r以下。", "r": "区間に含まない右端。n以下。"},
        "returnDescription": (
            r"$\operatorname{op}(a_l,\ldots,a_{r-1})$。"
            "空区間なら単位元e。"
        ),
    },
    ("segment_tree/SegTree.py", "SegTree", "all_prod"): {
        "returnFormat": "入力要素型",
        "description": r"全区間 $[0,n)$ をopで左から畳み込む。",
        "returnDescription": r"全要素のopによる畳み込み。空なら単位元e。",
    },
    ("segment_tree/LazySegTree.py", "LazySegTree", "prod"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ をopで左から畳み込む。",
        "returnDescription": (
            r"$\operatorname{op}(a_{\mathrm{left}},\ldots,a_{\mathrm{right}-1})$。"
            "空区間なら単位元e。"
        ),
    },
    ("segment_tree/LazySegTree.py", "LazySegTree", "all_prod"): {
        "description": r"全区間 $[0,n)$ をopで左から畳み込む。",
        "returnDescription": r"全要素のopによる畳み込み。空なら単位元e。",
    },
    ("combinatorics/Combination.py", "Comb", "C"): {
        "argumentDescriptions": {"a": "区別できるものの総数。", "b": "選ぶ個数。"},
        "description": r"二項係数 $\binom{a}{b}\bmod\mathrm{mod}$ を返す。",
        "returnFormat": "int",
        "returnDescription": (
            r"$\binom{a}{b}\bmod\mathrm{mod}$。$0\le b\le a$ でなければ0。"
        ),
    },
    ("combinatorics/Combination.py", "Comb", "__call__"): {
        "argumentDescriptions": {"a": "区別できるものの総数。", "b": "選ぶ個数。"},
        "description": r"`C(a, b)` と同じく $\binom{a}{b}\bmod\mathrm{mod}$ を返す。",
        "returnFormat": "int",
        "returnDescription": (
            r"$\binom{a}{b}\bmod\mathrm{mod}$。$0\le b\le a$ でなければ0。"
        ),
    },
    ("combinatorics/ArbitraryBinomial.py", "LargePrimeFactorial", "C"): {
        "description": r"Lucasの定理で二項係数 $\binom{n}{k}$ を素数modで求める。",
        "returnFormat": "int",
        "returnDescription": r"$\binom{n}{k}\bmod\mathrm{mod}$。範囲外なら0。",
    },
    ("combinatorics/ArbitraryBinomial.py", "PrimePowerBinomial", "C"): {
        "description": (
            r"二項係数 $\binom{n}{k}$ を素数冪 $\mathrm{prime}^{\mathrm{exponent}}$ で求める。"
        ),
        "returnFormat": "int",
        "returnDescription": r"$\binom{n}{k}\bmod\mathrm{mod}$。範囲外なら0。",
    },
    ("combinatorics/ArbitraryBinomial.py", "ArbitraryModBinomial", "C"): {
        "description": r"二項係数 $\binom{n}{k}$ を任意の正のmodで求める。",
        "returnFormat": "int",
        "returnDescription": r"$\binom{n}{k}\bmod\mathrm{mod}$。範囲外なら0。",
    },
    ("combinatorics/QBinomial.py", "QBinomial", "C"): {
        "description": r"q二項係数 $C_q(\mathrm{number},\mathrm{chosen})$ を求める。",
        "returnFormat": "int",
        "returnDescription": (
            r"$C_q(\mathrm{number},\mathrm{chosen})\bmod\mathrm{mod}$。"
            r"$0\le\mathrm{chosen}\le\mathrm{number}$ でなければ0。"
        ),
    },
    ("combinatorics/RationalBinomial.py", "RationalBinomial", "C"): {
        "description": r"二項係数 $\binom{\mathrm{number}}{\mathrm{chosen}}$ を正確に求める。",
        "returnFormat": "Fraction",
        "returnDescription": (
            r"$\binom{\mathrm{number}}{\mathrm{chosen}}$ を表すFraction。"
            r"$0\le\mathrm{chosen}\le\mathrm{number}$ でなければ0。"
        ),
    },
    ("fps/PolynomialComposition.py", None, "composition"): {
        "description": (
            r"外側の形式的冪級数 $f=\mathrm{outer}$ へ内側の "
            r"$g=\mathrm{inner}$ を代入し、$f(g(x))$ を求める。"
        ),
        "returnFormat": "list[int]",
        "returnDescription": (
            r"$f(g(x))\bmod x^{\mathrm{degree}}$ の係数を定数項から並べた列。"
        ),
    },
    ("random/Random.py", "Random", "composition"): {
        "description": "合計を固定した非負または正の整数列を一様に生成する。",
        "returnFormat": "list[int]",
        "returnDescription": (
            r"$\sum_i \mathrm{result}_i=\mathrm{total}$ を満たす、"
            r"長さ $\mathrm{parts}$ の非負または正の整数列。"
        ),
    },
    ("prime/Factorization.py", None, "factor_count"): {
        "description": "整数を素因数分解し、各素因数の指数を数える。",
        "returnFormat": "dict[int, int]",
        "returnDescription": "keyが素因数、valueがその指数の辞書。",
    },
    ("prime/Sieve.py", "LinearSieve", "factor_count"): {
        "description": "篩の表を使ってvalueを素因数分解する。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "(素因数, 指数)を素因数の昇順に並べた列。",
    },
    ("graph/CSRGraph.py", "CSRGraph", "neighbors"): {
        "description": "vertexから出る辺をCSR内の順に列挙する。",
        "returnFormat": "iterator[tuple[int, number, int]]",
        "returnDescription": "(行き先頂点, 辺重み, 元の辺ID)を辺ごとにyieldする。",
    },
    ("graph/DimensionExpandedGraph.py", "DimensionExpandedGraph", "neighbors"): {
        "description": "座標coordinateと1軸だけが1異なる、grid内の直交近傍を列挙する。",
        "returnFormat": "list[tuple[int, ...]]",
        "returnDescription": "各軸の前後に隣接する、有効な座標tupleの列。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "intervals"): {
        "description": "現在保持している互いに素な半開区間を始点順に列挙する。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": r"保持中の半開区間 $[\mathrm{left},\mathrm{right})$ を始点順に並べた列。",
    },
    ("random/Random.py", "Random", "intervals"): {
        "description": "指定範囲に収まるランダムな半開区間を生成する。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": (
            r"$[\mathrm{lower},\mathrm{upper})$ 内に収まる半開区間 "
            r"$[\mathrm{left},\mathrm{right})$ の列。"
        ),
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "path"): {
        "description": "uとvを結ぶパスをHLD順の区間に分解する。和・最小値・一括加算など、たどる向きによらない操作に使う。",
        "argumentDescriptions": {"edge": "Falseなら両端を含む頂点、Trueならパス上の辺を対象にする。辺の値は子側の頂点のindexに置く。"},
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": (
            "各要素のl, rが半開区間 `[l, r)` を表す。区間は重複せず対象全体を覆うが、uからvへの順序・方向は保証しない。"
            "順序が必要ならpath_orderedを使う。u=vかつedge=Trueなら空リスト。"
        ),
    },
    ("graph_connectivity/NamoriDecomposition.py", "NamoriDecomposition", "path"): {
        "description": "同じ付随木にあるuとvのtree pathを、HLD順の半開区間へ分解する。",
        "returnFormat": "list[tuple[int, int]] | None",
        "returnDescription": (
            r"HLD順の半開区間 $[\mathrm{left},\mathrm{right})$ の列。"
            "2頂点が同じ付随木に属さなければNone。"
            "edge=TrueならLCAに対応する頂点を除く。"
        ),
    },
    ("random/RandomGraph.py", "UndirectedGraphGenerator", "path"): {
        "description": "頂点labelをランダムに並べたpath graphを生成する。",
        "returnFormat": "Graph",
        "returnDescription": r"$n$ 頂点 $\max(0,n-1)$ 辺のpath graph。",
    },
    ("random/RandomGraph.py", "UndirectedGraphGenerator", "connected"): {
        "description": "n頂点edge_count辺の連結単純無向graphを生成する。",
        "returnFormat": "Graph",
        "returnDescription": "n頂点edge_count辺の連結単純graph。",
    },
    ("graph_connectivity/OnlineDynamicConnectivity.py", "OnlineDynamicConnectivity", "connected"): {
        "description": "firstとsecondが現在同じ連結成分に属するか判定する。",
        "returnFormat": "bool",
        "returnDescription": "2頂点が同じ連結成分ならTrue、異なればFalse。",
    },
    ("tree/IncrementalForest.py", "IncrementalForest", "connected"): {
        "description": "firstとsecondが現在同じ木に属するか判定する。",
        "returnFormat": "bool",
        "returnDescription": "2頂点が同じ木に属すればTrue、異なればFalse。",
    },
    ("tree/LinkCutTree.py", "LinkCutTree", "connected"): {
        "description": "firstとsecondが現在同じ木に属するか判定する。",
        "returnFormat": "bool",
        "returnDescription": "2頂点が同じ木に属すればTrue、異なればFalse。",
    },
    ("tree/LinkCutTree.py", "SubtreeLinkCutTree", "connected"): {
        "description": "firstとsecondが現在同じ木に属するか判定する。",
        "returnFormat": "bool",
        "returnDescription": "2頂点が同じ木に属すればTrue、異なればFalse。",
    },
    ("tree/LinkCutTree.py", "SubtreeAddLinkCutTree", "connected"): {
        "description": "firstとsecondが現在同じ木に属するか判定する。",
        "returnFormat": "bool",
        "returnDescription": "2頂点が同じ木に属すればTrue、異なればFalse。",
    },
}


API_DETAILS_BY_SYMBOL.update({
    ("convolution/BinaryFieldConvolution.py", None, "multiply"): {
        "description": "GF(2^64)を係数とする2つの多項式を掛ける。係数の加算はXOR、乗算はt^64+t^4+t^3+t+1による剰余体の積。入力は変更しない。",
        "argumentDescriptions": {
            "first": "第1の昇べき順係数列。各要素は0以上2^64未満の整数で、bit iがt^iの係数を表す。",
            "second": "第2の昇べき順係数列。firstと係数がすべて等しい二乗は、別の配列を渡しても線形時間で処理する。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さN+M-1の列c。c[k]はi+j=kを満たすfirst[i]とsecond[j]の体の積をすべてXORした値。各要素は0以上2^64未満で入力と同じbit表現。末尾の0を保持し、片方が空なら空list。",
    },
    ("convolution/LargeConvolution.py", None, "multiply"): {
        "description": "出力が2^23項を超える場合も、2つの多項式の積をmod 998244353で計算する。入力は変更しない。",
        "argumentDescriptions": {
            "first": "第1の昇べき順整数係数列。list・tuple・arrayを使える。",
            "second": "第2の昇べき順整数係数列。同じobjectを渡す二乗では変換を共有する。",
        },
        "returnFormat": "list[int]",
        "returnDescription": r"長さN+M-1の列c。$c[k]=\sum_{i+j=k}\mathrm{first}[i]\mathrm{second}[j]\bmod 998244353$。各要素は0以上998244353未満。片方が空なら空list。",
    },
    ("fps/FormalPowerSeries.py", None, "fps_add"): {
        "description": "2つの形式的冪級数を係数ごとに加算する。",
        "returnFormat": "list[number]",
        "returnDescription": "2つの入力と同じ法上の和を表す昇べき順係数列。",
    },
    ("fps/FormalPowerSeries.py", None, "fps_integral"): {
        "description": "定数項を0として形式的冪級数を積分する。",
        "returnFormat": "list[number]",
        "returnDescription": r"定数項を0とした不定積分 $\int f(x)\,dx$ を表す、長さ $\lvert f\rvert+1$ の昇べき順係数列。",
    },
    ("fps/FormalPowerSeries.py", None, "fps_div"): {
        "description": r"形式的冪級数の商 $numerator(x)/denominator(x)$ を $x^{degree}$ で打ち切って返す。",
        "argumentDescriptions": {
            "numerator": "分子の昇べき順係数列。",
            "denominator": "定数項が逆元を持つ分母の昇べき順係数列。",
            "degree": "返す係数数。省略時はnumeratorの長さ。",
            "mod": "係数の法。省略時は998244353。",
        },
        "returnFormat": "list[number]",
        "returnDescription": r"長さdegreeの $numerator(x)/denominator(x)\bmod x^{degree}$ の昇べき順係数列。",
    },
    ("fps/FormalPowerSeries.py", None, "fps_product"): {
        "description": "複数の多項式を短いものから畳み込み、全体の積を返す。",
        "returnFormat": "list[number]",
        "returnDescription": "全入力多項式の積を表す昇べき順係数列。",
    },
    ("graph_connectivity/BiconnectedComponents.py", "BiconnectedComponents", "components"): {
        "description": "頂点ごとに、その頂点を含む二頂点連結成分IDを列挙する。",
    },
    ("union_find/PersistentUnionFind.py", "PersistentUnionFind", "components"): {
        "description": "指定versionにある連結成分の個数を返す。",
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode", "depth"): {
        "description": "Stern–Brocot木の根1/1から現在の有理数までの辺数を返す。",
    },
    ("string/PersistentString.py", "PersistentString", "depth"): {
        "description": "内部の永続平衡木の高さを返す。文字列長ではない。",
    },
    ("tree/IncrementalForest.py", "IncrementalForest", "depth"): {
        "description": "vertexが属する木の根からvertexまでの辺数を返す。",
    },
    ("fps/MultivariateFPS.py", "MultivariateFormalPowerSeries", "index"): {
        "description": "多変数の指数tupleを、係数配列の1次元indexへ変換する。",
        "argumentDescriptions": {"indices": "各変数の指数を順に指定する。2変数ではindex(xの指数, yの指数)。"},
        "returnFormat": "int",
        "returnDescription": "coefficients内の位置。base=(W,H)ならi+W*j。各指数がbaseの範囲外ならIndexError。",
    },
    ("graph_connectivity/NamoriDecomposition.py", "NamoriDecomposition", "index"): {
        "description": "vertexに対応するHLD順のindexを返す。",
    },
    ("graph_spanning/MergeTree.py", "MergeTree", "index"): {
        "description": "vertexに対応するmerge tree内部のindexを返す。",
    },
    ("number_theory/MultiplicativeFunctions.py", "DirichletQuotientSeries", "index"): {
        "description": "valueに対応する商列tableのindexを返す。",
    },
    ("number_theory/MultiplicativeFunctions.py", "MultiplicativePrefixSum", "index"): {
        "description": "商集合の値に対応する集計表の添字を返す。",
        "argumentDescriptions": {"value": "limit//iとして現れる正の値。範囲外や商集合にない値は検査しない。"},
        "returnFormat": "int",
        "returnDescription": "prime_count_table・prime_sum_table・runに渡す表の添字。表の0番は未使用で、正の商は降順に並ぶ。",
    },
    ("tree/DSUOnTree.py", "DSUOnTree", "index"): {
        "description": "頂点がEuler順の配列のどこにあるかを求める。",
        "returnFormat": "int",
        "returnDescription": "euler内の位置down[vertex]。部分木は半開区間 [down[vertex], up[vertex]) を占める。",
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "index"): {
        "description": "頂点vの値をsegtreeなどの配列のどこに置くかを求める。",
        "returnFormat": "int",
        "returnDescription": "HLD順の位置tin[v]。元の頂点番号ではない。辺の値は、その辺の子側の頂点の位置に置く。",
    },
    ("ordered_set/OrderedMap.py", "OrderedMap", "kth_element"): {
        "description": "keyの昇順でindex番目にある(key, value)を返す。",
    },
    ("algorithm/RangeQueries.py", "Mo", "run"): {
        "description": "空区間 [0, 0) から始め、order() の順に区間を移す。終了時に空区間には戻さない。",
        "argumentDescriptions": {
            "add_left": "add_left(i): 添字 i の要素を左端に加える。",
            "add_right": "add_right(i): 添字 i の要素を右端に加える。",
            "remove_left": "remove_left(i): 左端の添字 i の要素を除く。",
            "remove_right": "remove_right(i): 右端の添字 i の要素を除く。",
            "get": "get(): 現在の区間の答えを返す。後の更新で内容が変わる場合はコピーを返す。",
        },
        "returnFormat": "list[object]",
        "returnDescription": "登録順の答え。result[i] は add_query が i を返した区間での get() の返り値。",
    },
    ("graph_connectivity/OfflineDynamicConnectivity.py", "OfflineDynamicConnectivity", "run"): {
        "description": "辺の追加・削除とqueryを時系列順にoffline処理する。",
    },
    ("graph_matching/GeneralWeightedMatching.py", "GeneralWeightedMatching", "run"): {
        "description": "端点を共有しない辺を選び、重みの合計を最大にする。辺数の最大化ではない。",
        "returnFormat": "list[int]",
        "returnDescription": "長さvertex_countのlist。result[v]は頂点vと組になる頂点番号、組にならない場合は-1。組になるu,vではresult[u]=vかつresult[v]=u。",
    },
    ("heuristic/SimulatedAnnealing.py", "SimulatedAnnealing", "run"): {
        "description": "proposeで候補を作り、温度に従って受理しながらstateを更新する。",
    },
    ("heuristic/SimulatedAnnealing.py", "SAManager", "run"): {
        "description": "initializeとupdateを使って焼きなましを進め、最良の状態と評価を返す。",
    },
    ("number_theory/MultiplicativeFunctions.py", "MultiplicativePrefixSum", "run"): {
        "description": "素数に対する累積和と素数冪の値から、1からlimitまでの乗法的関数の総和を求める。",
        "argumentDescriptions": {
            "prime_prefix": "長さengine.sizeの列。各商xについてprime_prefix[engine.index(x)]に、x以下の素数pのf(p)の合計を入れる。0番は未使用。入力は変更しない。",
            "prime_power": "prime_power(p, e)でf(p**e)を返す関数。pは素数、eは1以上。同じ引数には同じ値を返す。呼出し回数や順序に依存させない。",
        },
        "returnFormat": "number",
        "returnDescription": "f(1)+…+f(limit)の1個の値。f(1)=1とする。mod指定時はその余り、limit=0なら0。各商ごとの総和を並べたlistではない。",
    },
    ("optimization/RollbackMo.py", "RollbackMo", "run"): {
        "description": "登録した区間queryをrollback Moで処理し、query ID順に結果を返す。",
    },
    ("string/PrefixSubstringLCS.py", "PrefixSubstringLCS", "run"): {
        "description": "登録した各substringとprefixのLCS長をquery ID順にまとめて求める。",
    },
    ("tree/DSUOnTree.py", "DSUOnTree", "run"): {
        "description": "集計対象の頂点を追加・削除し、各頂点vの部分木だけが集計に入った状態でquery(v)を1回ずつ呼ぶ。",
        "argumentDescriptions": {
            "add": "add(v)で頂点vを集計に追加する。実行開始時の集計は空にしておく。",
            "query": "query(v)で現在の集計からvの答えを保存する。呼出し順は保証しない。",
            "remove": "remove(v)で頂点vを集計から除く。addの効果を取り消せる処理を渡す。",
            "reset": "軽い子の部分木をすべてremoveした直後、空の集計に対してreset()を呼ぶ。省略可。removeの代わりではない。",
        },
        "returnFormat": "None",
        "returnDescription": "答えは返さない。query内で配列などへ保存する。callbackの返り値は使わない。終了時は全頂点が集計に残る。",
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("sequence_structure/SWAGDeque.py", "SWAGDeque", "pop"): {
        "returnFormat": "object", "returnDescription": "deque右端から削除した要素。",
    },
    ("string/CompressedTrie.py", "CompressedTrie", "prefix_count"): {
        "returnFormat": "int", "returnDescription": "prefixを接頭辞に持つ登録済み文字列の個数。",
    },
    ("string/Trie.py", "Trie", "prefix_count"): {
        "returnFormat": "int", "returnDescription": "prefixを接頭辞に持つ登録済み文字列の個数。",
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("fps/CompositeExponential.py", None, "inverse_composite_exponential"): {
        "returnFormat": "list[int]", "returnDescription": "入力seriesを逆変換した、入力と同じ長さの係数列。",
    },
    ("fps/PolynomialComposition.py", None, "fps_compose"): {
        "returnFormat": "list[int]", "returnDescription": "outer(inner(x)) mod x^degreeの昇冪係数をdegree個並べたlist。",
    },
    ("fps/PolynomialComposition.py", None, "fps_compositional_inverse"): {
        "returnFormat": "list[int]", "returnDescription": "series(g(x))=x mod x^degreeを満たすgの昇冪係数列。",
    },
    ("fps/SparseFormalPowerSeries.py", None, "sparse_inverse"): {
        "description": "入力の非零項だけを使い、形式的冪級数の逆数を求める。定数項は法に対して逆元を持つ必要がある。",
        "argumentDescriptions": {
            "degree": "返す係数の個数。省略時はlen(series)。",
            "mod": "係数を計算する法。整数を指定する。",
        },
        "returnFormat": "list[int]", "returnDescription": "1/series mod x^degreeの昇冪係数をdegree個並べたlist。",
    },
    ("fps/SparseFormalPowerSeries.py", None, "sparse_divide"): {
        "description": "分母の非零項だけを使い、形式的冪級数として除算する。分子は密でもよい。",
        "argumentDescriptions": {
            "denominator": "昇冪順の分母の係数列。定数項は法に対して逆元を持つ必要がある。",
            "degree": "返す係数の個数。省略時はlen(numerator)。",
            "mod": "係数を計算する法。整数を指定する。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "numerator/denominator mod x^degreeの昇冪係数をdegree個並べたlist。多項式除算の商・余りではない。",
    },
    ("fps/SparseFormalPowerSeries.py", None, "sparse_exponential"): {
        "description": "非零項の少ない入力から形式的冪級数の指数関数expを求める。入力の定数項は0とする。",
        "returnFormat": "list[int]", "returnDescription": "exp(series) mod x^degreeの昇冪係数をdegree個並べたlist。",
        "argumentDescriptions": {
            "degree": "返す係数の個数。省略時はlen(series)。",
            "mod": "法。1からdegree-1までがすべて逆元を持つことが必要。",
        },
    },
    ("fps/SparseFormalPowerSeries.py", None, "sparse_logarithm"): {
        "description": "非零項の少ない入力から形式的冪級数の対数logを求める。入力の定数項は1とする。",
        "returnFormat": "list[int]", "returnDescription": "log(series) mod x^degreeの昇冪係数をdegree個並べたlist。",
        "argumentDescriptions": {
            "degree": "返す係数の個数。省略時はlen(series)。",
            "mod": "法。1からdegree-1までがすべて逆元を持つことが必要。",
        },
    },
    ("polynomial/GeometricMultipointEvaluation.py", None, "multipoint_evaluation_geometric"): {
        "returnFormat": "list[int]", "returnDescription": "polynomial(initial*ratio^i)をi=0..count-1の順に並べたlist。",
    },
    ("combinatorial_series/DerangementNumbers.py", None, "derangement_numbers"): {
        "returnFormat": "list[int]", "returnDescription": "0からmax_indexまでの完全順列数を添字順に並べたlist。",
    },
    ("combinatorial_series/PowerSums.py", None, "power_sums"): {
        "returnFormat": "list[int]", "returnDescription": "result[k]=sum(value^k for value in values) mod modとなるlist。",
    },
    ("bitwise_convolution/SetFunction.py", "SubsetConvolution", "power_projection"): {
        "returnFormat": "list[int]", "returnDescription": "各冪に対する指定係数内積を冪の昇順に並べたlist。",
    },
    ("polynomial/MultipointEvaluation.py", "ProductTree", "evaluate"): {
        "returnFormat": "list[int]", "returnDescription": "登録したpointsと同じ順のpolynomial(points[i])。",
    },
    ("optimization/Matroid.py", "PartitionMatroid", "circuit"): {
        "returnFormat": "list[int]", "returnDescription": "elementを追加すると依存になるときの基本回路の要素番号。独立なら空list。",
    },
})


# Mathematical definitions and concrete return shapes for APIs whose short
# names are not descriptive enough on their own.  Keep these module-scoped:
# names such as get/query/prod are intentionally reused with different meaning.
API_DETAILS_BY_SYMBOL.update({
    ("algorithm/BitAlgorithms.py", None, "msb_index"): {
        "description": "1 である最上位ビットの位置を求める。",
        "argumentDescriptions": {"value": "正整数。0 以下なら ValueError。"},
        "returnFormat": "int",
        "returnDescription": "最下位ビットを第 0 ビットとした位置。`value.bit_length() - 1` に等しい。",
    },
    ("algorithm/BitAlgorithms.py", None, "lsb_index"): {
        "description": "1 である最下位ビットの位置を求める。",
        "argumentDescriptions": {"value": "正整数。0 以下なら ValueError。"},
        "returnFormat": "int",
        "returnDescription": "最下位ビットから連続する 0 の個数。",
    },
    ("bitwise_convolution/SetFunction.py", "SubsetConvolution", "multiply"): {
        "description": (
            r"集合をbit maskで表し、subset convolution "
            r"$c_S=\sum_{T\subseteq S}\mathrm{first}_T\mathrm{second}_{S\setminus T}$ を求める。"
        ),
        "returnFormat": "list[int]",
        "returnDescription": (
            r"入力と同じ長さの列 $c$。mask $S$ の要素は "
            r"$\sum_{T\subseteq S}\mathrm{first}[T]\mathrm{second}[S\setminus T]\bmod\mathrm{mod}$。"
        ),
    },
    ("bitwise_convolution/SetFunction.py", "SubsetConvolution", "transpose_multiply"): {
        "description": (
            r"subset convolutionの転置作用 "
            r"$c_S=\sum_{T\supseteq S}\mathrm{first}_T\mathrm{second}_{T\setminus S}$ を求める。"
        ),
        "returnFormat": "list[int]",
        "returnDescription": (
            r"入力と同じ長さの列 $c$。mask $S$ の要素は "
            r"$\sum_{T\supseteq S}\mathrm{first}[T]\mathrm{second}[T\setminus S]\bmod\mathrm{mod}$。"
        ),
    },
    ("fps/DualFormalPowerSeries.py", "DualFormalPowerSeries", "get"): {
        "description": "現在の係数列のcopyを取り出す。",
        "returnFormat": "list[int]",
        "returnDescription": r"$[x^i]f(x)$ をindex $i$ に格納した係数列。内部listとは共有しない。",
    },
    ("fps/MultivariateFPS.py", "MultivariateFormalPowerSeries", "get"): {
        "description": r"指定した指数tupleに対応する係数 $[x_0^{i_0}\cdots x_{d-1}^{i_{d-1}}]f$ を返す。",
        "argumentDescriptions": {"indices": "各変数の指数を順に指定する。2変数ではget(xの指数, yの指数)。"},
        "returnFormat": "int",
        "returnDescription": r"$\mathrm{mod}$ で正規化された指定monomialの係数。",
    },
    ("fps/MultivariateFPS.py", "MultivariateFormalPowerSeries", "power"): {
        "description": r"多変数形式的冪級数の整数冪 $f^{\mathrm{exponent}}$ を、保持している各変数の次数範囲で求める。",
        "argumentDescriptions": {"exponent": "整数の指数。負なら定数項が可逆であることが必要。0乗は定数1。正の指数なら定数項0も使える。"},
        "returnFormat": "MultivariateFormalPowerSeries",
        "returnDescription": r"$f^{\mathrm{exponent}}$ の打ち切られた係数を持つ新しいMultivariateFormalPowerSeries。",
    },
    ("fps/SparseFormalPowerSeries.py", None, "sparse_power"): {
        "description": r"疎な係数列で表した $f(x)^{\mathrm{exponent}}\bmod x^{\mathrm{degree}}$ を求める。",
        "argumentDescriptions": {
            "exponent": "整数の指数。負の場合は定数項が逆元を持つことが必要。",
            "degree": "返す係数の個数。省略時はlen(series)。0を指定すると指数によらず空listを返す。",
            "mod": "法。先頭の非零係数と、計算に使う次数1, 2, ...が逆元を持つことが必要。",
        },
        "returnFormat": "list[int]",
        "returnDescription": (
            r"長さdegreeの係数列result。$\mathrm{result}[i]=[x^i]f(x)^{\mathrm{exponent}}\bmod\mathrm{mod}$。"
        ),
    },
    ("polynomial/MultipointEvaluation.py", None, "multipoint_evaluation"): {
        "description": r"多項式 $f$ をすべての評価点 $\mathrm{points}_i$ で一括評価する。",
        "returnFormat": "list[int]",
        "returnDescription": r"pointsと同じ長さの列result。$\mathrm{result}[i]=f(\mathrm{points}[i])\bmod\mathrm{mod}$。",
    },
    ("polynomial/PowerEnumerate.py", None, "power_coefficient_enumerate"): {
        "description": (
            r"$n=\deg f$ として、$[x^n]f(x)^i g(x)$ を "
            r"$0\le i\le\mathrm{count}$ の順に一括計算する。gはmultiplier。"
        ),
        "returnFormat": "list[int]",
        "returnDescription": (
            r"長さcount+1の列result。$\mathrm{result}[i]=[x^n]f(x)^i g(x)\bmod\mathrm{mod}$。"
        ),
    },
    ("polynomial/PowerEnumerate.py", None, "power_inner_product_enumerate"): {
        "description": (
            r"各 $i=0,\ldots,\mathrm{count}$ について、係数列weightsとの内積 "
            r"$\sum_j \mathrm{weights}[j][x^j]f(x)^i$ を一括計算する。"
        ),
        "returnFormat": "list[int]",
        "returnDescription": (
            r"長さcount+1の列result。$\mathrm{result}[i]="
            r"\sum_j \mathrm{weights}[j][x^j]f(x)^i\bmod\mathrm{mod}$。"
        ),
    },
    ("polynomial/PolynomialGCD.py", None, "polynomial_gcd"): {
        "description": "2つの多項式のmonicな最大公約多項式を求める。",
        "argumentDescriptions": {
            "first": "定数項から昇冪順に並べた第1多項式の係数列。",
            "second": "定数項から昇冪順に並べた第2多項式の係数列。",
            "mod": "係数体の法。通常は素数を指定する。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "定数項から昇冪順に並べたmonicなGCDの係数列。両方が0多項式なら空list。",
    },
    ("polynomial/PolynomialGCD.py", None, "polynomial_extended_gcd"): {
        "description": r"$s\,\mathrm{first}+t\,\mathrm{second}=g$ を満たすmonicなGCD $g$ とBézout係数 $s,t$ を求める。",
        "argumentDescriptions": {
            "first": "定数項から昇冪順に並べた第1多項式の係数列。",
            "second": "定数項から昇冪順に並べた第2多項式の係数列。",
            "mod": "係数体の法。通常は素数を指定する。",
        },
        "returnFormat": "tuple[list[int], list[int], list[int]]",
        "returnDescription": "(g, s, t)。各要素は定数項から昇冪順の係数列。両入力が0多項式なら3つとも空list。",
        "returnParts": (
            {"name": "g", "format": "list[int]", "description": "monicな最大公約多項式の係数列。"},
            {"name": "s", "format": "list[int]", "description": "firstへ掛けるBézout係数多項式。"},
            {"name": "t", "format": "list[int]", "description": "secondへ掛けるBézout係数多項式。"},
        ),
    },
    ("polynomial/PolynomialResultant.py", None, "polynomial_resultant"): {
        "description": "2つの多項式のresultantをmod上で求める。共通因子を持つ場合は0。",
        "argumentDescriptions": {
            "first": "定数項から昇冪順に並べた第1多項式の係数列。",
            "second": "定数項から昇冪順に並べた第2多項式の係数列。",
            "mod": "係数体の法。通常は素数を指定する。",
        },
        "returnFormat": "int",
        "returnDescription": "modで正規化したresultant。",
    },
    ("segment_tree/SortableSegmentTree.py", "SortableSegmentTree", "query"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ のvaluesを、現在の並び順でopにより左から畳み込む。",
        "returnDescription": "指定区間のopによる畳み込み。空区間ならidentity。",
    },
    ("spatial_structure/LazyKDTree.py", "LazyKDTree", "query"): {
        "description": r"点 $(x,y)$ が半開矩形 $[\mathrm{left},\mathrm{right})\times[\mathrm{down},\mathrm{up})$ に入るweightsをcombineで集約する。",
        "returnDescription": "指定矩形に入る点のweightsをcombineした値。点がなければidentity。",
    },
    ("segment_tree/DynamicLazySegmentTree.py", "DynamicLazySegmentTree", "prod"): {
        "description": r"半開区間 $[\mathrm{query\_left},\mathrm{query\_right})$ をopで左から畳み込む。",
        "returnDescription": "指定区間のopによる畳み込み。空区間ならidentity。",
    },
    ("segment_tree/DynamicSegmentTree.py", "DynamicSegmentTree", "prod"): {
        "description": r"半開区間 $[\mathrm{query\_left},\mathrm{query\_right})$ をopで左から畳み込む。",
        "returnDescription": "指定区間のopによる畳み込み。空区間ならidentity。",
    },
    ("segment_tree/PersistentLazySegmentTree.py", "PersistentLazySegmentTree", "apply"): {
        "description": r"指定versionの半開区間 $[\mathrm{query\_left},\mathrm{query\_right})$ へactionを作用させ、新versionを追加する。",
        "returnFormat": "int",
        "returnDescription": "追加されたversionのID。元のversionは変更しない。",
    },
    ("segment_tree/PersistentLazySegmentTree.py", "PersistentLazySegmentTree", "prod"): {
        "description": r"指定versionの半開区間 $[\mathrm{query\_left},\mathrm{query\_right})$ をopで左から畳み込む。",
        "returnDescription": "指定version・区間のopによる畳み込み。空区間ならidentity。",
    },
    ("segment_tree/PersistentSegmentTree.py", "PersistentSegmentTree", "update_root"): {
        "description": "rootが表す木のindexの値をvalueへ置き換えた新しいrootを作る。",
        "returnFormat": "int",
        "returnDescription": "更新後の木を表す内部root ID。version一覧へは追加しない。",
    },
    ("segment_tree/PersistentSegmentTree.py", "PersistentSegmentTree", "set"): {
        "description": "指定versionのindexの値をvalueへ置き換え、新versionを追加する。",
        "returnFormat": "int",
        "returnDescription": "追加されたversionのID。元のversionは変更しない。",
    },
    ("segment_tree/PersistentSegmentTree.py", "PersistentSegmentTree", "add"): {
        "description": "指定versionのindexへop(value, current)を格納し、新versionを追加する。",
        "returnFormat": "int",
        "returnDescription": "追加されたversionのID。元のversionは変更しない。",
    },
    ("segment_tree/PersistentSegmentTree.py", "PersistentSegmentTree", "prod"): {
        "description": r"指定versionの半開区間 $[l,r)$ をopで左から畳み込む。",
        "returnDescription": "指定version・区間のopによる畳み込み。空区間ならe。",
    },
    ("segment_tree/RangeAddAssignRangeStats.py", "RangeAddAssignRangeStats", "range_sum"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ の要素和を返す。",
        "returnDescription": r"$\sum_{i=\mathrm{left}}^{\mathrm{right}-1}a_i$。",
    },
    ("segment_tree/RangeAffineRangeSum.py", "RangeAffineRangeSum", "range_sum"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ の要素和を返す。",
        "returnDescription": r"$\sum_{i=\mathrm{left}}^{\mathrm{right}-1}a_i$。mod指定時はその剰余。",
    },
    ("segment_tree/RangeLIS.py", "RangeLIS", "query"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ に含まれる部分列のLIS長を求める。",
        "returnFormat": "int",
        "returnDescription": "指定区間の狭義単調増加部分列の最大長。空区間なら0。",
    },
    ("segment_tree/RangeLinearAddRangeMin.py", "RangeLinearAddRangeMin", "add"): {
        "description": "半開区間の各位置iへslope*i+interceptを加える。iは元の列のindex。",
        "argumentDescriptions": {"left": "含める左端。", "right": "含めない右端。空区間も可。", "slope": "隣り合う位置の増分の差。", "intercept": "位置0での増分。"},
        "returnFormat": "None",
        "returnDescription": "値は返さない。指定区間を加算後の列へ更新する。",
    },
    ("segment_tree/RangeLinearAddRangeMin.py", "RangeLinearAddRangeMin", "query"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ の最小値を返す。",
        "argumentDescriptions": {"left": "含める左端。", "right": "含めない右端。空区間は IndexError。"},
        "returnFormat": "int",
        "returnDescription": r"$\min_{\mathrm{left}\le i<\mathrm{right}}a_i$。",
    },
    ("segment_tree/RangeLinearAddRangeMin.py", "RangeLinearAddRangeMin", "argmin"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ で最小値を取る最も左の位置を求める。",
        "argumentDescriptions": {"left": "含める左端。", "right": "含めない右端。空区間は IndexError。"},
        "returnFormat": "int",
        "returnDescription": "元の列の添字 i。a[i] が query(left, right) に等しい位置のうち最小の i を返す。",
    },
    ("segment_tree/SegmentTreeBeats.py", "SegmentTreeBeats", "range_sum"): {
        "description": r"半開区間 $[l,r)$ の要素和を返す。",
        "returnDescription": r"$\sum_{i=l}^{r-1}a_i$。",
    },
    ("segment_tree/SegmentTreeBeats.py", "SegmentTreeBeats", "get"): {
        "description": r"位置pの現在値 $a_p$ を返す。",
        "returnDescription": r"遅延更新を反映した $a_p$。",
    },
    ("range_query/StaticRMQ.py", "StaticRMQ", "query"): {
        "description": r"半開区間 $[l,r)$ の最小値を返す。",
        "returnDescription": r"$\min_{l\le i<r}\mathrm{values}[i]$。",
    },
    ("spatial_structure/DynamicLiChaoTree.py", "DynamicLiChaoTree", "query"): {
        "description": "追加済みの直線・線分をxで評価し、最小値または最大値を返す。",
        "returnFormat": "number",
        "returnDescription": r"minimize=Trueなら $\min_f f(x)$、Falseなら $\max_f f(x)$。",
    },
    ("spatial_structure/LiChaoTree.py", "LiChaoTree", "query"): {
        "description": "追加済みの直線・線分を登録座標xで評価し、最小値または最大値を返す。",
        "returnFormat": "number",
        "returnDescription": r"minimize=Trueなら $\min_f f(x)$、Falseなら $\max_f f(x)$。",
    },
    ("spatial_structure/DynamicPointAddRectangleSum.py", "DynamicPointAddRectangleSum", "query"): {
        "description": r"半開長方形 $[\mathrm{left},\mathrm{right})\times[\mathrm{bottom},\mathrm{top})$ の点重み和queryを登録する。",
        "returnFormat": "None",
        "returnDescription": "値は返さない。solveが登録順の各query結果を返す。",
    },
    ("spatial_structure/PointUpdateRangeTree2D.py", "PointUpdateRangeTree2D", "query"): {
        "description": r"半開長方形 $[\mathrm{left},\mathrm{right})\times[\mathrm{bottom},\mathrm{top})$ 内の点をopで畳み込む。",
        "returnDescription": "指定長方形にある点の値のopによる畳み込み。空ならidentity。",
    },
    ("spatial_structure/RectangleAddRectangleSum.py", "RectangleAddRectangleSum", "query"): {
        "description": r"半開長方形 $[\mathrm{left},\mathrm{right})\times[\mathrm{bottom},\mathrm{top})$ の重み総和queryを登録する。",
        "returnFormat": "None",
        "returnDescription": "値は返さない。solveが登録順の各query結果を返す。",
    },
    ("spatial_structure/StaticRectangleSum.py", "StaticRectangleSum", "query"): {
        "description": r"半開長方形 $[\mathrm{left},\mathrm{right})\times[\mathrm{bottom},\mathrm{top})$ の点重み和queryを登録する。",
        "returnFormat": "None",
        "returnDescription": "値は返さない。solveが登録順の各query結果を返す。",
    },
    ("string/DynamicRollingHash.py", "DynamicRollingHash", "get"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ のrolling hashを返す。",
        "returnFormat": "int | tuple[int, int]",
        "returnDescription": "指定substringのhash。double hashでは2成分のtuple。",
    },
    ("string/RollingHash.py", "RollingHash", "get"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ のrolling hashを返す。",
        "returnFormat": "int | tuple[int, int]",
        "returnDescription": "指定substringのhash。double hashでは2成分のtuple。",
    },
    ("string/RollingHash2D.py", "RollingHash2D", "get"): {
        "description": r"半開長方形 $[\mathrm{upper},\mathrm{lower})\times[\mathrm{left},\mathrm{right})$ の2次元hashを返す。",
        "returnFormat": "int | tuple[int, int]",
        "returnDescription": "指定領域のhash。double hashでは2成分のtuple。",
    },
    ("linear_algebra/F2Matrix.py", "F2Matrix", "get"): {
        "description": r"$\mathbb F_2$ 行列の(row, column)成分を返す。",
        "returnFormat": "int",
        "returnDescription": "指定成分の0または1。",
    },
    ("linear_algebra/F2Matrix.py", "F2Matrix", "power"): {
        "description": r"$\mathbb F_2$ 上の正方行列の整数冪 $A^{\mathrm{exponent}}$ を求める。",
        "returnFormat": "F2Matrix",
        "returnDescription": r"$A^{\mathrm{exponent}}$ を表す新しいF2Matrix。指数0なら単位行列。",
    },
    ("linear_algebra/Matrix.py", None, "matrix_power"): {
        "description": r"正方行列の整数冪 $A^{\mathrm{exponent}}$ をbinary exponentiationで求める。",
        "returnFormat": "list[list[int]]",
        "returnDescription": r"$A^{\mathrm{exponent}}\bmod\mathrm{mod}$ の各行を格納した2次元list。",
    },
    ("algebra/Affine.py", "Affine", "__call__"): {
        "description": r"保持しているaffine変換 $f(x)=ax+b$ をvalueへ適用する。",
        "returnDescription": r"$a\cdot\mathrm{value}+b$。",
    },
    ("string/LongestCommonSubsequence.py", None, "restore_lcs"): {
        "description": "firstとsecondの最長共通部分列を1つ復元する。",
        "returnFormat": "list[object] | str",
        "returnDescription": "両入力の部分列で、長さが最大のものを1つ。文字列入力ならstr、それ以外はlist。",
    },
})


for _module, _owner in (
    ("graph_connectivity/StronglyConnectedComponents.py", "SCC"),
    ("union_find/DynamicUnionFind.py", "DynamicUnionFind"),
    ("union_find/PartialPersistentUnionFind.py", "PartialPersistentUnionFind"),
    ("union_find/PersistentUnionFind.py", "PersistentUnionFind"),
    ("union_find/RangeParallelUnionFind.py", "RangeParallelUnionFind"),
    ("union_find/RollbackUnionFind.py", "RollbackUnionFind"),
    ("union_find/UnionFind.py", "UnionFind"),
    ("union_find/WeightedUnionFind.py", "WeightedUnionFind"),
):
    API_DETAILS_BY_SYMBOL[(_module, _owner, "same")] = {
        "description": "2要素が指定時点で同じ連結成分に属するか判定する。",
        "returnFormat": "bool",
        "returnDescription": "同じ連結成分ならTrue、異なればFalse。",
    }


for _module, _owner in (
    ("string/DynamicRollingHash.py", "DynamicRollingHash"),
    ("string/RollingHash.py", "RollingHash"),
):
    API_DETAILS_BY_SYMBOL[(_module, _owner, "same")] = {
        "description": "指定した2つの半開区間の文字列が等しいかhashで判定する。",
        "returnFormat": "bool",
        "returnDescription": "2つのsubstringが等しければTrue、異なればFalse。",
    }


API_DETAILS_BY_SYMBOL[("string/RollingHash2D.py", "RollingHash2D", "same")] = {
    "description": "指定した2つの長方形領域が同じ内容か2次元hashで判定する。",
    "returnFormat": "bool",
    "returnDescription": "2つの領域が等しければTrue、異なればFalse。",
}


_FPS998_SERIES_ARGUMENT = (
    r"昇べき順の係数列。`series[i]`は $x^i$ の係数で、各係数は998244353で扱う。"
)
_FPS998_DEGREE_ARGUMENT = (
    r"返す係数数。結果は $x^{\mathrm{degree}}$ で打ち切る。省略時は入力列の長さ。"
)


API_DETAILS_BY_SYMBOL.update({
    ("convolution/NTT998.py", None, "ntt"): {
        "argumentDescriptions": {
            "values": "長さが2の冪である係数list。呼び出し後は周波数表現へ書き換わる。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "周波数表現へ破壊的に書き換えた、入力と同じlist object。",
    },
    ("convolution/NTT998.py", None, "intt"): {
        "argumentDescriptions": {
            "values": "nttで得た長さ2の冪の周波数list。呼び出し後は係数表現へ戻る。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "逆変換と長さの逆数による正規化を適用した、入力と同じlist object。",
    },
    ("convolution/NTT998.py", None, "multiply"): {
        "argumentDescriptions": {
            "first": "第1の昇べき順係数列。",
            "second": "第2の昇べき順係数列。",
        },
        "returnFormat": "list[int]",
        "returnDescription": (
            r"空でない入力には長さ $\lvert\mathrm{first}\rvert+\lvert\mathrm{second}\rvert-1$ の列 $c$。"
            r"$c[k]=\sum_{i+j=k}\mathrm{first}[i]\mathrm{second}[j]\bmod 998244353$。"
            "どちらかが空なら空list。"
        ),
    },
    ("convolution/NTT998.py", None, "square"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": (
            r"空でなければ長さ $2\lvert\mathrm{series}\rvert-1$ の $\mathrm{series}(x)^2$ の係数列。"
            "入力が空なら空list。"
        ),
    },
    ("fps998/FPS.py", None, "shrink"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": "各係数を998244353で正規化し、最高次側の0を除いた新しい係数list。",
    },
    ("fps998/FPS.py", None, "fps_add"): {
        "argumentDescriptions": {"first": "第1の昇べき順係数列。", "second": "第2の昇べき順係数列。"},
        "returnFormat": "list[int]",
        "returnDescription": r"長い入力と同じ長さの列 $c$。$c[i]=\mathrm{first}[i]+\mathrm{second}[i]\bmod 998244353$。範囲外の係数は0。",
    },
    ("fps998/FPS.py", None, "fps_sub"): {
        "argumentDescriptions": {"first": "被減数の昇べき順係数列。", "second": "減数の昇べき順係数列。"},
        "returnFormat": "list[int]",
        "returnDescription": r"長い入力と同じ長さの列 $c$。$c[i]=\mathrm{first}[i]-\mathrm{second}[i]\bmod 998244353$。範囲外の係数は0。",
    },
    ("fps998/FPS.py", None, "fps_neg"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": r"入力と同じ長さの列 $c$。$c[i]=-\mathrm{series}[i]\bmod 998244353$。",
    },
    ("fps998/FPS.py", None, "fps_diff"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": r"長さ $\max(0,\lvert\mathrm{series}\rvert-1)$ の形式微分。`result[i-1]=i*series[i] mod 998244353`。",
    },
    ("fps998/FPS.py", None, "fps_integral"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": r"定数項0、長さ $\lvert\mathrm{series}\rvert+1$ の形式積分。`result[i+1]=series[i]/(i+1)`。",
    },
    ("fps998/FPS.py", None, "fps_eval"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT, "value": "代入する有限体の値。"},
        "returnFormat": "int",
        "returnDescription": r"$\sum_i\mathrm{series}[i]\mathrm{value}^i\bmod 998244353$。",
    },
    ("fps998/FPS.py", None, "fps_inv"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT, "degree": _FPS998_DEGREE_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": r"長さdegreeの係数列result。$\mathrm{series}(x)\mathrm{result}(x)\equiv1\pmod{x^{\mathrm{degree}}}$。",
    },
    ("fps998/FPS.py", None, "fps_log"): {
        "argumentDescriptions": {"series": "定数項が1である昇べき順係数列。", "degree": _FPS998_DEGREE_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": r"長さdegreeの $\log(\mathrm{series}(x))\bmod x^{\mathrm{degree}}$ の係数列。",
    },
    ("fps998/FPS.py", None, "fps_exp"): {
        "argumentDescriptions": {"series": "定数項が0である昇べき順係数列。", "degree": _FPS998_DEGREE_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": r"長さdegreeの $\exp(\mathrm{series}(x))\bmod x^{\mathrm{degree}}$ の係数列。",
    },
    ("fps998/FPS.py", None, "fps_pow"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT, "exponent": "整数の指数。負の場合は定数項が非0である必要がある。", "degree": _FPS998_DEGREE_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": r"長さdegreeの $\mathrm{series}(x)^{\mathrm{exponent}}\bmod x^{\mathrm{degree}}$ の係数列。",
    },
    ("fps998/FPS.py", None, "fps_sqrt"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT, "degree": _FPS998_DEGREE_ARGUMENT},
        "returnFormat": "list[int] | None",
        "returnDescription": r"存在すれば長さdegreeの係数列resultで、$\mathrm{result}(x)^2\equiv\mathrm{series}(x)\pmod{x^{\mathrm{degree}}}$。存在しなければNone。",
    },
    ("fps998/FPS.py", None, "fps_div"): {
        "description": r"998244353上で形式的冪級数の商 $numerator(x)/denominator(x)$ を $x^{degree}$ で打ち切って返す。",
        "argumentDescriptions": {
            "numerator": "分子の昇べき順係数列。",
            "denominator": "定数項が非0である分母の昇べき順係数列。",
            "degree": "返す係数数。省略時はnumeratorの長さ。",
        },
        "returnFormat": "list[int]",
        "returnDescription": r"長さdegreeの $numerator(x)/denominator(x)\bmod x^{degree}$ の昇べき順係数列。",
    },
    ("polynomial/PolynomialDivision.py", None, "poly_div"): {
        "description": "昇べき順係数列で表した2多項式を割り、商を返す。",
        "argumentDescriptions": {"dividend": "被除多項式の昇べき順係数列。", "divisor": "0でない除多項式の昇べき順係数列。", "mod": "係数の法。"},
        "returnFormat": "list[number]",
        "returnDescription": "多項式除算の商を、最高次側の0を除いた昇べき順係数列で返す。",
    },
    ("polynomial/PolynomialDivision.py", None, "poly_divmod"): {
        "description": "昇べき順係数列で表した2多項式を割り、商と余りを返す。",
        "argumentDescriptions": {"dividend": "被除数の昇べき順係数列。", "divisor": "0でない除数の昇べき順係数列。", "mod": "係数の法。"},
        "returnFormat": "(quotient, remainder)",
        "returnDescription": "多項式除算の商と余り。余りの次数は除数より小さく、どちらも昇べき順係数list。",
        "returnParts": (
            {"name": "quotient", "format": "list[int]", "description": "商の昇べき順係数列。"},
            {"name": "remainder", "format": "list[int]", "description": "除数より次数が小さい余りの昇べき順係数列。"},
        ),
    },
    ("polynomial/PolynomialDivision.py", None, "poly_mod"): {
        "description": "昇べき順係数列で表した2多項式を割り、余りだけを返す。",
        "argumentDescriptions": {"dividend": "被除数の昇べき順係数列。", "divisor": "0でない除数の昇べき順係数列。", "mod": "係数の法。"},
        "returnFormat": "list[number]",
        "returnDescription": "多項式除算の余りを最高次側の0を除いた昇べき順で格納したlist。",
    },
    ("polynomial/PolynomialDivision998.py", None, "poly_div"): {
        "description": "998244353上で2多項式を割り、商を返す。",
        "argumentDescriptions": {"dividend": "被除多項式の昇べき順係数列。", "divisor": "0でない除多項式の昇べき順係数列。"},
        "returnFormat": "list[int]",
        "returnDescription": "998244353上の多項式除算の商を、最高次側の0を除いた昇べき順係数列で返す。",
    },
    ("polynomial/PolynomialDivision998.py", None, "poly_divmod"): {
        "description": "998244353上で2多項式を割り、商と余りを返す。",
        "argumentDescriptions": {"dividend": "被除多項式の昇べき順係数列。", "divisor": "0でない除多項式の昇べき順係数列。"},
        "returnFormat": "(quotient, remainder)",
        "returnDescription": "998244353上の多項式除算の商と余り。余りの次数は除数より小さい。",
        "returnParts": (
            {"name": "quotient", "format": "list[int]", "description": "商の昇べき順係数列。"},
            {"name": "remainder", "format": "list[int]", "description": "除数より次数が小さい余りの昇べき順係数列。"},
        ),
    },
    ("polynomial/PolynomialDivision998.py", None, "poly_mod"): {
        "description": "998244353上で2多項式を割り、余りだけを返す。",
        "argumentDescriptions": {"dividend": "被除多項式の昇べき順係数列。", "divisor": "0でない除多項式の昇べき順係数列。"},
        "returnFormat": "list[int]",
        "returnDescription": "998244353上の多項式除算の余りを、最高次側の0を除いた昇べき順係数列で返す。",
    },
    ("fps998/FPS.py", None, "taylor_shift"): {
        "argumentDescriptions": {"series": _FPS998_SERIES_ARGUMENT, "shift": "変数へ加える有限体の値。"},
        "returnFormat": "list[int]",
        "returnDescription": r"入力と同じ長さの $\mathrm{series}(x+\mathrm{shift})$ の昇べき順係数列。",
    },
    ("fps998/FPS.py", None, "fps_product"): {
        "argumentDescriptions": {"polynomials": "昇べき順係数listを並べたiterable。"},
        "returnFormat": "list[int]",
        "returnDescription": "全入力多項式の積。入力が0本なら[1]、空多項式を含めば空list。",
    },
    ("fps998/Composition.py", None, "fps_compose"): {
        "argumentDescriptions": {"outer": r"外側の多項式 $f$ の係数列。先頭degree個を使う。", "inner": r"内側の多項式 $g$ の係数列。定数項が非0でも使える。", "degree": "返す係数数。省略時はmax(len(outer), len(inner))。"},
        "returnFormat": "list[int]",
        "returnDescription": r"長さdegreeの $f(g(x))\bmod x^{\mathrm{degree}}$ の係数列。",
    },
    ("fps998/Composition.py", None, "fps_compositional_inv"): {
        "argumentDescriptions": {"series": "定数項0、1次係数が非0であるFPSの係数列。", "degree": _FPS998_DEGREE_ARGUMENT},
        "returnFormat": "list[int]",
        "returnDescription": r"長さdegreeの係数列 $g$。$\mathrm{series}(g(x))\equiv x\pmod{x^{\mathrm{degree}}}$。",
    },
    ("fps998/PowerProjection.py", None, "power_projection"): {
        "argumentDescriptions": {"polynomial": r"多項式 $f$ の昇べき順係数列。", "weights": r"係数ごとの重み列 $w$。", "count": r"求める冪の個数。$0\le i<\mathrm{count}$を返す。"},
        "returnFormat": "list[int]",
        "returnDescription": r"長さcountの列result。$\mathrm{result}[i]=\sum_j\mathrm{weights}[j][x^j]f(x)^i\bmod998244353$。",
    },
    ("fps998/PowerProjection.py", None, "power_coefficient"): {
        "argumentDescriptions": {"polynomial": r"多項式 $f$ の昇べき順係数列。", "multiplier": r"掛け合わせる多項式 $g$。省略時は1。", "count": r"求める冪の個数。省略時は$\deg f+1$。"},
        "returnFormat": "list[int]",
        "returnDescription": r"$n=\deg f$として、長さcountの列result。$\mathrm{result}[i]=[x^n]f(x)^i g(x)\bmod998244353$。",
    },
    ("fps998/LinearRecurrence.py", None, "berlekamp_massey"): {
        "argumentDescriptions": {"sequence": "先頭から順に並べた観測値。998244353上で扱う。"},
        "returnFormat": "list[int]",
        "returnDescription": r"観測列を生成する最短の係数列c。長さDとして、$a_n=\sum_{j=0}^{D-1}c[j]a_{n-1-j}$。空列または全項0なら空list。未知の将来の項まで一致する保証ではない。",
    },
    ("fps998/LinearRecurrence.py", None, "nth_term"): {
        "argumentDescriptions": {"index": "求める0以上の添字。", "sequence": "先頭から順に並べた観測値。漸化式の推定に使う。"},
        "returnFormat": "int",
        "returnDescription": "観測列内ならその項、範囲外なら推定した最短線形漸化式で延長したindex番目の項。998244353で割った余り。空列は0。",
    },
    ("fps998/LinearRecurrence.py", None, "bostan_mori"): {
        "argumentDescriptions": {"index": "求める0以上の係数番号。", "numerator": r"分子 $P(x)$ の昇べき順係数列。", "denominator": r"定数項が非0の分母 $Q(x)$ の昇べき順係数列。"},
        "returnFormat": "int",
        "returnDescription": r"$[x^{\mathrm{index}}]P(x)/Q(x)\bmod998244353$。",
    },
    ("fps998/LinearRecurrence.py", None, "linear_recurrence_nth"): {
        "argumentDescriptions": {"initial": "漸化式の次数以上の初期値。", "coefficients": r"$a_n=\sum_i\mathrm{coefficients}[i]a_{n-1-i}$の係数。", "index": "求める0以上の添字。"},
        "returnFormat": "int",
        "returnDescription": "指定した線形漸化式で定まるindex番目の値を998244353で割った余り。",
    },
    ("fps998/LinearRecurrence.py", None, "linear_recurrence_slice"): {
        "description": "指定した添字から連続するcount項を、途中の全項を生成せず一括で求める。",
        "argumentDescriptions": {
            "initial": "先頭D項。coefficientsと同じ長さの係数列。",
            "coefficients": r"長さDの列。$n\ge D$で$a_n=\sum_{j=0}^{D-1}\mathrm{coefficients}[j]a_{n-1-j}$。末尾が0でもよい。",
            "start": "取得する先頭の添字。0以上。",
            "count": "取得する項数。0なら空listを返す。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さcountのlist。result[i]はa[start+i]を998244353で割った余り。両入力が空なら全項0として扱う。入力は変更しない。",
    },
    ("fps998/SubsetSum.py", None, "subset_sum"): {
        "argumentDescriptions": {"counts": "counts[w]が重さwの品物の種類数を表すlist。各種類は0個または1個選ぶ。"},
        "returnFormat": "list[int]",
        "returnDescription": r"countsと同じ長さの列result。$\mathrm{result}[s]=[x^s]\prod_{w\ge1}(1+x^w)^{\mathrm{counts}[w]}$。",
    },
    ("fps998/SubsetSum.py", None, "multiset_sum"): {
        "argumentDescriptions": {"counts": "counts[w]が重さwの種類数を表すlist。各種類は0個以上選べる。"},
        "returnFormat": "list[int]",
        "returnDescription": r"countsと同じ長さの列result。$\mathrm{result}[s]=[x^s]\prod_{w\ge1}(1-x^w)^{-\mathrm{counts}[w]}$。",
    },
    ("fps998/NTT2D.py", None, "ntt2d"): {
        "argumentDescriptions": {"values": r"各辺長が2の冪の長方形係数行列。`values[i][j]`は$x^iy^j$の係数。"},
        "returnFormat": "list[list[int]]",
        "returnDescription": "2次元周波数表現へ破壊的に書き換えた、入力と同じ2次元list object。",
    },
    ("fps998/NTT2D.py", None, "intt2d"): {
        "argumentDescriptions": {"values": "ntt2dで得た長方形の2次元周波数list。"},
        "returnFormat": "list[list[int]]",
        "returnDescription": "逆変換と正規化を適用した、入力と同じ2次元list object。",
    },
    ("fps998/NTT2D.py", None, "multiply2d"): {
        "argumentDescriptions": {"first": "第1の長方形係数行列。", "second": "第2の長方形係数行列。"},
        "returnFormat": "list[list[int]]",
        "returnDescription": r"大きさ$(R_1+R_2-1)\times(C_1+C_2-1)$の係数行列。`result[i][j]`は$x^iy^j$の係数。",
    },
})


API_DETAILS_BY_SYMBOL.update({
    ("algorithm/PermutationGroup.py", None, "permutation_group_order"): {
        "description": "与えた置換とその逆置換を任意の回数合成して得られる置換を、重複を除いて数える。",
        "argumentDescriptions": {
            "n": "置換の長さ。1 以上。",
            "permutations": "生成元の列。各 p は 0 から n-1 の順列で、点 i を p[i] に移す。外側は一度しか読めないイテレータでもよい。",
        },
        "returnFormat": "int",
        "returnDescription": "恒等置換を含む群の位数。剰余を取らず整数で返す。生成元が空なら 1。",
    },
    ("algorithm/PermutationGroup.py", None, "simplify_permutation_subgroup"): {
        "description": "同じ群を生成する代表元を求める。生成元の個数が最小とは限らない。",
        "argumentDescriptions": {
            "n": "置換の次数。1 以上。",
            "permutations": "生成元の列。各置換 p は点 i を p[i] に移す長さ n の順列。空でもよい。入力は1回だけ走査する。",
            "force_size_n": "True なら代表元の長さは n。False なら第 i 行では末尾の固定点を省き、長さ i+1 とする。",
        },
        "returnFormat": "list[list[list[int]]]",
        "returnDescription": (
            "長さ n の表 `levels`。`levels[0]` は空。第 i 行には i より大きい点をすべて固定する元のうち、"
            "移り先 `p[i]` ごとに代表元 p が 1 つ入る。行内の順序は不定。"
        ),
    },
    ("algorithm/Search.py", None, "kth_element"): {
        "description": "入力を並べ替えず、重複を別々に数えて小さい順に一つ選ぶ。",
        "argumentDescriptions": {
            "values": "大小を比較できる要素の列。イテレータは最後まで読み取る。",
            "index": "昇順の位置。0 が最小、N−1 が最大。",
        },
        "returnFormat": "object",
        "returnDescription": "sorted(values)[index] と同じ値。空列や負の位置、要素数以上の位置は IndexError。",
    },
    ("algorithm/SequenceAlgorithms.py", None, "merge_intervals"): {
        "description": (
            r"半開区間 $[\mathrm{left},\mathrm{right})$ を左端順にまとめ、"
            "互いに重ならない半開区間列を返す。"
        ),
        "argumentDescriptions": {
            "intervals": (
                r"各要素の2値が半開区間 $[\mathrm{left},\mathrm{right})$ を表すiterable。"
            ),
            "merge_adjacent": (
                r"Trueなら $[a,b)$ と $[b,c)$ のように端が接する区間も $[a,c)$ へ結合する。"
                "Falseなら重なる区間だけを結合する。"
            ),
        },
        "returnFormat": "list[tuple[number, number]]",
        "returnDescription": (
            r"左端順に並んだ半開区間 $[\mathrm{left},\mathrm{right})$ の列。"
            "各要素は左端と右端の2値を格納するtupleで、区間の意味は半開。"
        ),
    },
    ("convolution/MiddleProduct.py", None, "middle_product"): {
        "description": (
            r"長い列first上でsecondを1要素ずつずらし、"
            r"$c_i=\sum_{j=0}^{m-1}\mathrm{second}_j\mathrm{first}_{i+j}$ を高速に求める。"
        ),
        "argumentDescriptions": {
            "first": "走査される長さnの列。nはsecondの長さm以上。",
            "second": "firstとの内積に使う、空でない長さmの列。",
            "mod": "各内積を計算する法。",
        },
        "returnFormat": "list[int]",
        "returnDescription": (
            r"長さ $n-m+1$ の列 $c$。$c[i]=\sum_{j=0}^{m-1}"
            r"\mathrm{second}[j]\mathrm{first}[i+j]\bmod\mathrm{mod}$。"
        ),
    },
    ("segment_tree/MaxInterval.py", None, "merge_max_interval"): {
        "description": "firstの直後にsecondを連結し、空でない部分配列の和の最大・最小値などを集約する。",
        "argumentDescriptions": {"first": "左側のMaxInterval。", "second": "右側のMaxInterval。順序は入れ替えない。"},
        "returnFormat": "MaxInterval",
        "returnDescription": "連結後のlength・sum・maximum・minimumと左右のprefix/suffix和。どちらかが空なら他方のobjectをそのまま返す。入力objectは変更しない。",
    },
    ("segment_tree/MaxInterval.py", None, "max_interval_segment_tree"): {
        "description": "一点代入と区間内の最大・最小部分配列和を処理する木を構築する。",
        "argumentDescriptions": {"values": "足し算・大小比較のできる数値列。負数を含めてよい。変更しない。"},
        "returnFormat": "SegTree",
        "returnDescription": "prod(l, r)とall_prod()がMaxIntervalを返す木。set(i, MaxInterval.single(x))で位置iを数値xへ置き換える。集約結果のmaximum・minimumは和であり、区間の端点ではない。",
    },
    ("segment_tree/MaxInterval.py", "MaxInterval", "single"): {
        "description": "数値valueの1要素だけを表す集約値を作る。",
        "argumentDescriptions": {"value": "その1要素の値。負数を含めてよい。"},
        "returnFormat": "MaxInterval",
        "returnDescription": "lengthが1、sumと最大・最小の各和がすべてvalueの新しいobject。SegTree.setへ渡せる。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "add"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ に含まれる整数をすべて追加する。",
        "argumentDescriptions": {
            "left": "追加する半開区間の左端。この値を含む。",
            "right": "追加する半開区間の右端。この値を含まない。",
        },
        "returnFormat": "int",
        "returnDescription": "今回の操作で集合へ新しく加わった整数の個数。空区間なら0。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "discard"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ に含まれる整数をすべて削除する。",
        "argumentDescriptions": {
            "left": "削除する半開区間の左端。この値を含む。",
            "right": "削除する半開区間の右端。この値を含まない。",
        },
        "returnFormat": "int",
        "returnDescription": "今回の操作で集合から実際に削除された整数の個数。空区間なら0。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "compact"): {
        "description": "大量の結合や削除で余った木の配列を詰め、右端の辞書を作り直す。",
        "returnFormat": "None",
        "returnDescription": "値は返さない。保持区間と整数の個数は変わらず、引き続き更新できる。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "count"): {
        "description": "半開区間 `[left, right)` に含まれる登録済みの整数を数える。3 本以上の区間にまたがるときだけ、kth と共通の集計が必要になる。",
        "argumentDescriptions": {"left": "含める左端。", "right": "含めない右端。"},
        "returnFormat": "int",
        "returnDescription": "条件を満たす整数の個数。区間の本数ではなく、同じ整数は 1 回だけ数える。`left >= right` なら 0。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "kth"): {
        "description": "集合全体を昇順に並べたときの指定位置の整数を求める。",
        "argumentDescriptions": {"index": "0 が最小値。`0 <= index < covered_length` の範囲外なら `IndexError`。"},
        "returnFormat": "int",
        "returnDescription": "登録済みの整数を昇順に並べた列の `index` 番目。`kth(0)` は最小値、`kth(covered_length - 1)` は最大値。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "covers"): {
        "description": "半開区間 [left, right) の整数がすべて登録済みか調べる。",
        "argumentDescriptions": {"left": "含める左端。", "right": "含めない右端。"},
        "returnFormat": "bool",
        "returnDescription": "未登録の整数がなければTrue。left >= right の空区間もTrue。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "intersects"): {
        "description": "半開区間 [left, right) に登録済みの整数があるか調べる。",
        "argumentDescriptions": {"left": "含める左端。", "right": "含めない右端。"},
        "returnFormat": "bool",
        "returnDescription": "1個でもあればTrue。端が接するだけの場合と空区間はFalse。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "next"): {
        "description": "value以上で最小の登録済み整数を探す。",
        "argumentDescriptions": {"value": "探索を始める整数。自身を含む。"},
        "returnFormat": "int | None",
        "returnDescription": "valueが登録済みならその値。未登録なら次の区間の左端。該当しなければNone。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "prev"): {
        "description": "value以下で最大の登録済み整数を探す。",
        "argumentDescriptions": {"value": "探索を始める整数。自身を含む。"},
        "returnFormat": "int | None",
        "returnDescription": "valueが登録済みならその値。未登録なら直前の区間の右端から1を引いた値。該当しなければNone。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "__str__"): {
        "description": "保持中の半開区間を左端の昇順に表示する。",
        "returnFormat": "str",
        "returnDescription": "intervals()と同じ端点の組を並べた文字列。空なら[]。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "__repr__"): {
        "description": "半開区間の一覧に型名を付けて表示する。",
        "returnFormat": "str",
        "returnDescription": "RangeSet([...])の形式。各組は左端と、含めない右端。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "contains"): {
        "description": "整数valueが現在の集合に含まれるか判定する。",
        "argumentDescriptions": {"value": "包含を調べる整数。"},
        "returnFormat": "bool",
        "returnDescription": "valueが保持中の半開区間のどれかに含まれればTrue。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "mex"): {
        "description": "value以上で、現在の集合に含まれない最小の整数を返す。",
        "argumentDescriptions": {"value": "探索を始める整数。"},
        "returnFormat": "int",
        "returnDescription": "value以上で保持中のどの半開区間にも含まれない最小の整数。",
    },
    ("ordered_set/RangeSet.py", "RangeSet", "intervals"): {
        "description": "現在の整数集合を表す、互いに交わらない半開区間を左端順に列挙する。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": (
            r"各2値が半開区間 $[\mathrm{left},\mathrm{right})$ を表す列。"
            "tupleは端点を格納する形式であり、数学的な開区間を意味しない。"
        ),
    },
    ("ordered_set/RangeSet.py", "RangeSet", "__len__"): {
        "description": "現在保持している、互いに交わらない半開区間の本数を返す。",
        "returnFormat": "int",
        "returnDescription": (
            "保持区間数。集合に含まれる整数の個数ではない。"
            "整数の個数はcovered_lengthで取得する。"
        ),
    },
})


CLASS_DETAILS_BY_SYMBOL = {
    ("combinatorics/BinomialQueries.py", "BinomialPrefix"): {
        "description": "直前の累積和を使い、n や m を少しずつ変えながら答える。",
        "argumentDescriptions": {"combination": "奇素数を法とする `Comb`。移動先に合わせて階乗表を拡張する。"},
        "constructorCreates": "初期位置は (0, 0)、累積和は 1。move(n, m) で位置と和を更新し、get() で直近の和を読める。",
    },
    ("fenwick_tree/BIT.py", "BIT"): {
        "argumentDescriptions": {"n": "ゼロ列の長さ。または初期値の列を直接渡す。"},
        "description": "配列の値を一つずつ更新しながら区間和を求める。",
        "constructorCreates": "長さ n のゼロ列、または指定した初期値の列を保持する。全要素が非負なら累積和の境界も探索できる。",
    },
    ("combinatorics/Combination.py", "Comb"): {
        "argumentDescriptions": {"lim": "前計算する階乗の最大添字。0以上mod未満。"},
        "constructorCreates": "limまでの階乗表facと逆階乗表finvを保持する。C・P・H・M・F・Fi・inv・catalanを使える。",
    },
    ("tree/LCA.py", "LCA"): {
        "description": "木や森で祖先・部分木・経路の共通部分を調べる。",
        "argumentDescriptions": {"edge": "木または森の隣接リスト。重み付きでも距離は辺数で数える。", "root": "最初の木の根。残りの成分では最小番号の頂点が根になる。"},
        "constructorCreates": "tree(u, v) で最小共通祖先、tree.dis(u, v) で距離、tree.subtree(v) で部分木の区間を取得できる。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap"): {
        "description": "途中への挿入・削除と区間反転ができる列。現在の並び順での区間積と、区間全体への更新も扱う。",
        "constructorCreates": "valuesをコピーし、insert・pop・reverse_rangeで並びを変え、prodで区間積を求められる列を作る。mappingとcompositionを与えるとapplyも使える。",
        "argumentDescriptions": {
            "values": "初期要素のiterable。空なら空の列。",
            "op": "結合的な演算op(left, right)。列の左から右の順に集約する。",
            "identity": "opの単位元。空区間のprodもこの値を返す。",
            "mapping": "mapping(action, aggregate, size)。size個の要素への作用後の集約値を返す。opと整合する一様な作用に限る。",
            "composition": "composition(new, old)。oldの後にnewを適用する合成作用を返す。",
            "commutative": "opが可換な場合だけTrueにできる。逆順の集約計算を省く。文字列連結や行列積ではFalseのまま使う。",
        },
    },
    ("segment_tree/SortableSegmentTree.py", "SortableSegmentTree"): {
        "description": (
            "列の部分区間をkeyの昇順・降順へ並べ替えながら、現在の並び順に沿った"
            "区間モノイド積を求める。点更新ではkeyとvalueを同時に置き換える。"
        ),
        "constructorCreates": (
            "keysとvaluesの対応を保った列を作る。updateで1要素を置き換え、"
            "sortで半開区間を並べ替え、queryでその区間のvaluesをopにより集約できる。"
        ),
    },
    ("spatial_structure/LazyKDTree.py", "LazyKDTree"): {
        "description": (
            "固定された二次元点集合に重みを持たせ、半開矩形への遅延作用と"
            "半開矩形内の重みの集約を処理する平衡KD-tree。"
        ),
        "constructorCreates": (
            "各点(xs[i], ys[i])にweights[i]を対応させた木を作る。updateで矩形内へ"
            "作用し、setで1点の重みを置き換え、queryで矩形内をcombineできる。"
        ),
    },
    ("segment_tree/MaxInterval.py", "MaxInterval"): {
        "description": "1区間の長さ・総和・空でない部分配列の和の最大値と最小値を保持する集約値。",
        "argumentDescriptions": {"value": "区間内で繰り返す数値。", "length": "繰り返す個数。非負整数。0ならvalueによらず空区間。"},
        "constructorCreates": "同じvalueをlength個並べた区間を、配列を作らず保持する。sum・maximum・minimumを読み、merge_max_intervalで他の区間と連結できる。length=0ではすべての和が0。",
    },
    ("ordered_set/RangeSet.py", "RangeSet"): {
        "description": (
            r"整数集合を、互いに交わらない半開区間 $[\mathrm{left},\mathrm{right})$ "
            "の列へまとめて保持する。長い連続区間を1整数ずつ保存せずに扱える。"
        ),
        "argumentDescriptions": {
            "intervals": "半開区間 `[left, right)` の両端を整数の組で渡す。順不同・重複可。省略すると空集合。左端が右端以上なら無視する。",
        },
        "constructorCreates": (
            "指定した区間の和集合を作る。add・discard で更新し、count で区間内の個数、"
            "kth で指定順位の整数、mex で最初の空き番号を求める。"
        ),
    },
    ("tree/AuxiliaryTree.py", "AuxiliaryTree"): {
        "description": (
            "元の木から、指定した頂点とそれらを結ぶために必要なLCAだけを"
            "抜き出した圧縮木（virtual tree）を構築する。"
        ),
        "constructorCreates": (
            "同じ木に対して、任意の頂点集合から圧縮木を繰り返し構築できる"
            "状態を作る。"
        ),
    },
    ("tree/CentroidDecomposition.py", "CentroidDistanceFenwick"): {
        "description": (
            "静的な重みなし木の各頂点に値を持たせ、点更新と、指定頂点から"
            "一定距離にある頂点の値の合計を処理する。距離は元の木で通る辺の本数。"
        ),
        "constructorCreates": (
            "各頂点の値をadd・setで更新し、queryで距離区間ごとの合計を"
            "求められる状態を作る。valuesを省略した場合、すべての頂点の初期値は0。"
        ),
    },
}


# Big-O is kept separate from descriptive algorithm names.  These entries are
# used when the source alone cannot provide a useful per-API estimate.
COMPLEXITY_BY_MODULE = {
    "convolution/BinaryFieldConvolution.py": {
        "multiply": "O(S log^2(S+1))時間・O(S)追加メモリ。SはN+M-1以上の最小の2の冪。体の乗算はO(S log(S+1))回。片方が4倍以上長ければO((N+M) log^2(min(N,M)+1))時間、短い方が8項以下ならO(NM)、係数列が等しい二乗はO(N)。64bitの体演算を定数時間として数える。",
    },
    "convolution/LargeConvolution.py": {
        "multiply": "O((P+Q) B log B + P Q B)時間・O((P+Q) B)追加メモリ。N,Mは入力長、Bは短い入力を覆う2の冪と2^22の小さい方、P=ceil(N/B)、Q=ceil(M/B)。16列へ分ける経路と通常サイズはO((N+M) log(N+M))時間・O(N+M)追加メモリ。片方60項以下はO(NM)",
    },
    "fps998/LinearRecurrence.py": {
        "berlekamp_massey": "O(N^2)。Nは観測列の長さ。追加領域O(N)。",
        "bostan_mori": "O(L log(L+1) log(index+2))。Lは分子・分母の長さの最大値。追加領域O(L)。",
        "linear_recurrence_nth": "O(D log(D+1) log(index+2))。Dは漸化式の次数。既知の初期値を返す場合はO(1)。追加領域O(D)。",
        "nth_term": "O(N^2+D log(D+1) log(index+2))。Nは観測列の長さ、Dは推定した次数。観測列内ならO(1)。",
        "linear_recurrence_slice": "O(D log(D+1) log(start+2)+(D+count) log(D+count+1))。Dは漸化式の次数。追加領域O(D log(start+2)+count)。",
    },
    "sequence_structure/ImplicitTreap.py": {
        "ImplicitTreap": "O(N) と O(N) 回のop呼び出し",
        **{name: "期待 O(log(N+1)) と同数程度のop・mapping・composition呼び出し。Nは現在の要素数"
           for name in ("insert", "append", "appendleft", "pop", "get", "set", "reverse_range", "prod", "apply", "__getitem__", "__setitem__")},
        **{name: "O(N) と O(N) 回のmapping・composition呼び出し"
           for name in ("to_list", "tolist", "__str__", "__repr__", "__iter__")},
        "__len__": "O(1)",
    },
    "fps998/MultipointEvaluation.py": {
        "multipoint_evaluation": "O((N+M) log^2(N+M))",
        "polynomial_interpolation": "O(N log^2 N)",
    },
    "combinatorics/Combination.py": {
        "Comb": "O(lim + log mod)",
        "ensure": "O(1)。表拡張時は O(追加要素数 + log mod)",
        "F": "O(1)。表拡張時は O(追加要素数 + log mod)",
        "Fi": "O(1)。表拡張時は O(追加要素数 + log mod)",
        "inv": "O(1)。表拡張時は O(追加要素数 + log mod)",
        "C": "O(1)。表拡張時は O(追加要素数 + log mod)",
        "__call__": "O(1)。表拡張時は O(追加要素数 + log mod)",
        "P": "O(1)。表拡張時は O(追加要素数 + log mod)",
        "H": "O(1)。表拡張時は O(追加要素数 + log mod)",
        "catalan": "O(1)。表拡張時は O(追加要素数 + log mod)",
        "M": "O(len(k))。表を拡張する場合は追加要素数とlog modの和を加える",
        "comb_small_k": "O(min(k, n-k))",
    },
    "tree/LCA.py": {
        "LCA": "構築 O(N)",
        "is_ancestor": "O(1)", "subtree": "O(1)",
        "__call__": "O(1)",
        "dis": "O(1)",
    },
    "combinatorics/BinomialQueries.py": {
        "comb_prefix_sums": "O(N√Q + Q log(Q+1) + log mod) 時間、O(N+Q) 領域。N は最大の n、Q は組の数",
        "comb_range_sums": "O(N√Q + Q log(Q+1) + log mod) 時間、O(N+Q) 領域。N は最大の n、Q は組の数",
        "BinomialPrefix": "O(log mod)",
        "move": "O(1 + |Δn| + |Δm|)、階乗表の拡張時はさらに O(log mod)",
        "get": "O(1)",
    },
    "combinatorial_series/LinearRecurrence.py": {
        "berlekamp_massey_poly": "O(ND)（Dは最短漸化式の次数）",
    },
    "fps/IncreasingSequences.py": {
        "count_increasing_sequences": "mod=998244353: O((N+W) log²(N+W+2))時間・O(N+W)メモリ。それ以外: O(NW)時間・O(N+W)メモリ。Wは上限の最大値−下限の最小値（単調性を補正後）。",
    },
    "arithmetic_convolution/MultiplicativeConvolutionModPrime.py": {
        "multiplicative_convolution": "O(prime log prime)",
    },
    "convolution/MinPlusConvolution.py": {
        "minplus_conv": "O(A log(A+C) + C)（Aはarbitrary、Cはconvexの長さ）",
        "minplus_conv_convex": "O(N+M)",
        "minplus_conv_concave": "O(A log(C+1)+C)時間・O(A+C)追加メモリ。Aはarbitrary、Cはconcaveの長さ",
    },
    "optimization/ConvexConcaveConvolution.py": {
        "concave_max_plus_convolution": "O(A log(A+C) + C)（Aはarbitrary、Cはconcaveの長さ）",
    },
    "graph_connectivity/StronglyConnectedComponents.py": {
        "SCC": "O(V+E)",
        "scc": "O(V+E)",
    },
    "graph/CSRGraph.py": {
        "CSRGraph": "O(V+E)",
        "CSRGraph.from_adjacency": "有向 O(V+E)、無向 期待 O(V+E)",
        "CSRGraph.transpose": "有向 O(V+E)、無向 O(1)",
        "CSRGraph.neighbors": "1 辺 O(1)、全列挙 O(1+出次数)",
        "CSRGraph.__len__": "O(1)",
        "CSRSCC": "期待 O(V+E)、build_dag=False なら O(V+E)",
        "CSRSCC.same": "O(1)",
        "CSRSCC.__getitem__": "O(1)",
        "CSRLowLink": "O(V+E)、隣接リストの場合は期待 O(V+E)",
        "CSRLowLink.get_edge": "O(1)",
        "dijkstra_csr": "O(V+E log(E+2))",
        "zero_one_bfs_csr": "O(V+E)",
        "bfs_csr": "O(V+E)",
        "connected_components_csr": "O(V+E)、隣接リストの場合は期待 O(V+E)",
        "bipartite_coloring_csr": "O(V+E)、隣接リストの場合は期待 O(V+E)",
        "scc_ids_csr": "O(V+E)",
        "scc_csr": "O(V+E)",
    },
    "graph_enumeration/GraphCounting.py": {
        "count_spanning_trees": "O(V^3)",
    },
    "graph_enumeration/GraphProperties.py": {
        "mcs_order": "O(V+E)",
    },
    "graph_spanning/GraphOrdering.py": {
        "replacement_paths": "O((V+E) log V)",
    },
    "tree/TreeDistanceFrequency.py": {
        "tree_distance_counts": "O(N log^2 N)",
    },
    "algorithm/SequenceOrdering.py": {
        "PointUpdateLexSort": "O(N)",
        "mutate": "償却 O(1)",
        "count": "O(1)",
        "last": "O(1)",
        "max_sorted_pos": "O(1)",
        "proc": "平均 O((N+Q) log(N+Q+1) + Q log(Q+1) log(N+1))。N は配列長、Q は更新回数",
    },
    "algorithm/Fibonacci.py": {
        "fibonacci": "O(log(index+2)) 回の整数演算",
    },
    "algorithm/SequenceAlgorithms.py": {
        "inversion_count": "O(N log N)",
        "lis": "O(N log(L+2))、追加空間 O(L+1)、復元時 O(N+1)。L は答えの長さ",
        "lis_lengths": "O(N log(L+2))、追加空間 O(N+1)。L は最長の長さ",
        "lis_count": "O(N log(L+2)) 回の比較と O(N) 回の整数演算。L は最長の長さ",
        "coordinate_compress": "O(N log N)",
        "merge_intervals": "O(N log N)",
    },
    "algorithm/DynamicProgramming.py": {
        "knapsack_01": "O(NC)",
        "knapsack_01_max": "O(NC)",
        "subset_sum_possible": "O(N) 回の多倍長整数演算",
        "subset_sum_restore": "O(N+T) 回の多倍長整数演算。T は target",
    },
    "algorithm/RangeQueries.py": {
        "Mo": "構築 O(1)",
        "add_query": "O(1)",
        "order": "O(Q log Q)",
        "run": "整列 O(Q log(Q+1))、端点操作 O(QB + N²/B + N) 回、get は Q 回。B はブロック幅",
    },
    "algorithm/Doubling.py": {
        "Doubling": "O(N log(K+2))時間・空間。Nは頂点数、Kはmax_steps。加算をO(1)とする",
        "jump": "O(log(steps+2)) 時間、O(1) 追加空間。表を引く回数は steps の 1 ビットの個数",
        "jump_with_sum": "O(log(steps+2)) 時間、O(1) 追加空間。加算は steps の 1 ビットにつき 1 回。整数演算と加算を O(1) とする",
    },
    "algorithm/Search.py": {
        "binary_search_int": "判定 O(log(|true_value−false_value|+1)) 回",
        "binary_search_float": "判定を iterations 回",
        "kth_element": "最小・最大、昇順・降順は O(N)。最悪 O(N log N)",
    },
    "algorithm/PermutationGroup.py": {
        "permutation_group_order": "O(K N^2 + N^6)時間の保守的上界、O(N^3)追加領域。N=n、Kは入力の置換数",
        "simplify_permutation_subgroup": "O(K N^2 + N^6)時間の保守的上界、O(N^3)追加領域。N=n、Kは入力の置換数",
    },
    "convolution/MiddleProduct.py": {
        "middle_product": "O(N log N)、短い入力では O(M(N-M+1))",
    },
    "segment_tree/MaxInterval.py": {
        "MaxInterval": "O(1)時間・空間。数値演算をO(1)とする",
        "single": "O(1)時間・空間",
        "merge_max_interval": "O(1)時間・追加空間",
        "max_interval_segment_tree": "O(N)時間・空間。Nは要素数",
    },
    "ordered_set/RangeSet.py": {
        "RangeSet": "引数なしはO(1)。入力M本で期待O(M log(M+2))、左端が昇順なら期待O(M)。作業領域O(M)",
        "count": "期待O(log(I+2))。3 本以上と交わり集計が未構築なら別途 O(I) 時間・領域。I は区間数",
        "kth": "期待O(log(I+2))。count と共有する集計が未構築なら別途 O(I) 時間・領域。I は区間数",
        "compact": "期待O(I+1)時間・追加空間。旧領域の解放込みで期待O(P+D+1)時間。Iは区間数、Pは元の配列長、Dは元の辞書容量",
        "covers": "期待O(log(I+2))。Iは保持区間数",
        "intersects": "期待O(log(I+2))。Iは保持区間数",
        "next": "期待O(log(I+2))。Iは保持区間数",
        "prev": "期待O(log(I+2))。Iは保持区間数",
        "__str__": "O(I+L)時間・追加空間。Iは区間数、Lは出力長。整数の文字列化を除く",
        "__repr__": "O(I+L)時間・追加空間。Iは区間数、Lは出力長。整数の文字列化を除く",
        "add": "期待O((K+1) log(I+2))。Kは結合する区間数、Iは操作前の保持区間数",
        "discard": "期待O((K+1) log(I+2))。Kは交わる区間数、Iは操作前の保持区間数",
        "contains": "期待O(log(I+2))。Iは保持区間数",
        "mex": "期待O(log(I+2))。Iは保持区間数",
        "intervals": "O(I)",
        "__len__": "O(1)",
    },
    "algorithm/BitAlgorithms.py": {
        "bit_indices": "O(popcount(mask))",
        "submasks": "O(2^popcount(mask))",
        "supermasks": "O(2^(bit_count-popcount(mask)))",
        "popcount": "固定幅整数で O(1)",
        "msb_index": "固定幅整数で O(1)",
        "lsb_index": "固定幅整数で O(1)",
    },
    "algorithm/Sorting.py": {
        "radix_sort_nonnegative": "O((N+2^digit_bits) ceil(bits/digit_bits))",
        "ensure_permutation": "O(N)",
        "permute": "O(N)",
        "permute_in_place": "O(N)",
        "bucket_sort_permutation": "O(N+maximum)",
        "bucket_sort": "O(N+maximum)",
    },
    "combinatorics/IntegerPartitions.py": {
        "iter_partitions": "全列挙 O(1+S)。S は出力する項の総数。K 項指定なら 1 件 O(K+1)",
        "integer_partitions": "O(1+S)。S は全タプルの長さの合計",
        "integer_partitions_up_to": "O(limit+1+S)。S は全タプルの長さの合計",
    },
    "algorithm/IntegerUtilities.py": {
        "integer_nth_root": "64 ビット以内は O(1)。次数固定で O(log(B+2)) 回の多倍長整数演算（B は N のビット長）",
    },
    "fenwick_tree/BIT.py": {
        "BIT": "O(N) 時間、O(N) 空間",
        "add": "O(log N)",
        "sum0": "O(log N)",
        "build": "O(N)",
        "sum": "O(log N)",
        "get": "O(log N)",
        "set": "O(log N)",
        "bisect_left": "O(log N)",
        "bisect_right": "O(log N)",
        "__len__": "O(1)",
        "tolist": "O(N)",
        "__str__": "O(N)",
        "__repr__": "O(N)",
    },
    "combinatorics/ErdosGinzburgZiv.py": {
        "erdos_ginzburg_ziv_indices": "O(order^2) bit operations",
    },
    "algorithm/ModularProgression.py": {
        "split_mod_progression": "O(√count + R)。R は出力する部分列の個数",
    },
    "random/Random.py": {
        "Random": "O(1)",
        "next_u64": "O(1)",
        "randrange": "期待 O(1)",
        "uniform": "期待 O(1)",
        "uniform_bool": "O(1)",
        "uniform01": "O(1)",
        "choice": "O(1)",
        "shuffle": "O(N)",
        "permutation": "O(N)",
        "sample": "O(N) memory、O(count) swaps",
        "sample_range": "期待 O(count)",
        "array": "sort_result=Falseなら期待 O(length)、Trueなら O(length log length)",
        "bits": "O(length)",
        "matrix": "期待 O(rows * columns)",
        "string": "O(length)",
        "intervals": "期待 O(count)",
        "composition": "期待 O(parts)",
    },
    "random/RandomGraph.py": {
        "Edge": "O(1)",
        "Graph": "O(1)",
        "edge_count": "O(1)",
        "add_directed_edge": "償却 O(1)",
        "add_undirected_edge": "償却 O(1)",
        "to_adjacency_list": "O(N+M)",
        "to_adjacency_matrix": "O(N^2+M)",
        "format_edges": "O(M)",
        "UndirectedGraphGenerator": "O(1)",
        "set_seed": "O(1)",
        "tree": "O(N log N)",
        "path": "O(N)",
        "star": "O(N)",
        "cycle": "O(N)",
        "forest": "期待 O(N)",
        "complete": "O(N^2)",
        "simple": "期待 O(M log N)",
        "connected": "O(N^2+M)",
        "bipartite": "期待 O(M)",
        "erdos_renyi": "O(N^2)",
        "unicyclic": "O(N^2)",
    },
    "prime/Factorization.py": {
        "is_prime": "O(log N) 回の64bit mod乗算",
        "pollard_rho": "期待 O(sqrt(p))（pは最小の素因数）",
        "prime_factors": "期待 O(N^(1/4) log N)",
        "factor_count": "期待 O(N^(1/4) log N)",
        "divisors": "期待 O(N^(1/4) log N + tau(N))",
        "euler_phi": "期待 O(N^(1/4) log N)",
        "mobius": "期待 O(N^(1/4) log N)",
        "factor_count_pairs": "期待 O(N^(1/4) log N)",
    },
    "geometry/Orientation.py": {
        "cross": "O(1)",
        "orientation": "O(1)",
    },
    "geometry/SegmentIntersection.py": {
        "segments_intersect": "O(1)",
    },
    "geometry/ConvexHull.py": {
        "convex_hull": "O(N log N)",
    },
    "geometry/ArgumentSort.py": {
        "argument_sort": "O(N log N)",
    },
    "tree/ZeroOneTree.py": {
        "min_block_inversions": "O(N log N)",
        "min_inversions": "O(N log N)",
    },
}


# Detailed per-operation costs.  Symbols receiving callables also state the
# number of user operations when that cost is not safely treated as O(1).
COMPLEXITY_BY_MODULE.update({
    "segment_tree/RangeAddAssignRangeStats.py": {
        "range_add": "O(log N)",
        "range_assign": "O(log N)",
        "range_sum": "O(log N)",
        "range_min": "O(log N)",
        "range_max": "O(log N)",
        "get": "O(log N)",
        "set": "O(log N)",
        "all_sum": "O(1)",
        "all_min": "O(1)",
        "all_max": "O(1)",
        "__getitem__": "O(log N)",
        "__setitem__": "O(log N)",
    },
    "segment_tree/RangeAffineRangeSum.py": {
        "apply": "O(log N)",
        "range_add": "O(log N)",
        "range_multiply": "O(log N)",
        "range_sum": "O(log N)",
        "get": "O(log N)",
        "set": "O(log N)",
        "all_sum": "O(1)",
        "__getitem__": "O(log N)",
        "__setitem__": "O(log N)",
    },
    "segment_tree/RangeAddCountTopK.py": {
        "range_add": "O(K log N)",
        "range_top_k": "O(K log N)",
        "top_k": "O(K)",
    },
    "segment_tree/RangeLinearAddRangeMin.py": {
        "RangeLinearAddRangeMin": "O(N) 時間、O(N) 領域",
        "add": "O(log^2 N)",
        "query": "O(log^2 N)",
        "argmin": "O(log^2 N)",
        "tolist": "O(N) 時間、O(N) 追加領域",
        "__str__": "O(N)",
        "__repr__": "O(N)",
    },
    "segment_tree/SortableSegmentTree.py": {
        "SortableSegmentTree": "O(N) time・memory、O(N) 回のop呼び出し",
        "SortableSegmentTree.__init__": "O(N) time・memory、O(N) 回のop呼び出し",
        "update": "O(log N) time、O(log N) 回のop呼び出し",
        "query": "O(log N) time、O(log N) 回のop呼び出し",
        "sort": "O(L log L + L + log N) time、O(L + log N) 回のop呼び出し（L = right-left）",
    },
    "fenwick_tree/DynamicFenwickTree.py": {
        "add": "O(log N) expected dictionary operations",
        "prefix_sum": "O(log N) expected dictionary operations",
        "sum": "O(log N) expected dictionary operations",
    },
    "fenwick_tree/RangeAddRangeSum.py": {
        "RangeAddRangeSum": "O(N)時間・空間。Nは要素数",
        "add": "O(log(N+2))時間・O(1)追加空間",
        "prefix_sum": "O(log(N+2))時間・O(1)追加空間",
        "sum": "O(log(N+2))時間・O(1)追加空間",
        "get": "O(log(N+2))時間・O(1)追加空間",
        "__len__": "O(1)",
        "tolist": "O(N)時間・追加空間",
        "__str__": "O(N+S)時間・追加空間。Sは出力文字数",
        "__repr__": "O(N+S)時間・追加空間。Sは出力文字数",
    },
    "union_find/ContiguousUnionFind.py": {
        "merge": "償却 O(alpha(N))",
        "range_merge": "償却 O((K+1) alpha(N))（Kは新しく跨ぐ境界数）",
        "interval": "償却 O(alpha(N))",
    },
    "union_find/DynamicUnionFind.py": {
        "add": "期待 O(1)",
        "find": "償却 O(alpha(N)) expected dictionary operations",
        "merge": "償却 O(alpha(N)) expected dictionary operations",
        "same": "償却 O(alpha(N)) expected dictionary operations",
        "size": "償却 O(alpha(N)) expected dictionary operations",
    },
    "union_find/EnumerateUnionFind.py": {
        "EnumerateUnionFind": "O(N) 時間・空間",
        "merge": "償却 O(α(N)) 時間、O(1) 追加空間",
        "members": "O(K) 時間・空間。K は指定した成分の要素数",
    },
    "union_find/MonoidUnionFind.py": {
        "merge": "償却 O(alpha(N)) + O(1) 回のop呼び出し",
        "get": "償却 O(alpha(N))",
        "set": "償却 O(alpha(N))",
        "edges": "償却 O(alpha(N))",
        "has_cycle": "償却 O(alpha(N))",
    },
    "union_find/PartialPersistentUnionFind.py": {
        "find": "O(log N)",
        "merge": "O(log N)",
        "same": "O(log N)",
        "size": "O(log N)",
        "when_unite": "O(log T log N)（Tはmerge回数）",
        "size_ge": "O(log T log N)",
    },
    "union_find/RangeParallelUnionFind.py": {
        "RangeParallelUnionFind": "構築 O(N log N) 時間・領域",
        "merge": "単発の最悪 O(length log N)、Q回合計 O((N log N + Q) alpha(N))。別途callbackを単発で最大length回、全体で最大N-1回呼ぶ",
        "find": "償却 O(alpha(N))",
        "same": "償却 O(alpha(N))",
        "size": "償却 O(alpha(N))",
    },
    "union_find/WeightedUnionFind.py": {
        "WeightedUnionFind": "O(N)時間・領域。Nはsize",
        "RollbackWeightedUnionFind": "O(N)時間・領域。Nはsize。保持するmerge履歴H件を含めるとO(N+H)領域",
        "find": "償却 O(alpha(N))",
        "weight": "償却 O(alpha(N))",
        "merge": "償却 O(alpha(N))",
        "same": "償却 O(alpha(N))",
        "diff": "償却 O(alpha(N))",
        "size": "償却 O(alpha(N))",
    },
    "ordered_set/OrderedMap.py": {
        "__setitem__": "期待 O(log N)",
        "__getitem__": "期待 O(log N)",
        "get": "期待 O(1)", "find": "期待 O(1)",
        "erase": "期待 O(log N)",
        "lower_bound": "期待 O(log N)", "upper_bound": "期待 O(log N)",
        "kth_element": "期待 O(log N)", "count": "期待 O(1)",
        "__contains__": "期待 O(1)",
        "__str__": "O(N)", "__repr__": "O(N)",
    },
    "ordered_set/PersistentBinaryTrie.py": {
        "count_value": "O(B)", "add": "O(B)", "discard": "O(B)",
        "kth": "O(B)", "xor_min": "O(B)（Bは管理するbit幅）",
    },
    "ordered_set/PersistentRBSTSet.py": {
        "contains_root": "期待 O(log N)", "insert_root": "期待 O(log N)",
        "erase_root": "期待 O(log N)", "insert": "期待 O(log N)",
        "erase": "期待 O(log N)", "contains": "期待 O(log N)",
        "lower_bound_root": "期待 O(log N)", "lower_bound": "期待 O(log N)",
        "upper_bound": "期待 O(log N)", "kth_root": "期待 O(log N)",
        "kth": "期待 O(log N)",
    },
    "ordered_set/PointSetRangeFrequency.py": {
        "PointSetRangeFrequency": "O(N)",
        "set": "O(sqrt(N+1))", "query": "O(sqrt(N+1))",
        "tolist": "O(N)", "__str__": "O(N)", "__repr__": "O(N)",
    },
    "ordered_set/TopKSum.py": {
        "TopKSum": "O(1)時間・空間。更新後に保持する要素と削除予約は現在の個数Nに対してO(N+64)",
        "add": "償却O(log(N+2))。削除予約の処理が集中する1回は最悪O((N+64)log(N+2))",
        "discard": "償却O(log(N+2))。削除予約の処理が集中する1回は最悪O((N+64)log(N+2))",
        "set_k": "償却O(1+D log(N+2))。Dは実際に選ぶ個数の変化幅。1回の最悪O((N+64)log(N+2))",
        "kth": "O(1)時間・追加空間",
        "sum": "O(1)時間・追加空間。更新時に保持した合計を返す",
    },
    "ordered_set/TreapSet.py": {
        "TreapSet": "昇順・降順ならO(M+1)、一般には期待O(M log(N+2))時間・O(N)空間。Mは入力数、Nは重複除去後の個数",
        "compact": "空きなしO(1)。詰め直しO(N+1)時間・追加空間。旧配列の解放を含めるとO(P+1)時間。Nは現在の要素数、Pは処理前の配列長",
        "add": "期待O(log(N+2))", "discard": "期待O(log(N+2))",
        "bisect_left": "期待O(log(N+2))", "bisect_right": "期待O(log(N+2))",
        "kth": "期待O(log(N+2))", "ge": "期待O(log(N+2))",
        "gt": "期待O(log(N+2))", "le": "期待O(log(N+2))",
        "lt": "期待O(log(N+2))", "min": "期待O(log(N+2))",
        "max": "期待O(log(N+2))", "__contains__": "期待O(log(N+2))",
        "__len__": "O(1)", "__iter__": "全要素でO(N)時間・期待O(log(N+2))追加空間",
        "tolist": "O(N)時間・追加空間",
        "__str__": "O(N+S)時間・追加空間。Sは出力文字数",
        "__repr__": "O(N+S)時間・追加空間。Sは出力文字数",
    },
})

# 実用範囲を横断して追加し、既存APIへの自然な統合も行った第六バッチ。
SEARCH_TERMS_BY_MODULE.update({
    "geometry/ClosestPair.py": ("最近点対", "closest pair of points", "平面走査"),
    "geometry/PolygonMetrics.py": ("多角形面積", "Pickの定理", "格子多角形", "polygon centroid"),
    "string_sequence/EditDistance.py": ("編集距離", "Levenshtein distance", "編集列復元"),
    "string_sequence/MinimumCyclicShift.py": ("最小巡回shift", "minimum rotation", "Booth algorithm"),
    "string_sequence/LyndonFactorization.py": ("Lyndon分解", "Chen Fox Lyndon", "Duval algorithm"),
    "string_sequence/LongestCommonSubstring.py": ("最長共通部分文字列", "longest common substring", "suffix automaton"),
    "number_theory/DiscreteLog.py": ("離散対数", "discrete logarithm", "BSGS", "baby step giant step"),
    "graph/TournamentPath.py": ("トーナメント", "tournament graph", "Hamilton path"),
    "sequence_structure/RollbackArray.py": ("rollback配列", "undo array", "巻き戻し"),
    "ordered_set/DecrementalSet.py": ("削除専用集合", "successor DSU", "decremental successor"),
    "combinatorics/SetPartitions.py": ("集合分割列挙", "set partition", "restricted growth string"),
    "graph_matching/BipartiteEdgeColoring.py": ("二部グラフ辺彩色", "bipartite edge coloring", "König line coloring"),
})

MODULE_CAPABILITIES.update({
    "geometry/ClosestPair.py": (
        "2次元点集合からEuclidean距離が最小の2点を、入力indexと距離の二乗で取得できる。",
        "再帰を使わないdivide-and-conquerで、全点pairを列挙せずに求める。",
    ),
    "geometry/PolygonMetrics.py": (
        "頂点順から多角形の符号付き面積の2倍と、一様な多角形板の重心を求められる。",
        "整数格子上の単純多角形について、境界上と内部の格子点数をPickの定理で求められる。",
    ),
    "string_sequence/EditDistance.py": (
        "2列を一致させるための挿入・削除・置換の最小回数を求められる。",
        "距離だけでなく、元の2列のindexに対応した最短編集手順も復元できる。",
    ),
    "string_sequence/MinimumCyclicShift.py": (
        "列を巡回shiftして得られる列のうち、辞書順最小なものの開始位置を線形時間で求められる。",
    ),
    "string_sequence/LyndonFactorization.py": (
        "列を辞書順が非増加となるLyndon語の一意な列へ線形時間で分解できる。",
        "元の列をcopyせず、各因子を半開区間で返す。",
    ),
    "string_sequence/LongestCommonSubstring.py": (
        "2列に連続して現れる最長の共通部分列について、長さと両方の出現区間を求められる。",
        "firstのsuffix automatonを構築し、列の切り出しや候補substringの列挙を行わない。",
    ),
    "number_theory/DiscreteLog.py": (
        "baseの何乗が指定値と合同になるか、存在する最小の非負指数を求められる。",
        "baseとmodulusが互いに素でない場合や合成数modulusもextended BSGSで扱える。",
    ),
    "graph/TournamentPath.py": (
        "任意の2頂点間にちょうど一方向の辺があるtournament graphで、全頂点を1回通る有向pathを構成できる。",
    ),
    "sequence_structure/RollbackArray.py": (
        "配列のpoint assignmentを保存し、snapshot取得時点まで変更を巻き戻せる。",
        "copyを作らず、1変更ずつundoすることもできる。",
    ),
    "ordered_set/DecrementalSet.py": (
        "初めに全整数を含む集合から要素を削除し、指定値以上・以下で最も近い生存要素を求められる。",
        "要素の再挿入を行わない代わりに、successor DSUで各操作をほぼ定数時間にする。",
    ),
    "combinatorics/SetPartitions.py": (
        "有限列を空でないblockへ分ける集合分割を、block順による重複なしで1件ずつ列挙できる。",
        "block数を指定したStirling数に対応する分割だけを取り出せる。",
    ),
    "graph_matching/BipartiteEdgeColoring.py": (
        "二部多重グラフの辺を、同じ頂点に接する辺が異色になるよう彩色する。",
        "最大次数と同じ最小色数を使い、入力辺と同じ順に色番号を返す。",
    ),
})

MODULE_CAPABILITIES.update({
    "graph/TwoSAT.py": MODULE_CAPABILITIES.get("graph/TwoSAT.py", ()) + (
        "literal列のうち高々1個だけをtrueにする制約を、線形個の補助変数と節で追加できる。",
    ),
    "graph_spanning/MinimumSpanningTree.py": MODULE_CAPABILITIES.get("graph_spanning/MinimumSpanningTree.py", ()) + (
        "最小全域木と辺集合が異なる次善の全域木を復元し、同costを許す場合と真に大きいcostだけの場合を選べる。",
    ),
    "graph_flow/MaxFlow.py": MODULE_CAPABILITIES.get("graph_flow/MaxFlow.py", ()) + (
        "各有向辺へlower/upper flowを指定した実行可能circulationと、下限制約付き最大s-t flowを求められる。",
    ),
})

API_DETAILS_BY_SYMBOL.update({
    ("geometry/ClosestPair.py", None, "closest_pair"): {
        "description": "2次元点集合でEuclidean距離が最小となる2点を反復型divide-and-conquerで求める。",
        "argumentDescriptions": {"points": "2個以上の2次元点(x, y)の列。重複点を許す。"},
        "returnFormat": "tuple[int, int, number]",
        "returnDescription": "(first, second, distance_squared)を返す。first < secondで、distance_squaredは入力座標から計算したEuclidean距離の二乗。同距離ではindex pairが辞書順最小のもの。",
    },
    ("geometry/PolygonMetrics.py", None, "signed_doubled_area"): {
        "description": "shoelace formulaで、多角形の向きを符号に残した面積の2倍を求める。",
        "argumentDescriptions": {"polygon": "頂点を周上の順に並べた(x, y)列。始点を末尾へ重ねない。"},
        "returnFormat": "number",
        "returnDescription": "反時計回りなら正、時計回りなら負となる面積の2倍。整数座標では整数。頂点が2個以下なら0。",
    },
    ("geometry/PolygonMetrics.py", None, "polygon_centroid"): {
        "description": "内部密度が一様な非退化多角形の面積重心を求める。",
        "argumentDescriptions": {"polygon": "頂点を周上の順に並べた、面積が0でない単純多角形。向きはどちらでもよい。"},
        "returnFormat": "tuple[float, float]",
        "returnDescription": "多角形板の重心座標(x, y)。辺上の点の平均ではなく、内部面積に関する重心。",
    },
    ("geometry/PolygonMetrics.py", None, "pick_lattice_points"): {
        "description": "Pickの定理から、単純格子多角形の境界上と内部の格子点数を求める。",
        "argumentDescriptions": {"polygon": "3個以上の整数格子点を周上の順に並べた単純多角形。"},
        "returnFormat": "tuple[int, int]",
        "returnDescription": "(boundary, interior)。boundaryは辺と頂点を含む境界上、interiorは境界を除く内部の整数格子点数。",
    },
    ("string_sequence/EditDistance.py", None, "edit_distance"): {
        "description": "firstをsecondへ変える挿入・削除・置換の最小回数を求める。各操作のcostは1。",
        "argumentDescriptions": {"first": "変換元のindex可能な列。", "second": "変換先のindex可能な列。"},
        "returnFormat": "int",
        "returnDescription": "Levenshtein距離。非負整数で、同じ列では0。",
    },
    ("string_sequence/EditDistance.py", None, "edit_distance_with_path"): {
        "description": "Levenshtein距離と、その距離を達成する編集手順を復元する。",
        "argumentDescriptions": {"first": "変換元のindex可能な列。", "second": "変換先のindex可能な列。"},
        "returnFormat": "tuple[int, list[tuple[str, int, int]]]",
        "returnDescription": "(distance, steps)。各stepは(operation, first_index, second_index)で、operationはmatch・replace・delete・insertのいずれか。deleteのsecond_indexとinsertのfirst_indexは、その時点での境界位置を表す。",
    },
    ("string_sequence/MinimumCyclicShift.py", None, "minimum_cyclic_shift"): {
        "description": "Booth法で、全巡回shiftのうち辞書順最小な列の開始位置を求める。",
        "argumentDescriptions": {"sequence": "比較可能な要素を並べたindex可能な列。"},
        "returnFormat": "int",
        "returnDescription": "0以上len(sequence)未満の開始index。sequence[index:]+sequence[:index]が辞書順最小。同じrotationが複数ある場合は最小index。空列では0。",
    },
    ("string_sequence/LyndonFactorization.py", None, "lyndon_factorization"): {
        "description": "Duval法で、列のChen--Fox--Lyndon分解を求める。",
        "argumentDescriptions": {"sequence": "比較可能な要素を並べたindex可能な列。"},
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "Lyndon因子を元の列における半開区間(left, right)で先頭から並べたlist。区間は隙間なくsequence全体を覆い、対応する因子列は辞書順非増加。",
    },
    ("string_sequence/LongestCommonSubstring.py", None, "longest_common_substring"): {
        "description": "firstとsecondの両方に連続して現れる最長列をsuffix automatonで求める。",
        "argumentDescriptions": {"first": "hash可能な要素を並べた1つ目の列。", "second": "同じ種類の要素を並べた2つ目の列。"},
        "returnFormat": "tuple[int, tuple[int, int], tuple[int, int]]",
        "returnDescription": "(length, first_range, second_range)。各rangeは一致するsubstringの半開区間で、長さはlength。同じ最長substringが複数ある場合はいずれか1つを返す。共通要素がなければ(0, (0, 0), (0, 0))。",
    },
    ("number_theory/DiscreteLog.py", None, "discrete_log"): {
        "description": r"$mathrm{base}^x\equiv\mathrm{value}\pmod{\mathrm{modulus}}$ を満たす最小の非負整数xをextended baby-step giant-stepで求める。",
        "argumentDescriptions": {"base": "冪の底となる整数。modulusで正規化する。", "value": "合同させる整数。modulusで正規化する。", "modulus": "正の法。素数でなくてもよく、baseと互いに素でなくてもよい。"},
        "returnFormat": "int",
        "returnDescription": "解が存在すれば最小の非負指数x、存在しなければ-1。modulus=1では0。",
    },
    ("graph/TournamentPath.py", None, "tournament_hamiltonian_path"): {
        "description": "tournament graphの全頂点を1回ずつ通る有向Hamilton pathを挿入法で構成する。",
        "argumentDescriptions": {"graph": "graph[u]にuから有向辺が出る頂点を並べた隣接list。異なる全頂点pairのちょうど一方向だけを含める。"},
        "returnFormat": "list[int]",
        "returnDescription": "全頂点を1回ずつ含む頂点列path。各iでpath[i]からpath[i+1]への辺が存在する。空graphでは空list。",
    },
    ("combinatorics/SetPartitions.py", None, "set_partitions"): {
        "description": "valuesを空でないblockへ分ける集合分割をrestricted growth string順で生成する。",
        "argumentDescriptions": {"values": "分割する有限iterable。位置が異なる要素は値が等しくても別要素として扱う。", "block_count": "指定時はblock数がちょうどこの値の分割だけを生成する。0以上len(values)以下。"},
        "returnFormat": "Iterator[list[list[object]]]",
        "returnDescription": "集合分割を1件ずつ生成するiterator。各結果はblockのlistで、各blockは元のvalues内の順序を保つ。blockの並びは最初に現れる要素の位置順に正規化される。",
    },
    ("graph_matching/BipartiteEdgeColoring.py", None, "bipartite_edge_coloring"): {
        "description": "同じ頂点に接する辺が異色になるよう、二部多重グラフの辺を最小色数で塗る。同じ色の辺は同時に選んでも端点が重複しない。",
        "argumentDescriptions": {"left_size": "左側頂点数。0以上。", "right_size": "右側頂点数。0以上。", "edges": "(左頂点, 右頂点)の辺リスト。多重辺可。左右の頂点番号は別々に数える。入力は変更しない。"},
        "returnFormat": "list[int]",
        "returnDescription": "edgesと同じ長さのcolors。colors[i]は入力辺iの色番号で、0以上最大次数Δ未満。同じ端点を共有する2辺は異なる色。辺がなければ[]。",
    },
    ("graph/TwoSAT.py", "TwoSAT", "add_variable"): {
        "description": "制約表現に使える補助boolean変数を1個追加する。solveの返り値にはconstructorで作った元のn変数だけを含める。",
        "returnFormat": "int", "returnDescription": "追加した変数の0-indexed変数番号。literalへ渡してliteral番号を作れる。",
    },
    ("graph/TwoSAT.py", "TwoSAT", "add_at_most_one"): {
        "description": "指定したliteralのうち、同時にtrueになれるものを高々1個へ制限する。",
        "argumentDescriptions": {"literals": "TwoSAT.literalまたは同じ規約で作ったliteral番号のiterable。正literalと負literalを混在できる。"},
        "returnFormat": "None", "returnDescription": "値は返さない。K-1個の補助変数とO(K)個の2-CNF節を内部graphへ追加する。",
    },
    ("graph_spanning/MinimumSpanningTree.py", None, "second_spanning_tree"): {
        "description": "Kruskalで得たMSTから1辺を交換し、辺集合が異なる最小costの全域木を求める。",
        "argumentDescriptions": {"n": "頂点数。", "edges": "(first, second, weight)を並べた無向辺列。", "strict": "FalseならMSTと同costの別treeも許す。TrueならcostがMSTより真に大きいtreeだけを対象にする。"},
        "returnFormat": "tuple[number, number, list[int], list[int], int, int] | None",
        "returnDescription": "存在すれば(mst_cost, second_cost, mst_edges, second_edges, added, removed)。edge listは入力edge indexで、second_edgesはmst_edgesからremovedを除きaddedを加えたもの。別treeが存在しなければNone。",
        "returnParts": [
            {"name": "mst_cost", "format": "number", "description": "最小全域木の辺重みの合計。"},
            {"name": "second_cost", "format": "number", "description": "条件を満たす別の全域木の、最小の辺重み合計。"},
            {"name": "mst_edges", "format": "list[int]", "description": "最小全域木が選んだ入力辺の添字。"},
            {"name": "second_edges", "format": "list[int]", "description": "別の全域木が選んだ入力辺の添字。昇順。"},
            {"name": "added", "format": "int", "description": "最小全域木へ追加する入力辺の添字。"},
            {"name": "removed", "format": "int", "description": "最小全域木から取り除く入力辺の添字。"},
        ],
    },
    ("graph_flow/MaxFlow.py", None, "feasible_circulation"): {
        "description": "各有向辺のlower/upper境界と全頂点のflow保存則を満たすcirculationを構成する。",
        "argumentDescriptions": {"n": "頂点数。", "edges": "(source, target, lower, upper)を並べた有向辺列。0 <= lower <= upper。"},
        "returnFormat": "list[number] | None", "returnDescription": "実行可能ならedgesと同じ長さのflow。各flowは対応する境界内で、各頂点の流入量と流出量が等しい。存在しなければNone。",
    },
    ("graph_flow/MaxFlow.py", None, "max_flow_with_bounds"): {
        "description": "各有向辺のlower/upper境界を守るsourceからsinkへの最大flowを求める。",
        "argumentDescriptions": {"n": "頂点数。", "edges": "(from, to, lower, upper)を並べた有向辺列。", "source": "flowの始点。", "sink": "flowの終点。sourceと異なる頂点。"},
        "returnFormat": "tuple[number, list[number]] | None", "returnDescription": "実行可能なら(value, flows)。valueはsourceからsinkへの最大flow値、flowsは各入力辺を流す量。実行可能flowがなければNone。",
    },
})

CLASS_DETAILS_BY_SYMBOL.update({
    ("sequence_structure/RollbackArray.py", "RollbackArray"): {
        "description": "point assignment前の値をstackへ保存し、任意の過去snapshotまでLIFO順に巻き戻せる配列。",
        "constructorCreates": "valuesを現在値としてcopyする。setで更新し、snapshotで履歴位置を取得し、rollbackまたはundoで更新を取り消せる。",
        "argumentDescriptions": {"values": "初期値を並べた有限iterable。"},
    },
    ("ordered_set/DecrementalSet.py", "DecrementalSet"): {
        "description": "0以上size未満をすべて含む初期集合から、削除と前後要素検索だけを行うsuccessor DSU。",
        "constructorCreates": "全整数が生存する削除専用集合。discard後もnext・prevで指定値以上・以下の最も近い生存値を探せる。",
        "argumentDescriptions": {"size": "管理する非負整数の上端。初期要素は0以上size未満。"},
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("sequence_structure/RollbackArray.py", "RollbackArray", "get"): {"description": "現在のindex番目の値を返す。", "argumentDescriptions": {"index": "取得する配列index。"}, "returnFormat": "object", "returnDescription": "最後にsetされ、まだrollbackされていない現在値。"},
    ("sequence_structure/RollbackArray.py", "RollbackArray", "set"): {"description": "index番目をvalueへ変更し、変更前の値を履歴へ保存する。", "argumentDescriptions": {"index": "変更する配列index。", "value": "新しい値。"}, "returnFormat": "None", "returnDescription": "値は返さない。snapshot状態が1つ進む。"},
    ("sequence_structure/RollbackArray.py", "RollbackArray", "snapshot"): {"description": "現在の履歴位置をrollback用stateとして取得する。", "returnFormat": "int", "returnDescription": "0以上の履歴長。この値を後でrollbackへ渡すと現在状態まで戻せる。"},
    ("sequence_structure/RollbackArray.py", "RollbackArray", "undo"): {"description": "直前のsetを1回だけ取り消す。", "returnFormat": "None", "returnDescription": "値は返さない。履歴が空ならIndexError。"},
    ("sequence_structure/RollbackArray.py", "RollbackArray", "rollback"): {"description": "state取得後に行ったsetをすべて取り消す。", "argumentDescriptions": {"state": "以前snapshotで取得した、現在の履歴長以下の整数。"}, "returnFormat": "None", "returnDescription": "値は返さない。valuesと履歴位置をstate時点へ戻す。"},
    ("sequence_structure/RollbackArray.py", "RollbackArray", "tolist"): {"description": "現在値を新しいPython listとして返す。", "returnFormat": "list[object]", "returnDescription": "constructorとsetの現在状態をindex順にcopyしたlist。"},
    ("ordered_set/DecrementalSet.py", "DecrementalSet", "discard"): {"description": "valueが生存していれば集合から永久に削除する。", "argumentDescriptions": {"value": "削除する整数。管理範囲外も許す。"}, "returnFormat": "bool", "returnDescription": "今回削除したならTrue、既に削除済みまたは範囲外ならFalse。"},
    ("ordered_set/DecrementalSet.py", "DecrementalSet", "next"): {"description": "value以上で最小の生存要素を返す。", "argumentDescriptions": {"value": "検索下限。管理範囲外も許す。"}, "returnFormat": "int", "returnDescription": "該当する生存整数。存在しなければ-1。"},
    ("ordered_set/DecrementalSet.py", "DecrementalSet", "prev"): {"description": "value以下で最大の生存要素を返す。", "argumentDescriptions": {"value": "検索上限。管理範囲外も許す。"}, "returnFormat": "int", "returnDescription": "該当する生存整数。存在しなければ-1。"},
    ("ordered_set/DecrementalSet.py", "DecrementalSet", "tolist"): {"description": "現在生存する整数を昇順listで返す。", "returnFormat": "list[int]", "returnDescription": "discardされていない0以上size未満の整数を昇順に並べた新しいlist。"},
})

COMPLEXITY_BY_MODULE.update({
    "geometry/ClosestPair.py": {"closest_pair": "O(N log N) time、O(N) memory"},
    "geometry/PolygonMetrics.py": {"signed_doubled_area": "O(N) time、O(N) memory", "polygon_centroid": "O(N) time、O(N) memory", "pick_lattice_points": "O(N log C) time、O(N) memory（Cは辺の座標差の最大値）"},
    "string_sequence/EditDistance.py": {
        "edit_distance": "O(N ceil(M/w))時間・O(D ceil(M/w))空間。Nは長い方、Mは短い方、Dは短い列の異なる要素数、wは多倍長整数の内部桁のbit数。hash不能な要素ではO(NM)時間・O(M)空間",
        "edit_distance_bounded": "O(N min(M+1,K+1))時間・O(min(M+1,K+1))空間。K=limit、Nは長い方、Mは短い方",
        "edit_distance_with_path": "O(NM)時間・O(NM)空間",
    },
    "string_sequence/MinimumCyclicShift.py": {"minimum_cyclic_shift": "O(N) time、O(1) memory"},
    "string_sequence/LyndonFactorization.py": {"lyndon_factorization": "O(N) time、O(K) output memory（Kは因子数）"},
    "string_sequence/LongestCommonSubstring.py": {"longest_common_substring": "期待 O(N+M) time、O(N) memory（hash table操作を期待O(1)とする）"},
    "number_theory/DiscreteLog.py": {"discrete_log": "O(sqrt(modulus) log modulus) time、O(sqrt(modulus)) memory"},
    "graph/TournamentPath.py": {"tournament_hamiltonian_path": "O(V^2) time、O(V^2) memory（入力検証用setを含む）"},
    "sequence_structure/RollbackArray.py": {"RollbackArray": "構築 O(N) time・memory", "get": "O(1)", "set": "O(1)", "snapshot": "O(1)", "undo": "O(1)", "rollback": "取り消す更新数に比例", "tolist": "O(N)", "__len__": "O(1)", "__getitem__": "O(1)", "__str__": "O(N)", "__repr__": "O(N)"},
    "ordered_set/DecrementalSet.py": {"DecrementalSet": "構築 O(N) time・memory", "discard": "償却 O(alpha(N))", "next": "償却 O(alpha(N))", "prev": "償却 O(alpha(N))", "tolist": "O(K alpha(N))（Kは生存要素数）", "__contains__": "O(1)", "__len__": "O(1)", "__str__": "O(K alpha(N))", "__repr__": "O(K alpha(N))"},
    "combinatorics/SetPartitions.py": {"set_partitions": "全分割ではO(B_N * N) time、O(N) working memory（B_NはBell数、出力を除く）"},
    "graph_matching/BipartiteEdgeColoring.py": {"bipartite_edge_coloring": "O(V + E√V log(Δ + 1))時間、追加メモリ O(V + E)。Vは左右の頂点数の合計、Eは入力辺数、Δは最大次数"},
})

COMPLEXITY_BY_MODULE.update({
    "graph/TwoSAT.py": {**COMPLEXITY_BY_MODULE.get("graph/TwoSAT.py", {}), "add_variable": "O(1)", "add_at_most_one": "O(K) time・追加節・補助変数"},
    "graph_spanning/MinimumSpanningTree.py": {**COMPLEXITY_BY_MODULE.get("graph_spanning/MinimumSpanningTree.py", {}), "second_spanning_tree": "O((V+E) log V) time、O(V log V + E) memory"},
    "graph_flow/MaxFlow.py": {**COMPLEXITY_BY_MODULE.get("graph_flow/MaxFlow.py", {}), "feasible_circulation": "1回のmax-flowとO(V+E)", "max_flow_with_bounds": "2回のmax-flowとO(V+E)"},
})


# MASPyPy/libraryを参照候補として精査した第五バッチ。
SEARCH_TERMS_BY_MODULE.update({
    "geometry/PointInPolygon.py": ("点の内外判定", "point in polygon", "境界判定"),
    "geometry/MinkowskiSum.py": ("Minkowski和", "凸多角形の和", "polygon sum"),
    "geometry/MinimumEnclosingCircle.py": ("最小包含円", "minimum covering circle", "smallest enclosing circle"),
    "geometry/FurthestPair.py": ("最遠点対", "凸包直径", "rotating calipers"),
    "graph_matching/StableRoommates.py": ("安定ルームメイト", "stable roommates", "Irving algorithm"),
    "graph_enumeration/MaximalIndependentSets.py": ("極大独立集合列挙", "maximal independent set enumeration", "Moon Moser"),
    "graph_connectivity/BipartiteColoring.py": ("奇閉路", "odd cycle witness", "二部グラフ反例"),
    "combinatorics/DeBruijnSequence.py": ("de Bruijn列", "ド・ブラン列", "universal cycle"),
    "combinatorics/FactorialNumberSystem.py": ("Lehmer code", "階乗進法", "置換rank"),
    "number_theory/DigitFrequency.py": ("桁出現回数", "digit DP", "digit frequency"),
    "number_theory/PythagoreanTriples.py": ("ピタゴラス数", "直角三角形", "Berggren tree"),
    "optimization/AliensTrick.py": ("Alien DP", "Aliens trick", "Lagrangian relaxation", "ラグランジュ緩和"),
    "range_query/StaticRangeGroup.py": ("静的区間積", "prefix inverse", "group range query"),
})

MODULE_CAPABILITIES.update({
    "geometry/PointInPolygon.py": (
        "単純多角形に対する点を、内部・境界上・外部の3状態で判定できる。",
        "凸性や頂点の向きを仮定せず、凹多角形にもそのまま使える。",
    ),
    "geometry/MinkowskiSum.py": (
        "2つの凸多角形から、各多角形の点を1つずつ足して得られる集合の凸包を構築できる。",
        "strictな凸多角形では辺vectorを角度順にmergeし、頂点対を全列挙しない。",
    ),
    "geometry/MinimumEnclosingCircle.py": (
        "2次元点集合をすべて覆う半径最小の円について、中心と半径を求められる。",
        "円を決定する入力点のindexも返すため、結果の根拠を復元・検証できる。",
        "整数座標では、円周上の点を整数演算だけで厳密に判定できる。",
    ),
    "geometry/FurthestPair.py": (
        "2次元点集合からEuclidean距離が最大の2点を求められる。",
        "凸包とrotating calipersを使い、全点pairを調べず入力indexと距離の二乗を返す。",
    ),
    "graph_matching/StableRoommates.py": (
        "1つの集団の完全な希望順から、互いに今の相手より好むblocking pairが存在しないpair分けを求められる。",
        "stable solutionが存在しないinstanceもNoneとして判定できる。",
    ),
    "graph_enumeration/MaximalIndependentSets.py": (
        "無向グラフのすべての極大独立集合を、全subsetを走査せず重複なく列挙できる。",
        "結果をgeneratorで1件ずつ返すため、指数個の集合を一度にmemoryへ保持しない。",
    ),
    "graph_connectivity/BipartiteColoring.py": (
        "無向グラフが二部グラフでないとき、その反例となる奇cycleを1つ復元できる。",
        "二部グラフなら空listを返し、全連結成分を線形時間で調べる。",
    ),
    "combinatorics/DeBruijnSequence.py": (
        "指定alphabetの長さorderの列を、巡回部分列としてそれぞれ1回ずつ含むde Bruijn列を構築できる。",
        "再帰を使わないEuler tourとして生成し、binary以外のalphabetも扱える。",
    ),
    "combinatorics/FactorialNumberSystem.py": (
        "置換をLehmer codeへ変換し、Lehmer codeから元の置換を復元できる。",
        "0-indexed辞書順rankと置換も相互変換できる。",
    ),
    "number_theory/DigitFrequency.py": (
        "非負整数の半開区間を任意baseの標準表記で並べたとき、各digitが現れる総回数を数えられる。",
        "区間内の整数を列挙せず、桁位置ごとの周期をまとめて計算する。",
    ),
    "number_theory/PythagoreanTriples.py": (
        "斜辺が上限以下のPythagorean tripleを重複なくgeneratorで列挙できる。",
        "primitive tripleだけ、またはその正整数倍を含む全tripleを選べる。",
    ),
    "optimization/AliensTrick.py": (
        "選択個数に整数penaltyを加えた最適化oracleから、選択個数を固定した最適値を復元できる。",
        "penalty範囲を指数探索してから二分探索し、最小化と最大化の両方を扱う。",
        "count=targetの解がLagrangian relaxationで復元できる離散凸・離散凹な問題を対象にする。",
    ),
    "range_query/StaticRangeGroup.py": (
        "groupをなす静的な値列について、半開区間積をO(1)で取得できる。",
        "非可換groupでもprefix積の左逆元を使い、演算順序を保って区間積を返す。",
    ),
})

API_DETAILS_BY_SYMBOL.update({
    ("geometry/PointInPolygon.py", None, "point_location"): {
        "description": "単純多角形に対する点の位置を、内部・境界・外部の3値で判定する。",
        "argumentDescriptions": {
            "polygon": "多角形の頂点を周上の順に並べた(x, y)列。時計回り・反時計回りのどちらでもよく、始点を末尾へ重ねない。",
            "point": "判定する点(x, y)。",
        },
        "returnFormat": "int",
        "returnDescription": "pointがpolygonの内部なら1、辺または頂点上なら0、外部なら-1。空polygonでは-1。",
    },
    ("geometry/MinkowskiSum.py", None, "minkowski_sum"): {
        "description": "2つの凸多角形のMinkowski和を表すstrictな凸包を構築する。",
        "argumentDescriptions": {
            "first": "1個以上の頂点を周上の順に並べた凸多角形。向き、始点、末尾の始点重複、辺上の余分な頂点は正規化する。",
            "second": "firstと同じ形式のもう1つの凸多角形。",
        },
        "returnFormat": "list[tuple[number, number]]",
        "returnDescription": r"$\{a+b\mid a\in\mathrm{first}, b\in\mathrm{second}\}$ の凸包頂点を、辞書順最小点から反時計回りに並べた列。始点を末尾へ重ねず、一直線上の中間点を含まない。どちらかが空なら空list。",
    },
    ("geometry/MinimumEnclosingCircle.py", None, "minimum_enclosing_circle"): {
        "description": "入力点をすべて内部または境界に含む円のうち、半径が最小のものをrandomized incremental法で求める。",
        "argumentDescriptions": {
            "points": "1個以上の2次元点(x, y)の列。重複点を許す。",
            "seed": "処理順をshuffleする乱数seed。同じ入力とseedでは同じsupportを返す。",
        },
        "returnFormat": "tuple[tuple[float, float], float, tuple[int, ...]]",
        "returnDescription": "(center, radius, support)を返す。",
        "returnParts": (
            {"name": "center", "format": "tuple[float, float]", "description": "最小包含円の中心座標(x, y)。"},
            {"name": "radius", "format": "float", "description": "最小包含円の非負半径。"},
            {"name": "support", "format": "tuple[int, ...]", "description": "円を決定する1個から3個の入力点indexを昇順に並べたtuple。"},
        ),
    },
    ("geometry/MinimumEnclosingCircle.py", None, "minimum_enclosing_circle_boundary"): {
        "description": "整数座標の点集合の最小包含円を求め、各点が円周上にあるかを整数演算だけで判定する。",
        "argumentDescriptions": {
            "points": "1個以上の整数座標(x, y)の列。重複点を許す。",
            "seed": "処理順を並べ替える乱数seed。結果は変わらない。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "入力と同じ長さ・順序のlist。result[i]はpoints[i]が円周上なら1、円の内部なら0。円を決定する少数の点だけでなく、円周上の点をすべて含む。入力は変更しない。",
    },
    ("geometry/FurthestPair.py", None, "furthest_pair"): {
        "description": "入力点集合のEuclidean距離が最大となる2点を凸包とrotating calipersで求める。",
        "argumentDescriptions": {"points": "1個以上の2次元点(x, y)の列。重複点を許す。"},
        "returnFormat": "tuple[int, int, number]",
        "returnDescription": "(first, second, distance_squared)を返す。",
        "returnParts": (
            {"name": "first", "format": "int", "description": "距離最大pairの小さい方の入力index。"},
            {"name": "second", "format": "int", "description": "距離最大pairの大きい方の入力index。点が1個ならfirstと同じ。"},
            {"name": "distance_squared", "format": "number", "description": "2点間Euclidean距離の二乗。平方根を取らないため整数座標では整数。"},
        ),
    },
    ("graph_matching/StableRoommates.py", None, "stable_roommates"): {
        "description": "全員を2人pairへ分け、互いに現在のpartnerより相手を好む2人が存在しないstable matchingを求める。",
        "argumentDescriptions": {
            "preferences": "preferences[person]にperson以外の全員を好みが高い順に1回ずつ並べた、偶数人の厳密な希望順。",
        },
        "returnFormat": "list[int] | None",
        "returnDescription": "solutionがあれば人数と同じ長さのpartner。partner[person]はpair相手で、partner[partner[person]]=person。存在しない場合または人数が奇数ならNone。空入力では空list。",
    },
    ("graph_enumeration/MaximalIndependentSets.py", None, "maximal_independent_sets"): {
        "description": "これ以上どの頂点も追加できない独立集合をすべて重複なく生成する。最大cardinalityだけでなく、包含関係について極大な集合をすべて対象にする。",
        "argumentDescriptions": {
            "graph": "単純無向グラフの隣接list。各辺を両端のrowへ入れる。要素は行き先intまたは先頭要素が行き先のtuple。",
        },
        "returnFormat": "Iterator[list[int]]",
        "returnDescription": "極大独立集合を1件ずつ生成するiterator。各listは選んだ頂点番号を昇順に1回ずつ含む。空graphでは空集合を表す空listを1回生成する。",
    },
    ("graph_connectivity/BipartiteColoring.py", None, "find_odd_cycle"): {
        "description": "無向グラフを2色BFSし、同色を結ぶ辺が見つかったとき奇cycleを復元する。",
        "argumentDescriptions": {
            "graph": "無向グラフの隣接list。各辺を両端のrowへ入れる。要素は行き先intまたは先頭要素が行き先のtuple。self-loopを許す。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "奇cycleの異なる頂点を周上の順に並べた列。末尾から先頭にも辺がある。self-loopでは長さ1。graphが二部グラフなら空list。",
    },
    ("combinatorics/DeBruijnSequence.py", None, "de_bruijn"): {
        "description": "alphabet上の長さorderの列が巡回部分列としてちょうど1回ずつ現れるde Bruijn列を構築する。",
        "argumentDescriptions": {
            "order": "含めるwordの正の長さ。",
            "alphabet": "重複のないhash可能なsymbolの並び。既定値は(0, 1)。",
        },
        "returnFormat": "list[object]",
        "returnDescription": r"長さ $|\mathrm{alphabet}|^{\mathrm{order}}$ の巡回列。末尾の後を先頭へつないで長さorderのwindowを取ると、alphabet上の全wordが1回ずつ現れる。",
    },
    ("combinatorics/FactorialNumberSystem.py", None, "permutation_to_lehmer"): {
        "description": "0以上n未満の置換をLehmer codeへ変換する。",
        "argumentDescriptions": {"permutation": "0からn-1を1回ずつ含む置換。"},
        "returnFormat": "list[int]",
        "returnDescription": "置換と同じ長さのcode。code[i]はpermutation[i]より右にある、permutation[i]未満の値の個数で、0 <= code[i] < n-i。",
    },
    ("combinatorics/FactorialNumberSystem.py", None, "lehmer_to_permutation"): {
        "description": "Lehmer codeを0以上n未満の置換へ復元する。",
        "argumentDescriptions": {"code": "長さnで、各位置iが0 <= code[i] < n-iを満たす整数列。"},
        "returnFormat": "list[int]",
        "returnDescription": "codeが表す0からn-1の置換。permutation_to_lehmerへ渡すと元のcodeへ戻る。",
    },
    ("combinatorics/FactorialNumberSystem.py", None, "permutation_rank"): {
        "description": "置換が辞書順で何番目かを0-indexedで求める。",
        "argumentDescriptions": {"permutation": "0からn-1を1回ずつ含む置換。"},
        "returnFormat": "int",
        "returnDescription": "0以上n!未満の辞書順rank。",
    },
    ("combinatorics/FactorialNumberSystem.py", None, "unrank_permutation"): {
        "description": "指定sizeの置換を辞書順に並べたときのrank番目を復元する。",
        "argumentDescriptions": {"size": "置換の非負要素数。", "rank": "0以上size!未満の0-indexed辞書順順位。"},
        "returnFormat": "list[int]",
        "returnDescription": "0からsize-1を1回ずつ含む辞書順rank番目の置換。",
    },
    ("number_theory/DigitFrequency.py", None, "digit_frequency"): {
        "description": "半開整数区間の各整数をleading zeroなしのbase進表記にしたとき、各digitが現れる総回数を数える。整数0の表記はdigit 0を1個含む。",
        "argumentDescriptions": {"lower": "含める非負整数の下端。", "upper": "含めない上端。lower以上。", "base": "2以上の位取りの基数。"},
        "returnFormat": "list[int]",
        "returnDescription": "長さbaseのcounts。counts[digit]はlower <= value < upperの標準base進表記にdigitが現れる総回数。",
    },
    ("number_theory/PythagoreanTriples.py", None, "pythagorean_triples"): {
        "description": r"$a<b$、$a^2+b^2=c^2$、$c\le\mathrm{limit}$ を満たす正整数tripleをBerggren木から重複なく生成する。",
        "argumentDescriptions": {"limit": "斜辺cの非負上限。", "primitive_only": "Trueならgcd(a,b)=1のprimitive tripleだけ、Falseならその全正整数倍も生成する。"},
        "returnFormat": "Iterator[tuple[int, int, int]]",
        "returnDescription": "条件を満たす(a, b, c)を1件ずつ生成するiterator。順序はcの昇順とは限らないが、同じtripleは重複しない。",
    },
    ("optimization/AliensTrick.py", None, "aliens_trick"): {
        "description": "base_score + penalty * countの最適値を返すoracleを整数penaltyで呼び、countをtargetへ固定したbase_scoreを復元する。",
        "argumentDescriptions": {
            "target": "固定したい非負の選択個数。",
            "solve": "solve(penalty)が(penalized_score, count)を返すcallback。同値解では、minimize=Trueならpenalty増加に対してcountが非増加、Falseなら非減少になるよう一貫したtie処理をcallback側で行う。",
            "minimize": "Trueなら最小化、Falseなら最大化oracleとして扱う。",
            "max_abs_penalty": "bracket探索で許すpenalty絶対値の上限。targetを挟めなければValueError。",
        },
        "returnFormat": "tuple[number, int]",
        "returnDescription": "(base_score, penalty)を返す。",
        "returnParts": (
            {"name": "base_score", "format": "number", "description": "count=targetに固定した元の目的関数の最適値。"},
            {"name": "penalty", "format": "int", "description": "復元に使った整数penalty。solve(penalty)の値からpenalty * targetを除くとbase_scoreになるか、隣接penaltyのLagrangian boundとしてbase_scoreを作る。"},
        ),
    },
    ("range_query/StaticRangeGroup.py", "StaticRangeGroup", "prod"): {
        "description": "構築時の値列の半開区間積を元の順序で返す。",
        "argumentDescriptions": {"left": "含める左端。", "right": "含めない右端。left以上size以下。"},
        "returnFormat": "object",
        "returnDescription": "values[left]からvalues[right-1]までをopで左から順に結合したgroup要素。空区間ではidentity。",
    },
    ("range_query/StaticRangeGroup.py", "StaticRangeGroup", "prefix"): {
        "description": "構築時の値列の半開prefix積を返す。",
        "argumentDescriptions": {"right": "含めない右端。0以上size以下。"},
        "returnFormat": "object",
        "returnDescription": "values[0]からvalues[right-1]までをopで左から順に結合したgroup要素。right=0ではidentity。",
    },
})

CLASS_DETAILS_BY_SYMBOL[("range_query/StaticRangeGroup.py", "StaticRangeGroup")] = {
    "description": "静的なgroup要素列のprefix積を保存し、左prefixの逆元で半開区間積をO(1)取得する。",
    "constructorCreates": "valuesのprefix積を1回構築する。prod(left, right)で任意の半開区間積、prefix(right)で先頭からの積を取得できる。",
    "argumentDescriptions": {
        "values": "group要素の静的なiterable。",
        "op": "group演算op(first, second)。結合的でidentityとinverseに整合し、可換でなくてもよい。",
        "inverse": "group要素valueの両側逆元を返すcallback。",
        "identity": "opの単位元。",
    },
}

COMPLEXITY_BY_MODULE.update({
    "geometry/PointInPolygon.py": {"point_location": "O(N) time、O(1) memory"},
    "geometry/MinkowskiSum.py": {"minkowski_sum": "strictな凸入力ではO(N+M) time、O(N+M) memory。向き不整合・共線点を含む入力の正規化fallbackではO(N log N + M log M) time"},
    "geometry/MinimumEnclosingCircle.py": {
        "minimum_enclosing_circle": "期待 O(N) 時間、最悪 O(N^3) 時間、O(N) 領域",
        "minimum_enclosing_circle_boundary": "期待 O(N) 回、最悪 O(N^3) 回の整数演算、O(N) 個の点を保持。座標がB bitなら各演算はO(B) bit程度の整数上で行う",
    },
    "geometry/FurthestPair.py": {"furthest_pair": "O(N log N) time、O(N) memory"},
    "graph_matching/StableRoommates.py": {"stable_roommates": "O(N^2) time、O(N^2) memory"},
    "graph_enumeration/MaximalIndependentSets.py": {"maximal_independent_sets": "O(V * 3^(V/3) + E) time、O(V^2/W) working memory（出力を除く）"},
    "graph_connectivity/BipartiteColoring.py": {"find_odd_cycle": "O(V+E) time、O(V) memory"},
    "combinatorics/DeBruijnSequence.py": {"de_bruijn": "O(K^N) time、O(K^N) memory（Kはalphabet size、Nはorder）"},
    "combinatorics/FactorialNumberSystem.py": {
        "permutation_to_lehmer": "O(N log N) time、O(N) memory",
        "lehmer_to_permutation": "O(N log N) time、O(N) memory",
        "permutation_rank": "O(N log N) time、O(N) memory",
        "unrank_permutation": "O(N log N) time、O(N) memory",
    },
    "number_theory/DigitFrequency.py": {"digit_frequency": "O(base * log_base(upper+1)) time、O(base) memory"},
    "number_theory/PythagoreanTriples.py": {"pythagorean_triples": "primitive_only=Trueでは生成するprimitive triple数に比例、Falseでは出力triple数に比例するtime。O(log limit) DFS stack memory"},
    "optimization/AliensTrick.py": {"aliens_trick": "O(log P) 回のsolve呼び出し、O(1) extra memory（Pは探索したpenalty幅）"},
    "range_query/StaticRangeGroup.py": {
        "StaticRangeGroup": "構築 O(N) time、O(N) memory",
        "prod": "O(1)", "prefix": "O(1)",
    },
})


# MASPyPy/libraryを追加候補の参照元として精査した第四バッチ。
SEARCH_TERMS_BY_MODULE.update({
    "algorithm/OfflineSetIntersection.py": (
        "集合積", "共通要素数", "積集合", "共通部分", "offline set intersection",
    ),
    "optimization/SortedListsSelection.py": (
        "sorted lists selection", "k-way merge", "複数列k番目",
    ),
    "optimization/SortedMatrixSelection.py": (
        "sorted matrix kth", "Young tableau", "行列k番目",
    ),
    "graph/TransitiveReduction.py": (
        "推移簡約", "transitive reduction", "冗長辺削除",
    ),
    "graph_connectivity/Cactus.py": (
        "カクタス", "cactus graph", "サボテングラフ",
    ),
})

MODULE_CAPABILITIES.update({
    "algorithm/OfflineSetIntersection.py": (
        "集合列に対し、指定した 2 集合の共通部分の大きさをクエリ順に求める。",
    ),
    "optimization/SortedListsSelection.py": (
        "複数の昇順listを安定mergeしたときのk番目の値を、全要素をmergeせず求められる。",
        "先頭k要素が各listから何個ずつ選ばれるかを返し、そのまま各listのprefix境界として使える。",
    ),
    "optimization/SortedMatrixSelection.py": (
        "各row・各columnが昇順の整数行列について、全要素中のk番目の値を二分探索で求められる。",
        "先頭k要素が各rowから何個ずつ選ばれるかも返せる。同値はrow番号、次にcolumn番号が小さい方を先に扱う。",
    ),
    "graph/TransitiveReduction.py": (
        "DAGの到達可能性を変えずに、他のpathで代替できる冗長な有向辺をすべて取り除ける。",
        "結果を元と同じ頂点番号の隣接listとして返し、重複辺も1本へ正規化する。",
    ),
    "graph_connectivity/Cactus.py": (
        "単純無向グラフの各辺が高々1個の単純cycleに属するか判定できる。非連結グラフも扱う。",
        "cactusならcycleを入力edge ID列へ分解し、各辺がbridgeかどのcycleに属するかを取得できる。",
    ),
})

API_DETAILS_BY_SYMBOL.update({
    ("algorithm/OfflineSetIntersection.py", None, "intersection_sizes"): {
        "description": "各クエリ (i, j) に対して、集合 i と集合 j の共通部分の大きさを求める。",
        "argumentDescriptions": {
            "sets": "集合の列。同じ集合内の重複を除く。各要素はハッシュ可能な値。",
            "queries": "集合番号の組 (i, j) の列。同じ組や i = j も可。範囲外の番号は IndexError。",
        },
        "returnFormat": "list[int]",
        "returnDescription": r"`queries[q] = (i, j)` のとき、答えの第 q 要素は $\lvert S_i\cap S_j\rvert$。空のクエリ列には `[]` を返す。",
    },
    ("optimization/SortedListsSelection.py", None, "take"): {
        "description": "複数の昇順listを値、row番号、row内位置の順で安定mergeし、先頭k要素の出所を数える。",
        "argumentDescriptions": {
            "rows": "それぞれ昇順にsort済みで、lenとindex参照ができるsequenceの並び。空sequenceと重複値を許す。",
            "k": "merge後の先頭から選ぶ要素数。0以上、全要素数以下。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "rowsと同じ長さのcounts。counts[row]は先頭k要素にrows[row]のprefixが何個入るかを表し、sum(counts)=k。",
    },
    ("optimization/SortedListsSelection.py", None, "kth"): {
        "description": "複数の昇順listをmergeした列のk番目の値を、全体を構築せず求める。",
        "argumentDescriptions": {
            "rows": "それぞれ昇順にsort済みで、lenとindex参照ができるsequenceの並び。空sequenceと重複値を許す。",
            "k": "小さい方から数えた0-indexed順位。0以上、全要素数未満。",
        },
        "returnFormat": "object",
        "returnDescription": "全rowの要素を重複込みで昇順に並べたときの0-indexed k番目の値。入力要素をそのまま返す。",
    },
    ("optimization/SortedMatrixSelection.py", None, "take"): {
        "description": "各row・columnが昇順の整数行列で、小さい方からk要素が各rowから何個ずつ選ばれるか求める。",
        "argumentDescriptions": {
            "matrix": "全rowが同じ長さで、各rowと各columnが非減少の整数行列。空行列を許す。",
            "k": "全要素を昇順に並べたとき先頭から選ぶ個数。0以上、rows * columns以下。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "row数と同じ長さのcounts。counts[row]は選ばれた要素がそのrowのprefixに何個あるかを表す。同値ではrow番号、次にcolumn番号が小さい方を優先し、sum(counts)=k。",
    },
    ("optimization/SortedMatrixSelection.py", None, "kth"): {
        "description": "各row・columnが昇順の整数行列について、全要素中のk番目の値を求める。",
        "argumentDescriptions": {
            "matrix": "全rowが同じ長さで、各rowと各columnが非減少の整数行列。",
            "k": "小さい方から数えた0-indexed順位。0以上、rows * columns未満。",
        },
        "returnFormat": "int",
        "returnDescription": "行列の全要素を重複込みで昇順に並べたときの0-indexed k番目の整数。",
    },
    ("graph/TransitiveReduction.py", None, "transitive_reduction"): {
        "description": "DAGの全頂点対の到達可能性を保ったまま、他の有向pathで代替できる辺を削除する。",
        "argumentDescriptions": {
            "graph": "graph[u]に有向辺u→vの行き先v、または先頭要素がvのtupleを並べたDAGの隣接list。重複辺を許す。",
        },
        "returnFormat": "list[list[int]]",
        "returnDescription": "頂点数と同じ長さの隣接list reduced。reduced[u]には残す有向辺u→vの行き先vを並べる。元graphと到達可能性が同じで、各辺を1本でも除くとその性質が崩れる。",
    },
    ("graph_connectivity/Cactus.py", None, "decompose"): {
        "description": "単純無向グラフがcactusなら、単純cycleと各edgeの所属を入力edge IDで返す。cactusとは各辺が高々1個の単純cycleに属するグラフを指す。",
        "argumentDescriptions": {
            "vertex_count": "頂点数。頂点番号は0以上vertex_count未満。",
            "edges": "無向辺を(first, second)で並べた列。edge IDは入力順の0-indexed位置。self-loopと平行辺は単純グラフでないため不受理。",
        },
        "returnFormat": "tuple[list[list[int]], list[int]] | None",
        "returnDescription": "cactusなら(cycles, edge_cycle)、そうでなければNone。",
        "returnParts": (
            {
                "name": "cycles", "format": "list[list[int]]",
                "description": "各単純cycleを、その周上を一周する順に並べた入力edge IDのlistとして格納する。cycle同士でedge IDは重複しない。",
            },
            {
                "name": "edge_cycle", "format": "list[int]",
                "description": "edgesと同じ長さ。edge_cycle[e]は辺eが属するcyclesのindexで、cycleに属さないbridgeでは-1。",
            },
        ),
    },
    ("graph_connectivity/Cactus.py", None, "is_cactus"): {
        "description": "単純無向グラフの各辺が高々1個の単純cycleに属するか判定する。非連結グラフも全成分を調べる。",
        "argumentDescriptions": {
            "vertex_count": "頂点数。頂点番号は0以上vertex_count未満。",
            "edges": "無向辺を(first, second)で並べた列。self-loopまたは平行辺を含む場合はFalse。",
        },
        "returnFormat": "bool",
        "returnDescription": "入力が単純無向cactusならTrue、1本の辺が複数cycleに含まれるか単純グラフでなければFalse。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "algorithm/OfflineSetIntersection.py": {
        "intersection_sizes": "平均 O(N+T+Q+A log(A+1)+M√U+(M+U)⌈H/W⌉) 時間、O(N+T+Q+A⌈H/W⌉) 領域",
    },
    "optimization/SortedListsSelection.py": {
        "take": "O(R log(K+1) log R) time、O(R+log(K+1)) memory（Rはrow数、K=k）",
        "kth": "O(R log(K+2) log R) time、O(R+log(K+2)) memory（Rはrow数、K=k）",
    },
    "optimization/SortedMatrixSelection.py": {
        "kth": "O((R+C) log D) time、O(1) extra memory（D=max(matrix)-min(matrix)+1）",
        "take": "O((R+C) log D + R log C) time、O(R) memory（D=max(matrix)-min(matrix)+1）",
    },
    "graph/TransitiveReduction.py": {
        "transitive_reduction": "O(E log E + (V+E) ceil(V/W)) time、O(E+V ceil(V/W)) memory（Wは整数bitsetの処理幅）",
    },
    "graph_connectivity/Cactus.py": {
        "decompose": "O(V+E) time、O(V+E) memory",
        "is_cactus": "O(V+E) time、O(V+E) memory",
    },
})


# MASPyPy/libraryを参照して追加した到達可能性・DAG・次数列などのAPI。
SEARCH_TERMS_BY_MODULE.update({
    "graph_connectivity/Reachability.py": (
        "到達可能性", "offline reachability", "一括到達判定",
    ),
    "shortest_path/Top2Dijkstra.py": (
        "最近傍2点", "multi source dijkstra", "グラフVoronoi",
    ),
    "graph/DAGAntichain.py": (
        "最大反鎖", "maximum antichain", "Dilworth",
    ),
    "graph/DegreeSequence.py": (
        "次数列", "Erdos Gallai", "Havel Hakimi", "Gale Ryser", "二部グラフの構築", "行和", "列和", "0-1行列",
        "次数指定木", "最大直径",
    ),
    "tree/PruferCode.py": ("プリューファー列", "Pruefer", "木の全列挙", "ラベル付き木"),
    "algorithm/AllButOne.py": (
        "1要素除外積", "all but one products", "prefix suffix product",
    ),
})

MODULE_CAPABILITIES.update({
    "graph_connectivity/Reachability.py": (
        "有向グラフで、複数の(source, target)についてsourceからtargetへ到達できるかをまとめて判定できる。",
        "cycleを含むグラフをSCCへ縮約し、同じ始点成分のqueryを再利用して1回ずつDFSするより速く処理する。",
    ),
    "shortest_path/Top2Dijkstra.py": (
        "非負重みグラフの各頂点について、最も近いsourceと2番目に近い異なるsourceを距離つきで求められる。",
        "複数始点Dijkstraを2候補まで拡張し、sourceごとのDijkstraを個別には実行しない。辺重みを省略した隣接listは重み1として扱う。",
    ),
    "graph/DAGAntichain.py": (
        "DAGから、どちらから他方へも到達できない頂点を最大個数選べる。",
        "利用側で推移閉包や比較可能性graphを作らず、通常のDAG隣接listをそのまま渡せる。",
    ),
    "graph/DegreeSequence.py": (
        "各頂点の次数を指定して、自己ループも多重辺もない無向グラフを作る。",
        "指定した次数を満たす木の中から直径が最大のものを1つ作る。",
        "左右の次数を指定して二部グラフを作る。行和と列和を指定した0–1行列の構築にも使える。",
    ),
    "tree/PruferCode.py": (
        "木を整数列に変換し、隣接リストか辺の一覧に戻す。",
        "番号付きの木を重複なく全列挙する。",
    ),
    "algorithm/AllButOne.py": (
        "各位置について、その要素だけを除いた残り全要素の積をO(N)でまとめて求められる。",
        "可換性を仮定せず元の順序を保つため、文字列結合・行列積などにも使える。逆元や除算は不要。",
    ),
})

API_DETAILS_BY_SYMBOL.update({
    ("graph_connectivity/Reachability.py", None, "reachability"): {
        "description": "有向graphをSCCへ縮約し、複数の始点からの到達情報をbitsetでまとめて伝播する。",
        "argumentDescriptions": {
            "graph": "graph[v]にvから出る有向辺の行き先、または先頭要素が行き先のtupleを並べた隣接list。cycle・自己loop・平行辺を許す。",
            "queries": "判定する(source, target)を並べた列。source=targetは長さ0のpathで常に到達可能とする。",
        },
        "returnFormat": "list[bool]",
        "returnDescription": "queriesと同じ長さのresult。result[q]はqueries[q]のsourceからtargetへ有向辺を0本以上たどって到達できるときTrue。",
    },
    ("shortest_path/Top2Dijkstra.py", None, "top2_dijkstra"): {
        "description": "すべてのsourceから同時にDijkstraを行い、各頂点でsource番号が異なる上位2候補だけを残す。",
        "argumentDescriptions": {
            "graph": "非負重み有向辺を(to, weight)で並べた隣接list。整数toだけの要素は重み1として扱う。無向辺は両方向へ入れる。",
            "sources": "距離0から探索を始める頂点番号の列。重複は1個へまとめる。source番号そのものを候補の識別子にする。",
        },
        "returnFormat": "list[tuple[tuple[number, int], tuple[number, int]]]",
        "returnDescription": "頂点番号順のresult。result[v]は((d1, s1), (d2, s2))で、d1 <= d2、s1とs2は異なるsource番号。第2候補がなければ(d2, s2)は(inf, -1)、第1候補もなければ両方が(inf, -1)。同距離ではsource番号が小さい方を先にする。",
        "returnParts": (
            {
                "name": "nearest", "format": "tuple[number, int]",
                "description": "第1要素は最短距離、第2要素はその距離を与えるsource番号。同距離ならsource番号が小さい方を先にする。",
            },
            {
                "name": "second", "format": "tuple[number, int]",
                "description": "nearestと異なるsourceのうち次に近い(distance, source)。候補がなければ(inf, -1)。",
            },
        ),
    },
    ("graph/DAGAntichain.py", None, "maximum_antichain"): {
        "description": "DAGの到達関係を半順序とみなし、互いに比較不能な頂点からなる最大反鎖を1つ返す。",
        "argumentDescriptions": {
            "graph": "DAGの有向隣接list。要素は行き先、または先頭要素が行き先のtuple。辺u→vはuがvより前にある関係を表す。cycleがあればValueError。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "最大反鎖に選んだ頂点番号を昇順に並べた列。任意の異なる2頂点u, vについて、uからvにもvからuにも到達できない。",
    },
    ("tree/PruferCode.py", None, "prufer_encode"): {
        "description": "番号が最小の葉を繰り返し取り除き、その隣の頂点を記録する。",
        "argumentDescriptions": {
            "tree": "各辺を両方向に1回ずつ入れた隣接リスト。無向木でなければ `ValueError`。空のリストも可。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "葉を取り除いた順に、隣の頂点番号を並べた長さ N−2 の列。2頂点以下は `[]`。",
    },
    ("tree/PruferCode.py", None, "prufer_decode_edges"): {
        "description": "Prüfer 列から木を復元して、無向辺を1本ずつ返す。",
        "argumentDescriptions": {
            "code": "頂点番号を並べた長さ N−2 の列。番号の重複可。2頂点以下は空列。",
            "n": "頂点数 N。省略時は列の長さに2を足す。空列で0・1頂点を表すときは指定する。",
        },
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "葉を外す順に `(葉, 隣の頂点)` を並べ、最後に残った2頂点の辺を加えた N−1 本のリスト。1頂点以下では `[]`。",
    },
    ("tree/PruferCode.py", None, "prufer_decode"): {
        "description": "Prüfer 列から木の隣接リストを復元する。",
        "argumentDescriptions": {
            "code": "頂点番号を並べた長さ N−2 の列。番号の重複可。2頂点以下は空列。",
            "n": "頂点数 N。省略時は列の長さに2を足す。空列で0・1頂点を表すときは指定する。",
        },
        "returnFormat": "list[list[int]]",
        "returnDescription": "長さ N の隣接リスト。tree[v] は頂点 v と辺で結ばれた頂点の一覧で、昇順とは限らない。0頂点では `[]`、1頂点では `[[]]`。",
    },
    ("tree/PruferCode.py", None, "prufer_encode_extended"): {
        "description": "頂点数が2以下でも区別できるように、標準の Prüfer 列に末尾の番号を加える。",
        "argumentDescriptions": {
            "tree": "各辺を両方向に1回ずつ入れた隣接リスト。無向木でなければ `ValueError`。空のリストも可。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "標準の列の末尾に最大の頂点番号 N−1 を加えた列。0・1・2頂点では順に `[]`、`[0]`、`[1]`。",
    },
    ("tree/PruferCode.py", None, "prufer_decode_extended"): {
        "description": "末尾に最大の頂点番号を加えた拡張形式から木を復元する。",
        "argumentDescriptions": {
            "code": "`prufer_encode_extended` と同じ形式。標準の列に N−1 を付ける。0頂点は空列。",
        },
        "returnFormat": "list[list[int]]",
        "returnDescription": "長さ N の隣接リスト。tree[v] に v と辺で結ばれた頂点を並べる。`[]` は0頂点、`[0]` は1頂点の木に戻る。",
    },
    ("graph/DegreeSequence.py", None, "is_graphical"): {
        "description": "Erdős–Gallai条件により、指定した次数をもつ単純無向グラフが存在するか判定する。",
        "argumentDescriptions": {
            "degrees": "頂点番号順の非負整数列。degrees[v]を頂点vの希望次数とする。",
        },
        "returnFormat": "bool",
        "returnDescription": "自己ループや多重辺を使わずに全頂点の次数を満たせるならTrue。空列もTrue。",
    },
    ("graph/DegreeSequence.py", None, "realize"): {
        "description": "Havel–Hakimi法により、指定した次数列を実現する単純無向グラフを1つ構成する。",
        "argumentDescriptions": {
            "degrees": "頂点番号順の非負整数列。degrees[v]を頂点vの希望次数とする。",
        },
        "returnFormat": "list[tuple[int, int]] | None",
        "returnDescription": "無向辺を1本につき1組の `(u, v)` で表したリスト。構築不能なら `None`、辺が不要なら `[]`。辺の順序と向きは不定。",
    },
    ("graph/DegreeSequence.py", None, "realize_tree"): {
        "description": "全頂点の次数を満たし、最も離れた2頂点間の距離が最大になる木を1つ作る。",
        "argumentDescriptions": {
            "degrees": "頂点 v に接続する辺の本数を degrees[v] とする整数列。2頂点以上なら全て正で合計が 2N−2 のときだけ作れる。",
        },
        "returnFormat": "list[tuple[int, int]] | None",
        "returnDescription": "無向辺を1本ずつ `(u, v)` で表す長さ N−1 のリスト。辺の順序と向きは不定。1頂点の `[0]` には `[]`、空列や構築不能な次数列には `None` を返す。",
    },
    ("graph/DegreeSequence.py", None, "is_bigraphical"): {
        "description": "左右の次数を同時に満たす単純二部グラフが存在するか、辺を作らずに判定する。",
        "argumentDescriptions": {
            "left": "左の頂点ごとの次数。行列なら各行の1の個数。",
            "right": "右の頂点ごとの次数。行列なら各列の1の個数。",
        },
        "returnFormat": "bool",
        "returnDescription": "同じ組を2回使わずに左右の全ての次数を満たせるならTrue。左右の合計が一致するだけでは足りない。",
    },
    ("graph/DegreeSequence.py", None, "realize_bipartite"): {
        "description": "左右の次数を満たす単純二部グラフを1つ構成する。0–1行列を作る場合は1になる位置だけを返す。",
        "argumentDescriptions": {
            "left": "左の頂点ごとの次数。行列なら各行の1の個数。",
            "right": "右の頂点ごとの次数。行列なら各列の1の個数。",
        },
        "returnFormat": "list[tuple[int, int]] | None",
        "returnDescription": "各辺を左の番号と右の番号の組 `(i, j)` で表したリスト。左右の番号は独立なので `(0, 0)` も有効。構築不能なら `None`、辺が不要なら `[]`。",
    },
    ("algorithm/AllButOne.py", None, "all_but_one"): {
        "description": "prefix積とsuffix積を組み合わせ、各位置の要素だけを除いた積を除算なしで求める。",
        "argumentDescriptions": {
            "values": "積をとる順序つきの値の列。iteratorも受け取り、内部でlistにする。",
            "op": "2つの値を結合する結合的な演算op(left, right)。可換でなくてもよい。",
            "identity": "opの単位元。空のprefix・suffixと、要素が1個だけの入力の結果に使う。",
        },
        "returnFormat": "list[object]",
        "returnDescription": r"valuesと同じ長さのresult。result[i]は $\mathrm{values}[0]\mathbin{\mathrm{op}}\cdots\mathbin{\mathrm{values}[i-1]}\mathbin{\mathrm{op}}\mathrm{values}[i+1]\mathbin{\mathrm{op}}\cdots$ を元の順序で計算した値。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "graph_connectivity/Reachability.py": {
        "reachability": "O(V + E + (C + D) ceil(S / W) + Q) time、O(V + E + C + D + Q) memory（C, DはSCC縮約DAGの頂点・辺数、Sは異なる始点成分数、Wはbitsetの機械語幅）",
    },
    "shortest_path/Top2Dijkstra.py": {
        "top2_dijkstra": "O((V + E) log(V + E)) time、O(V + E) memory",
    },
    "graph/DAGAntichain.py": {
        "maximum_antichain": "O((V + E) ceil(V / W) + R sqrt(V)) time、O(V ceil(V / W) + R) memory（Rは到達可能な異なる頂点pair数、Wはbitsetの機械語幅）",
    },
    "tree/PruferCode.py": {
        "prufer_encode": "O(N) 時間・空間（Nは頂点数）",
        "prufer_decode_edges": "O(N) 時間・空間（Nは頂点数）",
        "prufer_decode": "O(N) 時間・空間（Nは頂点数）",
        "prufer_encode_extended": "O(N) 時間・空間（Nは頂点数）",
        "prufer_decode_extended": "O(N) 時間・空間（Nは頂点数）",
    },
    "graph/DegreeSequence.py": {
        "is_graphical": "O(N)（Nは頂点数）",
        "realize": "O(N + M)（Nは頂点数、Mは出力する辺数）",
        "realize_tree": "O(N) 時間・出力を含めて O(N) 空間（Nは頂点数）",
        "is_bigraphical": "O(L + R)（L, Rは左右の頂点数）",
        "realize_bipartite": "O(L + R + M)（L, Rは左右の頂点数、Mは出力する辺数）",
    },
    "algorithm/AllButOne.py": {
        "all_but_one": "op を 3N 回呼び出す。追加領域 O(N)",
    },
})

# Return contracts that cannot be reconstructed reliably from return
# expressions alone.  Keep concrete container shape and sentinel meaning here.
API_DETAILS_BY_SYMBOL.update({
    ("algorithm/Search.py", None, "binary_search_int"): {
        "argumentDescriptions": {
            "predicate": "両端の間で真偽が一度だけ切り替わる判定関数。",
            "false_value": "判定が偽になる整数。",
            "true_value": "判定が真になる整数。false_value より小さくてもよい。",
        },
        "returnFormat": "int",
        "returnDescription": "両端の間で判定が真になる整数のうち、false_value に最も近いもの。",
    },
    ("algorithm/Search.py", None, "binary_search_float"): {
        "argumentDescriptions": {
            "predicate": "両端の間で真偽が一度だけ切り替わる判定関数。",
            "false_value": "判定が偽になる実数。",
            "true_value": "判定が真になる実数。false_value より小さくてもよい。",
            "iterations": "二分する回数。0 なら初めの true_value を返す。",
        },
        "returnFormat": "float",
        "returnDescription": "指定回数だけ区間を絞った後の、判定が真になる側の端点。",
    },
    ("graph/CycleDetection.py", None, "find_cycle"): {
        "returnFormat": "tuple[list[int], list[int]]",
        "returnDescription": "閉路上の頂点列と、同じ順で閉路を構成するedge ID列。閉路がなければ([], [])。",
    },
    ("graph_enumeration/GraphCounting.py", None, "evaluate_polynomial"): {
        "returnFormat": "number",
        "returnDescription": "昇冪係数で与えた多項式をpointへ代入した値。",
    },
    ("linear_algebra/BlackBoxLinearAlgebra.py", None, "black_box_power"): {
        "returnFormat": "list[int]",
        "returnDescription": "operator^exponentをvectorへ作用させた、元と同じ長さのベクトル。",
    },
    ("linear_algebra/Matrix.py", None, "matrix_vector_multiply"): {
        "returnFormat": "list[int]",
        "returnDescription": "result[row]=sum(matrix[row][j]*vector[j]) mod modとなる行数長のベクトル。",
    },
    ("union_find/EnumerateUnionFind.py", "EnumerateUnionFind", "merge"): {
        "description": "2 頂点の成分を併合し、列挙用の巡回順をつなぐ。",
        "argumentDescriptions": {"first": "併合する頂点。", "second": "もう一方の頂点。"},
        "returnFormat": "int",
        "returnDescription": "大きい成分の代表元。同じ大きさなら first 側を選ぶ。同じ成分なら巡回順を変えずに現在の代表元を返す。",
    },
    ("union_find/EnumerateUnionFind.py", "EnumerateUnionFind", "members"): {
        "description": "指定した頂点と同じ成分に属する頂点だけを列挙する。",
        "argumentDescriptions": {"node": "列挙を始める頂点。0 以上 N 未満。"},
        "returnFormat": "list[int]",
        "returnDescription": "node を先頭に、巡回順で各頂点を 1 回ずつ並べた新しいリスト。順序は併合履歴で決まる。範囲外なら IndexError。",
    },
    ("union_find/PersistentUnionFind.py", "PersistentUnionFind", "unite"): {
        "returnFormat": "int",
        "returnDescription": "併合後に追加されたversion番号。既に同じ成分でも新versionを1つ追加する。",
    },
    ("union_find/RollbackUnionFind.py", "RollbackUnionFind", "add_value"): {
        "returnFormat": "number",
        "returnDescription": "deltaを加えた後の、xが属する連結成分の集約値。",
    },
    ("ordered_set/PersistentBinaryTrie.py", "PersistentBinaryTrie", "add"): {
        "returnFormat": "int",
        "returnDescription": "更新後に追加されたversion番号。元のversionは変更しない。",
    },
    ("ordered_set/PersistentBinaryTrie.py", "PersistentBinaryTrie", "discard"): {
        "returnFormat": "int",
        "returnDescription": "削除後に追加されたversion番号。存在数を超える分は削除しない。",
    },
    ("ordered_set/PersistentRBSTSet.py", "PersistentRBSTSet", "insert_root"): {
        "returnFormat": "int",
        "returnDescription": "keyを含む新しい永続木のroot node番号。既存rootは変更しない。",
    },
    ("ordered_set/PersistentRBSTSet.py", "PersistentRBSTSet", "insert"): {
        "returnFormat": "int", "returnDescription": "挿入後に追加されたversion番号。",
    },
    ("ordered_set/PersistentRBSTSet.py", "PersistentRBSTSet", "erase"): {
        "returnFormat": "int", "returnDescription": "削除後に追加されたversion番号。",
    },
    ("sequence_structure/ErasableHeap.py", "ErasableHeap", "pop"): {
        "returnFormat": "number", "returnDescription": "削除したheap先頭の値。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "pop"): {
        "returnFormat": "object", "returnDescription": "削除したindex位置の要素。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "prod"): {
        "description": "半開区間[left, right)の要素を現在の左から右の順にopで集約する。",
        "returnFormat": "object", "returnDescription": "区間内の順序を保った集約値。空区間はidentity。rightを省略すると列の末尾まで。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "apply"): {
        "description": "半開区間[left, right)の各要素へactionを適用する。",
        "returnFormat": "None", "returnDescription": "列を更新する。以降のget・prod・表示に作用後の値を反映する。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "reverse_range"): {
        "description": "半開区間[left, right)の並び順を逆にする。",
        "returnFormat": "None", "returnDescription": "区間の要素を反転し、以降の添字と区間積に反映する。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "appendleft"): {
        "description": "列の先頭へvalueを挿入する。",
        "returnFormat": "None", "returnDescription": "要素数が1増え、既存要素の添字が1ずつ増える。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "get"): {
        "description": "更新と反転を反映したindex番目の要素を返す。",
        "returnFormat": "object", "returnDescription": "現在の列のindex番目の値。負のindexは末尾から数える。範囲外ならIndexError。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "insert"): {
        "description": "index番目の要素の直前へvalueを挿入する。indexが列長なら末尾へ追加する。",
        "argumentDescriptions": {"index": "0以上、現在の列長以下の挿入位置。"},
        "returnFormat": "None", "returnDescription": "要素数が1増え、挿入位置以降の添字が1ずつ増える。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "append"): {
        "description": "列の末尾へvalueを追加する。",
        "returnFormat": "None", "returnDescription": "末尾に要素が1つ増える。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "to_list"): {
        "description": "現在の列を並び順にコピーして返す。",
        "returnFormat": "list[object]", "returnDescription": "遅延更新と反転を反映した列のコピー。返されたlistを変更しても本体は変わらない。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "__getitem__"): {
        "description": "現在のindex番目の要素を返す。",
        "returnFormat": "object", "returnDescription": "get(index)と同じ値。整数添字のみを受け付け、sliceは扱わない。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "__iter__"): {
        "description": "現在の列を先頭から列挙する。",
        "returnFormat": "iterator[object]", "returnDescription": "作成時にコピーした列を、先頭から順に1要素ずつ返すiterator。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "__str__"): {
        "returnFormat": "str", "returnDescription": "更新・反転後の列をlistの形式で表した文字列。",
    },
    ("sequence_structure/ImplicitTreap.py", "ImplicitTreap", "__repr__"): {
        "returnFormat": "str", "returnDescription": "ImplicitTreap([...])の形で現在の列を表した文字列。",
    },
    ("sequence_structure/PersistentArray.py", "PersistentArray", "update_root"): {
        "returnFormat": "int", "returnDescription": "更新後の永続配列を表すroot node番号。",
    },
    ("sequence_structure/PersistentArray.py", "PersistentArray", "set"): {
        "returnFormat": "int", "returnDescription": "更新後に追加されたversion番号。",
    },
    ("sequence_structure/SkewHeap.py", "SkewHeap", "push"): {
        "returnFormat": "int", "returnDescription": "新しいnodeをmeldした後のheap root番号。",
    },
    ("sequence_structure/SkewHeap.py", "SkewHeap", "pop"): {
        "returnFormat": "int", "returnDescription": "先頭nodeを除いた後のheap root番号。空なら-1。",
    },
    ("graph/CSRGraph.py", "CSRGraph", "from_adjacency"): {
        "returnFormat": "CSRGraph", "returnDescription": "入力隣接listと同じ辺を連続配列に格納したCSRGraph。",
    },
    ("shortest_path/KShortestPaths.py", "KShortestPathDirected", "add_edge"): {
        "returnFormat": "int", "returnDescription": "追加した辺の0-indexed edge ID。",
    },
    ("graph_connectivity/OnlineDynamicConnectivity.py", "OnlineDynamicConnectivity", "link"): {
        "returnFormat": "tuple[int, int]",
        "returnDescription": "新しく全域forestへ入った正規化済み辺(u,v)。多重辺・自己loop・既に連結なら(-1,-1)。",
    },
    ("graph_connectivity/TwoEdgeConnectedComponents.py", "TwoEdgeConnectedComponents", "add_edge"): {
        "returnFormat": "None", "returnDescription": "値は返さない。build前のgraphへ無向辺を追加する。",
    },
    ("graph_flow/MaxFlow.py", "MaxFlowGraph", "add_vertex"): {
        "returnFormat": "int", "returnDescription": "追加した頂点の0-indexed番号。",
    },
    ("graph_flow/MaxFlow.py", "MaxFlowGraph", "add_edge"): {
        "returnFormat": "int", "returnDescription": "追加した辺の0-indexed edge ID。",
    },
    ("graph_flow/MinCostBFlow.py", "MinCostBFlow", "add_edge"): {
        "returnFormat": "int", "returnDescription": "追加した辺の0-indexed edge ID。",
    },
    ("graph_flow/MinCostFlow.py", "MinCostFlowGraph", "add_edge"): {
        "returnFormat": "int", "returnDescription": "追加した辺の0-indexed edge ID。",
    },
    ("graph_flow/MinCostFlow.py", "MinCostFlowGraph", "flow"): {
        "returnFormat": "tuple[number, number]",
        "returnDescription": "(実際に流したflow量, その最小cost)。",
    },
    ("graph_spanning/MergeTree.py", "MergeTree", "restore"): {
        "returnFormat": "list[object]", "returnDescription": "arrangeで並べ替えた値を元の頂点番号順へ戻したlist。",
    },
    ("combinatorics/ArbitraryBinomial.py", "LargePrimeFactorial", "factorial"): {
        "returnFormat": "int", "returnDescription": "n!を構築時のmodで割った余り。0<=n<mod以外は0。",
    },
    ("rational/RationalFormalPowerSeries.py", "RationalFormalPowerSeries", "evaluate"): {
        "returnFormat": "Fraction", "returnDescription": "係数列を多項式としてpointへ代入した有理数。",
    },
    ("rational/RationalFormalPowerSeries.py", "RationalFormalPowerSeries", "power"): {
        "returnFormat": "RationalFormalPowerSeries",
        "returnDescription": "self^exponentをdegree項で打ち切った新しい有理FPS。",
    },
    ("algebra/FastPower.py", "FastPower", "__call__"): {
        "returnFormat": "int", "returnDescription": "前計算表で求めたbase^exponent mod mod。",
    },
    ("string/PrefixSubstringLCS.py", "PrefixSubstringLCS", "run"): {
        "returnFormat": "list[int]", "returnDescription": "登録したquery ID順のLCS長。",
    },
    ("optimization/RollbackMo.py", "RollbackMo", "add"): {
        "returnFormat": "int", "returnDescription": "追加したqueryの0-indexed ID。",
    },
    ("optimization/SlopeTrick.py", "WeightedSlopeTrick", "evaluate"): {
        "returnFormat": "number", "returnDescription": "保持する区分線形凸関数のpointにおける値。",
    },
    ("game/Nimber.py", "Nimber", "power"): {
        "description": "nim積を繰り返した累乗を二分累乗で求める。",
        "argumentDescriptions": {"exponent": "非負の整数指数。0なら1を返す。"},
        "returnFormat": "Nimber", "returnDescription": "nim積に関するselfのexponent乗。",
    },
    ("heuristic/LogTable.py", "LogTable", "__call__"): {
        "returnFormat": "float", "returnDescription": "周期表に保存したindex位置の対数近似値。",
    },
})

MODULE_CAPABILITIES["game/Nimber.py"] = (
    "64bit以下の非負整数のnim積を整数で求める。通常の整数積とは異なり、2と2のnim積は3。",
    "Nimberでは加減算をXORとして扱い、nim積に関する逆元・除算・累乗を計算できる。",
    "64bitの積は16bitの対数表を初回だけ作り、以後は表引きで計算する。",
)
CLASS_DETAILS_BY_SYMBOL[("game/Nimber.py", "Nimber")] = {
    "description": "加減算がXOR、乗算がnim積となる体の要素を表す。",
    "constructorCreates": "指定bit幅のnimber。演算子で加減乗除、powerで累乗、inverseで逆元を求め、intで整数表示を取り出せる。",
    "argumentDescriptions": {"value": "下位bits bitをnimberの整数表示として使う。", "bits": "8・16・32・64のいずれか。演算する相手と揃える。"},
}
CLASS_DETAILS_BY_SYMBOL[("game/Nimber.py", "NimberToField")] = {
    "description": "nimberの通常のbit表示と、指定したrootの累乗を基底とする係数bit列を相互変換する。",
    "constructorCreates": "field2nimberで係数bit列からnimberへ、nimber2fieldで逆向きに変換できる表。",
    "argumentDescriptions": {"primitive_root": "Nimberまたは64bit整数。1, root, ..., root^(bits-1)が基底を作る必要があり、作らなければValueError。"},
}
for _bits in (16, 32, 64):
    API_DETAILS_BY_SYMBOL[("game/Nimber.py", None, "nim_product" + str(_bits))] = {
        "description": str(_bits) + "bit以内の非負整数同士のnim積を求める。",
        "argumentDescriptions": {"first": "0以上2^" + str(_bits) + "未満。範囲検査は行わない。", "second": "firstと同じ範囲の非負整数。"},
        "returnFormat": "int", "returnDescription": str(_bits) + "bit以内のnim積。通常の整数積を剰余で丸めたものではない。",
    }
API_DETAILS_BY_SYMBOL[("game/Nimber.py", None, "nim_product")] = {
    "description": "指定bit幅に対応するnim積の関数を選んで計算する。",
    "argumentDescriptions": {"first": "指定幅以内の非負整数。", "second": "指定幅以内の非負整数。", "bits": "通常は8・16・32・64を指定。64を超えるとValueError。"},
    "returnFormat": "int", "returnDescription": "firstとsecondのnim積。0と任意の値の積は0、1との積は元の値。",
}
API_DETAILS_BY_SYMBOL[("game/Nimber.py", "Nimber", "inverse")] = {
    "description": "selfとのnim積が1になる逆元を求める。0ならZeroDivisionError。",
    "returnFormat": "Nimber", "returnDescription": "selfと同じbit幅の逆元。",
}
API_DETAILS_BY_SYMBOL[("game/Nimber.py", "NimberToField", "field2nimber")] = {
    "description": "rootの累乗に対する係数bit列をnimberへ変換する。",
    "argumentDescriptions": {"value": "bits bit以内の非負整数。bit iがroot^iの係数（0か1）。"},
    "returnFormat": "Nimber", "returnDescription": "valueの立っているbit iそれぞれのroot^iをXORしたnimber。",
}
API_DETAILS_BY_SYMBOL[("game/Nimber.py", "NimberToField", "nimber2field")] = {
    "description": "nimberをrootの累乗に対する係数bit列へ変換する。",
    "argumentDescriptions": {"value": "同じbit幅のNimber、またはbits bit以内の非負整数。"},
    "returnFormat": "int", "returnDescription": "bit iがroot^iの係数。field2nimberで元のnimberへ戻せる。",
}
COMPLEXITY_BY_MODULE["game/Nimber.py"] = {
    "nim_product16": "O(1)", "nim_product32": "O(1)",
    "nim_product64": "O(1)。初回の両引数が2以上の呼出しのみO(2^16)時間・領域の前計算を行う",
    "nim_product": "O(1)。32bitを超える積では初回のみO(2^16)時間・領域の前計算を行う",
    "Nimber": "O(1)", "power": "O(log(exponent+1))回のnim積。64bitでは表がなければO(2^16)の前計算も行う",
    "inverse": "O(bits)回のnim積。64bitでは表がなければO(2^16)の前計算も行う",
    "NimberToField": "O(bits²)回のbit演算とO(bits)回のnim積。64bitでは表がなければO(2^16)の前計算も行う",
    "field2nimber": "O(bits)", "nimber2field": "O(bits)",
    "__int__": "O(1)", "__eq__": "O(1)", "__add__": "O(1)",
    "__mul__": "O(1)。64bitでは表がなければO(2^16)時間・領域の前計算を行う",
    "__truediv__": "O(bits)回のnim積。64bitでは表がなければO(2^16)の前計算も行う",
}
API_DETAILS_BY_SYMBOL.update({
    ("game/Nimber.py", "Nimber", "__int__"): {
        "description": "nimberの整数表示を取り出す。",
        "returnFormat": "int", "returnDescription": "保持しているbits bit以内の非負整数。",
    },
    ("game/Nimber.py", "Nimber", "__eq__"): {
        "description": "同じ値を表すnimberか比較する。",
        "argumentDescriptions": {"other": "同じbit幅のNimber、または整数表示。"},
        "returnFormat": "bool", "returnDescription": "整数表示が一致すればTrue。異なるbit幅のNimberならValueError。",
    },
    ("game/Nimber.py", "Nimber", "__add__"): {
        "description": "整数表示のXORでnimberを加算する。",
        "argumentDescriptions": {"other": "同じbit幅のNimber、またはその幅以内の非負整数。"},
        "returnFormat": "Nimber", "returnDescription": "selfとotherのXORを表す、selfと同じbit幅のnimber。",
    },
    ("game/Nimber.py", "Nimber", "__mul__"): {
        "description": "nimber同士のnim積を計算する。",
        "argumentDescriptions": {"other": "同じbit幅のNimber、またはその幅以内の非負整数。"},
        "returnFormat": "Nimber", "returnDescription": "selfとotherのnim積を表す、selfと同じbit幅のnimber。",
    },
    ("game/Nimber.py", "Nimber", "__truediv__"): {
        "description": "otherの逆元とのnim積で除算する。0で割るとZeroDivisionError。",
        "argumentDescriptions": {"other": "同じbit幅のNimber、またはその幅以内の正整数。いずれも0以外。"},
        "returnFormat": "Nimber", "returnDescription": "otherとのnim積がselfになる、selfと同じbit幅のnimber。",
    },
})

# Public accessors whose meaning depends on their owning data structure.  Keep
# these contracts explicit so get/query/__getitem__ never fall back to a vague
# "stored value" description.
API_DETAILS_BY_SYMBOL.update({
    ("union_find/MonoidUnionFind.py", "MonoidUnionFind", "get"): {
        "description": "nodeが属する連結成分に保持しているmonoid集約値を返す。",
        "returnFormat": "object",
        "returnDescription": "同じ連結成分の初期値をmerge順にopでまとめた値。set後は設定した成分値。",
    },
    ("ordered_set/OrderedMap.py", "OrderedMap", "__getitem__"): {
        "description": "keyに対応する値を返す。未登録ならdefault_factory()の結果を登録して返す。",
        "returnFormat": "object",
        "returnDescription": "keyに登録された値。未登録だった場合は新しく登録したdefault_factory()の結果。",
    },
    ("ordered_set/OrderedMap.py", "OrderedMap", "get"): {
        "description": "keyに対応する値を、mapを変更せず取得する。",
        "returnFormat": "object",
        "returnDescription": "登録済みなら対応する値、未登録ならdefault。新しいkeyは追加しない。",
    },
    ("ordered_set/PointSetRangeFrequency.py", "PointSetRangeFrequency", "query"): {
        "description": "半開区間[left, right)にvalueが現れる回数を返す。",
        "returnFormat": "int",
        "returnDescription": "values[left:right]のうちvalueと等しい要素の個数。",
    },
    ("ordered_set/PointSetRangeFrequency.py", "PointSetRangeFrequency", "set"): {
        "description": "index番目の要素をvalueへ置き換える。",
        "returnFormat": "None", "returnDescription": "以降のqueryに更新後の出現回数を反映する。",
    },
    ("ordered_set/PointSetRangeFrequency.py", "PointSetRangeFrequency", "tolist"): {
        "description": "現在の列を添字順にコピーして返す。",
        "returnFormat": "list[object]", "returnDescription": "要素iが現在のi番目の値。返されたlistを変更しても本体は変わらない。",
    },
    ("ordered_set/PointSetRangeFrequency.py", "PointSetRangeFrequency", "__str__"): {
        "returnFormat": "str", "returnDescription": "更新後の列をlistの形式で表した文字列。",
    },
    ("ordered_set/PointSetRangeFrequency.py", "PointSetRangeFrequency", "__repr__"): {
        "returnFormat": "str", "returnDescription": "PointSetRangeFrequency([...])の形で現在の列を表した文字列。",
    },
    ("ordered_set/TopKSum.py", "TopKSum", "sum"): {
        "description": "現在のmultisetから選ばれる上位または下位k個の合計を返す。",
        "returnFormat": "number",
        "returnDescription": "largest=Trueなら大きい方、Falseなら小さい方から最大k個の和。要素数がk未満なら全要素の和。",
    },
    ("sequence_structure/SWAGDeque.py", "SWAGDeque", "fold"): {
        "description": "deque全体を左端から右端へopで畳み込む。",
        "returnFormat": "object",
        "returnDescription": "op(...op(a[0], a[1]), ... , a[-1])。空ならidentity。",
    },
    ("sequence_structure/SWAGQueue.py", "SWAGQueue", "fold"): {
        "description": "queue全体を先頭から末尾へopで畳み込む。",
        "returnFormat": "object",
        "returnDescription": "op(...op(a[0], a[1]), ... , a[-1])。空ならidentity。",
    },
    ("range_query/DisjointSparseTable.py", "DisjointSparseTable", "prod"): {
        "description": "非空の半開区間[l, r)を元の並び順でopにより畳み込む。",
        "returnFormat": "object",
        "returnDescription": "op(...op(values[l], values[l+1]), ... , values[r-1])。",
    },
    ("spatial_structure/SegmentTree2D.py", "SegmentTree2D", "get"): {
        "description": "指定したrow・columnの現在値を返す。",
        "returnFormat": "object",
        "returnDescription": "現在の2次元配列におけるvalues[row][column]。",
    },
    ("graph/CSRGraph.py", "CSRSCC", "__getitem__"): {
        "description": "vertexが属する強連結成分のIDを返す。",
        "returnFormat": "int",
        "returnDescription": "component[vertex]と同じ成分ID。このIDの頂点列はgroups[ID]。",
    },
    ("graph_connectivity/AdvancedConnectivity.py", "ThreeEdgeConnectedComponents", "__getitem__"): {
        "description": "vertexが属する三辺連結成分の番号を返す。",
        "returnFormat": "int",
        "returnDescription": "component[vertex]と同じ成分ID。このIDの頂点列はgroups[ID]。",
    },
    ("graph_connectivity/BiconnectedComponents.py", "BlockCutTree", "__getitem__"): {
        "description": "block-cut tree上のnodeに隣接するnode IDを返す。",
        "returnFormat": "list[int]",
        "returnDescription": "tree[node]と同じ隣接list。0以上articulation_count未満は関節点node、それ以降は二重頂点連結成分node。",
    },
    ("graph_connectivity/StronglyConnectedComponents.py", "SCC", "__getitem__"): {
        "description": "vertexが属する強連結成分のIDを返す。",
        "returnFormat": "int",
        "returnDescription": "component[vertex]と同じ成分ID。このIDの頂点列はgroups[ID]。",
    },
    ("graph_connectivity/TwoEdgeConnectedComponents.py", "TwoEdgeConnectedComponents", "__getitem__"): {
        "description": "vertexが属する2-edge-connected成分のIDを返す。",
        "returnFormat": "int",
        "returnDescription": "component[vertex]と同じ成分ID。このIDの頂点列はgroups[ID]。",
    },
    ("number_theory/MultiplicativeFunctions.py", "DirichletQuotientSeries", "__getitem__"): {
        "description": "quotient-seriesの内部indexに保存されたprefix値を返す。",
        "returnFormat": "number",
        "returnDescription": "data[key]。実際の引数xに対応する値はseries[series.index(x)]で取得する。",
    },
    ("number_theory/MultiplicativeFunctions.py", "EnumerateMultiplicativePrefixSum", "get"): {
        "description": "構築時に復元した乗法的関数fのprefix和をvalueで取得する。",
        "returnFormat": "number",
        "returnDescription": "S_f(value)=sum(1<=i<=value) f(i)。valueはN//iとして現れる商、またはsqrt(N)以下の整数。",
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode", "get"): {
        "description": "現在nodeが表す正の既約分数を返す。",
        "returnFormat": "tuple[int, int]",
        "returnDescription": "(numerator, denominator)。値はnumerator/denominatorで、両方とも正、gcdは1。",
    },
    ("tree/DynamicDiameter.py", "DynamicDiameter", "get"): {
        "description": "現在の辺重みに対する木の直径長と、その両端点を返す。",
        "returnFormat": "tuple[number, tuple[int, int]]",
        "returnDescription": "(distance, (first, second))。distanceはfirstからsecondまでの重み和。単一頂点なら距離0で両端は同じ頂点。",
    },
    ("tree/DynamicRerooting.py", "TopTree", "query"): {
        "description": "nodeを根とみなした連結木全体のrerooting DP値を返す。",
        "returnFormat": "object",
        "returnDescription": "vertex・compress・rake・add_edge・add_vertexで木全体を合成した、node根のDP値。",
    },
    ("tree/DynamicRerooting.py", "DynamicRerooting", "query"): {
        "description": "rootを根とみなした連結木全体のrerooting DP値を返す。",
        "returnFormat": "object",
        "returnDescription": "constructorへ渡した5つのDP callbackで木全体を合成した、root根のDP値。",
    },
    ("tree/Rerooting.py", "Rerooting", "__getitem__"): {
        "description": "vertexを根としたときの全方位tree DP結果を返す。",
        "returnFormat": "object",
        "returnDescription": "answer[vertex]と同じ値。全隣接部分木の寄与をmergeし、put_vertexを適用したDP値。",
    },
    ("tree/StaticTopTree.py", "DynamicTreeDP", "get"): {
        "description": "static top tree全体をvertex・compress・rakeで合成した現在値を返す。",
        "returnFormat": "object",
        "returnDescription": "top_tree_root clusterのDP値。setで変更したleaf値をすべて反映する。",
    },
    ("tree/StaticTopTree.py", "EdgeTopTreeDP", "get"): {
        "description": "全辺clusterをedge・compress・rakeで合成した現在値を返す。",
        "returnFormat": "object",
        "returnDescription": "top_tree_root clusterのedge-based DP値。updateした辺leafを反映する。",
    },
    ("tree/StaticTopTree.py", "DynamicRerootingDP", "get"): {
        "description": "vertexを根とみなしたstatic tree全体のDP値を返す。",
        "returnFormat": "object",
        "returnDescription": "rake_forward・rake_backward・compressで全clusterをvertex向きに合成した値。",
    },
    ("tree/StaticTopTree.py", "VertexTopTreeDP", "get"): {
        "description": "全頂点clusterを指定したDP callbackで合成した現在値を返す。",
        "returnFormat": "object",
        "returnDescription": "top_tree_rootのvertex-based path DP値。updateした頂点値を反映する。",
    },
    ("optimization/LineContainer.py", "LineContainer", "query"): {
        "description": "追加済みの全直線をpointで評価した最小値または最大値を返す。",
        "returnFormat": "number",
        "returnDescription": "minimize=Trueならmin(a*point+b)、Falseならmax(a*point+b)。直線がなければ符号付きの無限大sentinel。",
    },
    ("optimization/MonotoneConvexHullTrick.py", "MonotoneConvexHullTrick", "query"): {
        "description": "追加済みの全直線をpointで評価した最小値または最大値を返す。",
        "returnFormat": "number",
        "returnDescription": "minimize=Trueならmin(a*point+b)、Falseならmax(a*point+b)。空ならValueError。",
    },
    ("game/ImpartialGameSolver.py", "ImpartialGameSolver", "get"): {
        "description": "boardから始まる有限不偏ゲームのGrundy数を返す。",
        "returnFormat": "int",
        "returnDescription": "遷移先のGrundy数集合に含まれない最小の非負整数。0なら後手必勝、非0なら先手必勝。",
    },
    ("game/PartisanGameSolver.py", "PartisanGameSolver", "get"): {
        "description": "gameから始まるshort numeric partisan gameの値を返す。",
        "returnFormat": "SurrealNumber",
        "returnDescription": "全てのleft optionより大きく、全てのright optionより小さい最も単純なdyadic有理数。",
    },
    ("heuristic/TopK.py", "TopK", "get"): {
        "description": "hash keyごとの最良値から、小さい方count件を昇順で返す。",
        "returnFormat": "list[object]",
        "returnDescription": "長さmin(count, 異なるhash key数)の昇順list。同じhash keyでは比較上最小のvalueだけを残す。",
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("convolution/MultidimensionalDFT.py", None, "multidimensional_dft"): {
        "description": "各軸の1の累乗根で多項式を評価する。inverse=Trueなら正規化した逆変換を行う。",
        "argumentDescriptions": {
            "values": "長さproduct(base)の係数列。base[0]の指数が最も速く変化する並び。",
            "base": "各軸の長さ。すべて正で、mod-1の約数であること。空なら定数1個。",
            "inverse": "Trueなら変換値から係数列へ戻す。",
            "mod": "係数の法となる素数。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "入力と同じ長さ・軸順の新しいlist。順変換では各軸の原始base[i]乗根の累乗点での評価値、逆変換では元の係数をmodで割った余り。入力は変更しない。",
    },
    ("convolution/MultidimensionalDFT.py", None, "multivariate_circular_convolution"): {
        "description": "二つの多変数多項式を掛け、各軸の指数をbase[i]で割った余りへ折り返す。",
        "argumentDescriptions": {
            "first": "長さproduct(base)の係数列。base[0]の指数が最も速く変化する並び。",
            "second": "firstと同じ長さ・軸順の係数列。",
            "base": "各軸の長さ。すべて正で、mod-1の約数であること。空なら定数同士の積。",
            "mod": "係数の法となる素数。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さproduct(base)の積の係数列。各軸で指数の和をbase[i]で割った余りが一致する項の積を足し、modで割った余りを入れる。入力と同じ軸順で、入力は変更しない。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "convolution/ChirpZ.py": {
        "chirp_z": "O(M(N+C)) modular operations（Nは係数数、Cは評価点数）",
    },
    "convolution/MultidimensionalDFT.py": {
        "multidimensional_dft": "O(S * sum(log(base[i]+1)) + sqrt(p) + g*log²(p))時間・O(S+D)領域。S=product(base)、D=len(base)、p=mod、gは最小の原始根。後ろの2項は原始根探索",
        "multivariate_circular_convolution": "O(S * sum(log(base[i]+1)) + sqrt(p) + g*log²(p))時間・O(S+D)領域。S=product(base)、D=len(base)、p=mod、gは最小の原始根。後ろの2項は原始根探索",
    },
    "convolution/MultivariateMultiplication.py": {
        "multivariate_multiplication": "2変数はO(N log(N+1))時間・O(N)領域。一般にはO(D*N log(N+1)+D²*N)時間・O(D*N)領域。N=product(base)、Dはbase[i]>1の変数数",
    },
    "fps/CircularSeries.py": {"circular_series": "O(M(N)) modular operations"},
    "fps/CompositeExponential.py": {
        "composite_exponential": "O(M(N) log P) modular operations（Pは入力係数数）",
        "composite_exponential_scaled": "O(M(N) log P) modular operations",
        "inverse_composite_exponential": "O(M(N) log N) modular operations",
    },
    "fps/DualFormalPowerSeries.py": {
        "deg": "O(1)", "get": "O(N)",
        "__add__": "O(N)", "__sub__": "O(N)", "__rsub__": "O(N)",
        "__neg__": "O(N)", "__mul__": "O(M(N)) modular operations",
        "__lshift__": "O(N+shift)",
    },
    "fps/EulerTransform.py": {"euler_transform": "O(M(N)) modular operations"},
    "fps/FPSFraction.py": {
        "__add__": "3回の多項式乗算 + O(N)", "__neg__": "O(N)",
        "__sub__": "3回の多項式乗算 + O(N)",
        "__rsub__": "3回の多項式乗算 + O(N)",
        "__mul__": "2回の多項式乗算", "__truediv__": "2回の多項式乗算",
        "inverse": "O(N)", "shrink": "O(N)",
    },
    "fps/SparseFormalPowerSeries.py": {
        "sparse_inverse": "O(L + N(K+1) + log mod)（Lは入力長、Nは出力長、Kは非零項数）",
        "sparse_divide": "O(L + N(K+1) + log mod)（Lは分母の長さ、Nは出力長、Kは分母の非零項数）",
        "sparse_exponential": "O(L + N(K+1) + log mod)（Lは入力長、Nは出力長、Kは非零項数）",
        "sparse_logarithm": "O(L + N(K+1) + log mod)（Lは入力長、Nは出力長、Kは非零項数）",
        "sparse_power": "O(L + N(K+1) + log mod + log(|exponent|+1))（Lは入力長、Nは出力長、Kは入力の非零項数）",
    },
    "fps/SumOfRationals.py": {
        "sum_of_rationals": "O(M(N) log K) modular operations（Kは分数数、Nは最終次数）",
    },
    "polynomial/GeometricMultipointEvaluation.py": {
        "multipoint_evaluation_geometric": "O(M(N+C)) modular operations",
        "interpolate_geometric": "O(M(N) log N) modular operations",
    },
    "polynomial/PartialFractionDistinct.py": {
        "partial_fraction_distinct": "O(M(N) log N) modular operations",
    },
    "polynomial/PolynomialExponentialSum.py": {
        "limit_sum_polynomial_exponential": "O(M(N)) modular operations",
        "sum_polynomial_exponential": "O(M(N)) modular operations",
    },
    "polynomial/PolynomialGCD.py": {
        "polynomial_monic": "O(N)",
        "polynomial_gcd": "O(M(N) log N) modular operations（Half-GCD法）",
        "polynomial_extended_gcd": "O(M(N) log N) modular operations（Half-GCD法）",
    },
    "polynomial/PolynomialModularPower.py": {
        "polynomial_inverse_mod": "polynomial_extended_gcd(N) + polynomial division",
        "polynomial_pow_mod": "O(M(N) log exponent) modular operations",
    },
    "polynomial/PolynomialPrefixSum.py": {
        "polynomial_prefix_sum": "O(M(N)) modular operations",
    },
    "polynomial/PolynomialResultant.py": {
        "polynomial_resultant": "O(M(N) log N) modular operations（Half-GCD法）",
    },
    "polynomial/PolynomialRoots.py": {
        "polynomial_roots": "期待 O(M(N) log N log mod)、小さいmodでは O(N*mod)",
    },
    "polynomial/PowerEnumerate.py": {
        "power_inner_product_enumerate": "O(M(N) log N + M(C)) modular operations",
        "power_coefficient_enumerate": "O(M(N) log N + M(C)) modular operations",
    },
    "polynomial/PrefixSumPolynomial.py": {
        "prefix_sum_polynomial": "O(M(N)) modular operations",
    },
    "polynomial/ProductGeometricSubstitutions.py": {
        "product_geometric_substitutions": "O(M(N) log count) modular operations",
    },
})

COMPLEXITY_BY_MODULE.update({
    "combinatorial_series/BellNumbers.py": {
        "bell_numbers": "O(M(N)) modular operations",
    },
    "combinatorial_series/BernoulliNumbers.py": {
        "bernoulli_numbers": "O(M(N)) modular operations",
    },
    "combinatorial_series/DerangementNumbers.py": {
        "derangement_numbers": "O(N)",
    },
    "combinatorial_series/PartitionNumbers.py": {
        "partition_numbers": "O(M(N)) modular operations",
    },
    "combinatorial_series/PascalTransform.py": {
        "pascal_transform": "O(M(N)) modular operations",
    },
    "combinatorial_series/PolynomialMobiusTransform.py": {
        "polynomial_mobius_transform": "fps_compose(N) + O(M(N)) modular operations",
    },
    "combinatorial_series/PowerSums.py": {
        "power_sums": "O(M(K) log N) modular operations（K=max_exponent+1）",
        "prefix_sum_powers": "O(M(K)) modular operations",
    },
    "combinatorial_series/StirlingNumbers.py": {
        "stirling_first_row": "O(M(n))（n=order+1。M(l)は長さlの畳み込みの計算量）",
        "stirling_second_row": "O(M(n) + n log n)（n=order+1。M(l)は長さlの畳み込みの計算量）",
        "stirling_first_column": "O(n + M(n-k+1))（n=upper、k=column。M(l)は長さlの畳み込みの計算量。k≤2はO(n)）",
        "stirling_second_column": "O(n + M(n-k+1))（n=upper、k=column。M(l)は長さlの畳み込みの計算量。k≤2はO(n)）",
    },
})

COMPLEXITY_BY_MODULE.update({
    "tree/AuxiliaryTree.py": {
        "get": "O(K log K) + O(K) 回のLCA呼び出し（Kは指定頂点数）",
    },
    "tree/EulerTour.py": {
        "EulerTour": "O(N) 時間・空間", "__len__": "O(1)",
        "idx": "O(1)", "lca": "O(1)", "distance": "O(1)",
        "node_intervals": "O(1)", "edge_intervals": "O(1)",
        "subtree_interval": "O(1)",
    },
    "tree/InclusionTree.py": {"inclusion_tree": "O(N log N)"},
    "tree/ProcessOfMergingTree.py": {"process_of_merging_tree": "O(N alpha(N))"},
    "tree/RootedTree.py": {"rooted_tree": "O(V+E)", "inverse_tree": "O(V)"},
    "optimization/GoldenSectionSearch.py": {
        "golden_section_search": "O(iterations) function evaluations",
    },
    "optimization/KnapsackBranchAndBound.py": {
        "knapsack_branch_and_bound": "最悪 O(2^N)、各nodeの上界評価は O(1) amortized",
    },
    "optimization/LineContainer.py": {
        "add_line": "償却 O(log N)", "query": "O(log N)",
    },
    "optimization/MaximalRectangle.py": {
        "maximal_rectangle": "O(HW)", "maximal_rectangle_binary": "O(HW)",
    },
    "optimization/MongeShortestPaths.py": {
        "monge_shortest_paths": "O(N log N) cost呼び出し",
        "monge_d_edge_shortest_path": "整数重み: O(N log N min(k, log(2+NW)))、integer=False: O(k N log N) 回のcost呼び出し。領域O(N)。N=target、k=edge_count、Wは辺重みの絶対値の最大値。k=1はO(1)、k=2またはNはO(N)",
        "enumerate_monge_d_edge_shortest_paths": "O(N^2 log N) 回のcost呼び出し、O(N) 領域。N=target",
    },
    "optimization/MonotoneConvexHullTrick.py": {
        "add_line": "償却 O(1)", "query": "償却 O(1)（xが単調な場合）",
    },
    "optimization/MonotoneMinima.py": {
        "monotone_minima": "O(columns*log(rows+1)+rows) 回のcompare呼び出し",
    },
    "optimization/RollbackMo.py": {
        "add": "O(1)",
        "run": "O((N+Q)*sqrt(Q)) insert呼び出し + O(Q) snapshot/rollback/output呼び出し",
    },
    "game/GrundyNumbers.py": {
        "grundy_numbers": "O(V+E)", "mex": "O(N)",
    },
    "game/ImpartialGameSolver.py": {
        "get": "未計算の到達stateをS、遷移をEとして O(S+E)。optionsは各stateに1回",
        "get_sum": "O(K) + 未計算stateの探索cost",
        "get_best_move": "O(outdegree(game)) options確認 + 未計算stateの探索cost",
    },
    "game/PartisanGameSolver.py": {
        "get": "未計算の到達stateをS、遷移をEとして O(S+E)。optionsは各stateに1回",
    },
    "game/SurrealNumber.py": {
        "reduce_surreal": "O(E) dyadic比較（Eは必要となる2冪分母の指数）",
        "p": "O(1)", "q": "O(1)",
        "__add__": "O(B) bit time", "__sub__": "O(B) bit time",
        "__neg__": "O(B) bit time", "__lt__": "O(B) bit time",
        "__le__": "O(B) bit time", "__gt__": "O(B) bit time",
        "__ge__": "O(B) bit time", "__eq__": "O(B) bit time",
        "__hash__": "O(B) bit time", "__repr__": "O(B)",
        "children": "O(B) bit time", "larger": "O(B) bit time",
        "smaller": "O(B) bit time",
        "between": "O(E) dyadic比較（Bは分子bit長、Eは選ばれる分母指数）",
    },
    "heuristic/LogTable.py": {"__call__": "O(1)"},
    "heuristic/MultiArmedBandit.py": {
        "play": "O(K)", "reward": "O(1)", "best": "O(K)（Kはarm数）",
    },
    "heuristic/SimulatedAnnealing.py": {
        "SimulatedAnnealing.run": "O(iterations) propose/score/random呼び出し",
        "SAManager.run": "O(iterations) update呼び出し",
    },
    "heuristic/TopK.py": {
        "insert": "償却 O(log K)", "normalize": "O(N log N)",
        "get": "O(K)",
    },
})

COMPLEXITY_BY_MODULE.update({
    "graph_matching/DAGMinimumPathCover.py": {
        "dag_minimum_path_cover": "O(E sqrt(V) + V+E)",
    },
    "graph_matching/GeneralMatching.py": {
        "GeneralMatching": "O(VE)", "pairs": "O(V)",
    },
    "graph_matching/Hungarian.py": {
        name: "最悪 O(R²C) 時間、追加 O(R+C) 領域。R は行数、C は列数"
        for name in ("hungarian", "hungarian_max")
    },
    "graph_spanning/MinimumSteinerTree.py": {
        "steiner_tree_dp": "O(3^K V + 2^K (V+E) log V)（Kはterminal数）",
    },
    "graph_enumeration/ChromaticNumber.py": {
        "chromatic_number_from_edges": "O(V 2^V)",
    },
    "graph_enumeration/HeldKarp.py": {"held_karp_cycle": "O(V^2 2^V)"},
    "graph_enumeration/MaximumIndependentSet.py": {
        "maximum_independent_set_mask": "最悪 O(2^V)",
        "maximum_independent_set": "最悪 O(2^V + V)",
        "maximum_weight_independent_set": "最悪 O(2^V)",
    },
    "number_theory/FloorSum.py": {
        "floor_sum": "O(log(modulus+1)) 回の整数演算",
        "mod_affine_range_count": "O(log(modulus+1)) 回の整数演算",
    },
    "number_theory/GaussianInteger.py": {
        "gaussian_gcd": "O(log min(norm(first), norm(second))) 回のGaussian整数除算",
        "x": "O(1)", "y": "O(1)",
        "norm": "O(M(B)) bit time", "conjugate": "O(1)",
        "__add__": "O(B) bit time", "__sub__": "O(B) bit time",
        "__neg__": "O(B) bit time", "__mul__": "O(M(B)) bit time",
        "__eq__": "O(B) bit time", "__repr__": "O(B)",
        "__pow__": "O(log exponent) Gaussian整数乗算",
        "__floordiv__": "O(M(B)) bit time", "__mod__": "O(M(B)) bit time（Bは成分のbit長）",
    },
    "number_theory/IntegerArithmetic.py": {
        "gcd": "O(log min(|first|,|second|)) 回の整数剰余",
        "lcm": "O(log min(|first|,|second|)) 回の整数剰余",
        "extended_gcd": "O(log min(|first|,|second|)) 回の整数剰余",
        "inverse_mod": "O(log modulus) 回の整数剰余",
        "inverse_table": "O(limit)",
    },
    "number_theory/IntegerDivision.py": {
        "floor_div": "O(1) 回の整数除算", "ceil_div": "O(1) 回の整数除算",
        "strict_floor_div": "O(1) 回の整数除算", "strict_ceil_div": "O(1) 回の整数除算",
    },
    "number_theory/QuadraticEquationMod.py": {
        "quadratic_equation_mod": "期待 O(log^2 p) modular multiplications（Tonelli--Shanksを含む）",
    },
    "number_theory/TetrationMod.py": {
        "tetration_mod": "法のEuler-phi連鎖ごとの因数分解 + O(log modulus) modular multiplications",
    },
    "number_theory/TwoSquareRepresentations.py": {
        "two_square_representations": "期待 O(N^(1/4) log N + R)（Rは出力数）",
    },
    "combinatorics/FloatBinomial.py": {
        "logfac": "O(1)", "logfinv": "O(1)",
        "logC": "O(1)", "logP": "O(1)",
    },
    "combinatorics/GrayCode.py": {
        "gray_code": "O(1) Python integer operations",
        "inverse_gray_code": "O(log value) shifts/xors",
    },
    "combinatorics/PisanoPeriod.py": {
        "pisano_prime": "因数分解 + O(tau(C) log C) modular operations（Cはp-1または2(p+1)）",
        "pisano_period": "modulusと各候補周期の因数分解cost",
    },
    "combinatorics/QBinomial.py": {
        "QBinomial": "O(maximum) modular multiplications + 1 modular inverse",
        "C": "math.comb(floor(n/order), floor(k/order))のcost + O(1) modular operations",
    },
    "combinatorics/RationalBinomial.py": {
        "fac": "O(1)", "finv": "O(1)", "inv": "O(1)",
        "C": "O(1)", "P": "O(1)", "H": "O(1)",
        "multinomial": "O(K)（Kはparts数）",
    },
    "linear_algebra/Semiring.py": {
        "semiring_matrix_multiply": "H*D*W回ずつのmultiply/add呼び出し",
        "semiring_matrix_power": "O(N^3 log exponent) 回のmultiply/add呼び出し",
        "semiring_linear_recurrence": "O(K^2 log index) 回のmultiply/add呼び出し",
        "__add__": "addを1回呼び出す", "__mul__": "multiplyを1回呼び出す",
        "__eq__": "保持値の比較を1回行う",
    },
    "linear_algebra/XorBasis.py": {
        "insert": "O(B)", "contains": "O(B)", "kth_smallest": "O(B^2)",
        "maximum": "O(B)", "minimum": "O(B)", "xor_kth": "O(B^2)",
        "rank": "O(1)（Bは管理値のbit幅）",
    },
    "rational/Digamma.py": {"digamma": "O(max(0, threshold-x)) scalar steps"},
    "rational/InverseSum.py": {"inverse_sum": "O(sqrt(N))"},
    "rational/RationalNumberSearch.py": {
        "has_next": "O(1)", "get_next": "O(1)", "give": "O(1)",
    },
    "rational/SternBrocotNode.py": {
        "get": "O(1)", "lower_bound": "O(1)", "upper_bound": "O(1)",
        "depth": "O(R)（Rはrun-length path長）",
        "go_left": "償却 O(1)", "go_right": "償却 O(1)",
        "go_parent": "O(number of removed runs)", "lca": "O(min(R1,R2))",
    },
    "algebra/Affine.py": {
        "__call__": "O(1)", "__mul__": "O(1)", "__eq__": "O(1)",
    },
    "algebra/PowerTable.py": {"power_table": "mod>0ではO(N log log(N+2) + π(N) log(exponent+1))、メモリO(N)。N=limit、π(N)はN以下の素数の個数。mod=NoneではO(N log(exponent+2))回の整数乗算。多倍長演算のコストは別途必要"},
})

COMPLEXITY_BY_MODULE.update({
    "sequence_structure/CartesianTree.py": {
        "cartesian_tree": "O(N)", "cartesian_tree_graph": "O(N)",
    },
    "sequence_structure/ErasableHeap.py": {
        "ErasableHeap": "O(N)時間・空間。Nは初期要素数。構築後は現在の個数Mに対しO(M+64)領域に自動再構築する",
        "push": "償却O(log(H+2))時間。Hは削除予約を含む内部要素数",
        "erase": "償却O(log(H+2))時間。自動再構築を伴う1回はO(H log(H+2))時間・O(H)追加空間。Hは削除予約を含む内部要素数",
        "top": "O(1)時間",
        "pop": "償却O(log(H+2))時間。自動再構築を伴う1回はO(H log(H+2))時間・O(H)追加空間。Hは削除予約を含む内部要素数",
        "__len__": "O(1)時間",
        "tolist": "期待O(H+N log(N+2))時間・O(H)追加空間。Nは残る個数、Hは削除予約を含む内部要素数",
        "__str__": "期待O(H+N log(N+2)+S)時間・O(H+S)追加空間。Sは出力文字数、要素の文字列化が出力長に比例するとき",
        "__repr__": "期待O(H+N log(N+2)+S)時間・O(H+S)追加空間。Sは出力文字数、要素の文字列化が出力長に比例するとき",
    },
    "sequence_structure/PersistentQueue.py": {
        "PersistentQueue": "O(1)",
        "append": "償却 O(1)", "popleft": "償却 O(1)",
        "front": "最悪 O(log(U+2))", "get": "最悪 O(log(U+2))",
        "back": "O(1)", "size": "O(1)", "__len__": "O(1)",
        "tolist": "O(N+1) 時間・空間",
        "__str__": "O(N+1) と文字列化の時間",
        "__repr__": "O(N+1) と文字列化の時間",
    },
    "sequence_structure/SWAGDeque.py": {
        "SWAGDeque": "O(1)時間・空間。保持中の領域はO(N)。要素・集約値をO(1)サイズとする",
        "appendleft": "償却O(1+T)時間。opは高々1回。Tはopの時間",
        "append": "償却O(1+T)時間。opは高々1回。Tはopの時間",
        "popleft": "償却O(1+T)時間、1回の最悪O(N(1+T))時間・O(N)追加空間。Nは現在の要素数、Tはopの時間",
        "pop": "償却O(1+T)時間、1回の最悪O(N(1+T))時間・O(N)追加空間。Nは現在の要素数、Tはopの時間",
        "fold": "O(1+T)時間。opは高々1回。Tはopの時間",
        "__len__": "O(1)時間",
        "tolist": "O(N)時間・追加空間",
        "__str__": "O(N+S)時間・追加空間。要素の文字列化が出力長に比例するとき。Sは出力文字数",
        "__repr__": "O(N+S)時間・追加空間。要素の文字列化が出力長に比例するとき。Sは出力文字数",
    },
    "sequence_structure/SWAGQueue.py": {
        "SWAGQueue": "O(1)時間・空間。保持中の領域はO(N)。要素・集約値をO(1)サイズとする",
        "append": "償却O(1+T)時間。opは高々1回。Tはopの時間",
        "popleft": "償却O(1+T)時間、1回の最悪O(N(1+T))時間。Nは現在の要素数、Tはopの時間",
        "fold": "O(1+T)時間。opは高々1回。Tはopの時間",
        "__len__": "O(1)時間",
        "tolist": "O(N)時間・追加空間",
        "__str__": "O(N+S)時間・追加空間。要素の文字列化が出力長に比例するとき。Sは出力文字数",
        "__repr__": "O(N+S)時間・追加空間。要素の文字列化が出力長に比例するとき。Sは出力文字数",
    },
    "sequence_structure/SkewHeap.py": {
        "new_node": "O(1)", "meld": "償却 O(log N)",
        "push": "償却 O(log N)", "add_all": "O(1)",
        "top": "O(1)", "pop": "償却 O(log N)",
    },
    "sequence_structure/SlidingWindowMinimum.py": {
        "sliding_window_minimum": "O(N) 回の比較と O(N) 時間の配列操作",
        "sliding_window_maximum": "O(N) 回の比較と O(N) 時間の配列操作",
    },
    "spatial_structure/CompressedFenwick2D.py": {
        "add": "O(log^2 N)", "prefix_sum": "O(log^2 N)",
        "sum": "O(log^2 N)",
    },
    "spatial_structure/CumulativeSum2D.py": {"sum": "O(1)"},
    "spatial_structure/DynamicLiChaoTree.py": {
        "add_line": "O(log W)", "add_segment": "O(log^2 W)",
        "query": "O(log W)（Wは座標domain幅）",
    },
    "spatial_structure/DynamicPointAddRectangleSum.py": {
        "add": "O(1)", "query": "O(1)",
        "solve": "O((U+Q) log^2 U)（Uは点追加数、Qはquery数）",
    },
    "spatial_structure/FenwickTree2D.py": {
        "add": "O(log H log W)", "prefix_sum": "O(log H log W)",
        "sum": "O(log H log W)",
    },
    "spatial_structure/LazyKDTree.py": {
        "LazyKDTree": "O(N log N) time、O(N) memory、O(N) 回のcombine呼び出し",
        "LazyKDTree.__init__": "O(N log N) time、O(N) memory、O(N) 回のcombine呼び出し",
        "update": "期待 O(sqrt(N))、最悪 O(N) + 訪問nodeごとにmapping/composition",
        "set": "O(log N)（構築された平衡木の高さ）+ 各祖先でcombine",
        "query": "期待 O(sqrt(N))、最悪 O(N) + 訪問nodeごとにcombine",
    },
    "spatial_structure/PointUpdateRangeTree2D.py": {
        "add_point": "O(1)（build前の登録）", "build": "O(N log N)",
        "add": "O(log^2 N)", "set": "O(log^2 N)",
        "query": "O(log^2 N) 回のop呼び出し",
    },
    "spatial_structure/RectangleAddRectangleSum.py": {
        "add": "O(1)", "query": "O(1)",
        "solve": "O((R+Q) log(R+Q))（Rは矩形追加数、Qはquery数）",
    },
    "spatial_structure/SegmentTree2D.py": {
        "set": "O(log H log W) 回のop呼び出し",
        "get": "O(1)", "prod": "O(log H log W) 回のop呼び出し",
        "__str__": "O(HW)", "__repr__": "O(HW)",
    },
    "spatial_structure/StaticRectangleSum.py": {
        "add": "O(1)", "query": "O(1)",
        "solve": "O((N+Q) log N)（Nは点数、Qはquery数）",
    },
    "graph/DFSForest.py": {"dfs_forest": "O(V+E)"},
    "graph/DimensionExpandedGraph.py": {
        "valid": "O(D)", "id": "O(D)", "coordinate": "O(D)",
        "extra_id": "O(1)", "neighbors": "O(D)",
        "bfs": "O(V+E)。transitionsは到達頂点ごとに1回、既定gridでは E<=2DV",
        "bfs01": "O(V+E)。transitions呼び出しを含む",
        "dijkstra": "O((V+E) log V)。transitionsは確定頂点ごとに1回",
    },
    "graph/GraphFromEdges.py": {"graph_from_edges": "O(V+E)"},
    "graph/GridToGraph.py": {"grid_to_graph": "O(HW + E)"},
    "graph/RangeEdgeGraph.py": {
        "RangeEdgeGraph": "O(N) 時間・空間", "original_path": "O(len(path))", "__len__": "O(1)",
        "add_point_to_point": "O(1)",
        "add_point_to_range": "O(log N)", "add_range_to_point": "O(log N)",
        "add_range_to_range": "O(log N)", "add_edge": "O(1)",
    },
    "graph/RestorePath.py": {"restore_path": "O(path length)"},
    "graph/ReverseGraph.py": {"reverse_graph": "O(V+E)"},
    "graph/TwoSAT.py": {
        "literal": "O(1)", "add_implication_literal": "O(1)",
        "add_clause_literal": "O(1)", "add_clause": "O(1)",
        "set_value": "O(1)", "add_xor": "O(1)", "add_equal": "O(1)",
        "solve": "O(V+E)",
    },
    "shortest_path/BFS.py": {"bfs": "O(V+E)"},
    "shortest_path/BellmanFord.py": {"bellman_ford": "O(VE)"},
    "shortest_path/DialDijkstra.py": {
        "dial_dijkstra": "O(E+V*C)（Cは最大辺重み）",
    },
    "shortest_path/Dijkstra.py": {"dijkstra": "O((V+E) log V)"},
    "shortest_path/WarshallFloyd.py": {"warshall_floyd": "O(V^3)"},
    "shortest_path/ZeroOneBFS.py": {"zero_one_bfs": "O(V+E)"},
    "graph_connectivity/BipartiteColoring.py": {
        "bipartite_coloring": "O(V+E)",
        "find_odd_cycle": "O(V+E) time、O(V) memory",
    },
    "graph_connectivity/ConnectedComponents.py": {"connected_components": "O(V+E)"},
    "graph_connectivity/DynamicBipartiteGraph.py": {
        "find": "償却 O(alpha(N))", "color": "償却 O(alpha(N))",
        "can_add_edge": "償却 O(alpha(N))", "add_edge": "償却 O(alpha(N))",
        "is_bipartite": "O(1)",
    },
})

SEARCH_TERMS_BY_MODULE.update({
    "graph_matching/BipartiteMatching.py": (
        "二部マッチング", "Hopcroft Karp", "最大二部マッチング",
    ),
    "graph_matching/GeneralMatching.py": (
        "一般グラフ最大マッチング", "Edmonds blossom", "花縮約",
    ),
})

SEARCH_TERMS_BY_SYMBOL.update({
    ("graph_matching/BipartiteMatching.py", "essential_vertices"): (
        "必須頂点", "全最大マッチング",
    ),
    ("graph_matching/BipartiteMatching.py", "maximum_independent_set"): (
        "二部グラフの最大独立集合", "bipartite_independent_set", "隣り合わない頂点",
    ),
    ("graph_matching/BipartiteMatching.py", "minimum_vertex_cover"): (
        "最小頂点被覆", "ケーニグの定理",
    ),
    ("graph_matching/GeneralMatching.py", "essential_vertices"): (
        "必須頂点", "need", "全最大マッチング",
    ),
})

MODULE_CAPABILITIES.update({
    "graph_matching/BipartiteMatching.py": (
        "無向グラフの隣接リストから自動で二部彩色し、元の頂点番号で最大マッチングを取得できる。左右の頂点数を指定して構築することもできる。",
        "マッチした辺、最小頂点被覆、最大独立集合、最小辺被覆、DM分解を取得できる。",
        "最大マッチングに入れられる辺、必ず入る辺、必ずマッチされる頂点を判定できる。",
    ),
    "graph_matching/GeneralMatching.py": (
        "奇数cycleを含む一般無向グラフの最大cardinality matchingをblossom縮約で求められる。",
        "各頂点のmateとマッチした辺の列を取得できる。",
        "すべての最大マッチングで必ずマッチされる頂点を判定できる。",
    ),
})

CLASS_DETAILS_BY_SYMBOL.update({
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching"): {
        "description": "二部グラフの最大マッチングと、頂点被覆・独立集合・必須な辺と頂点を求める。隣接リストを渡せば左右への分割は自動で行う。",
        "constructorCreates": "`BipartiteMatching(graph)`は無向隣接リストを二部彩色して保持し、各結果を元の頂点番号で返せる状態を作る。奇閉路・自己ループがあればValueError。`BipartiteMatching(L, R)`は左右の頂点数を指定した空のグラフを作る。どちらもadd_edgeで辺を追加し、solveで最大マッチングを求められる。",
        "argumentDescriptions": {
            "left_size": "right_sizeを省略する場合は無向隣接リストgraph。graph[v]にvの隣接頂点を並べ、各辺は両端へ入れる。それ以外は左側の頂点数L。",
            "right_size": "左右を自分で指定する場合の右側の頂点数R。省略すると隣接リストから二部彩色する。",
        },
    },
    ("graph_matching/GeneralMatching.py", "GeneralMatching"): {
        "description": "奇数cycleを含む一般無向グラフの最大cardinality matchingをblossom縮約で求める。",
        "constructorCreates": "graphを直ちに解き、matching_size・mate・pairsを取得できる状態を作る。",
        "argumentDescriptions": {"graph": "0始まりの頂点番号を持つ無向グラフの隣接list。各辺は両端に入れる。"},
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "add_edge"): {
        "description": "辺を一本追加する。隣接リストから構築した場合は元の頂点番号で指定し、両端の順序は問わない。必要なら連結成分を彩色し直す。奇閉路・自己ループができる追加はValueErrorとなり、追加前の状態を保つ。solve後にも追加できる。",
        "argumentDescriptions": {"left": "隣接リストから構築した場合は一方の端点。それ以外は左側の頂点番号。", "right": "隣接リストから構築した場合はもう一方の端点。それ以外は右側の頂点番号。"},
        "returnFormat": "None",
        "returnDescription": "値は返さない。次の問い合わせで追加した辺を考慮する。",
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "solve"): {
        "description": "端点を共有しない辺を最大本数選ぶ。辺を追加するまでは同じマッチングを使う。",
        "returnFormat": "int",
        "returnDescription": "最大マッチングに含まれる辺数。各頂点の相手はmates()で取得できる。",
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "mates"): {
        "description": "各頂点が現在の最大マッチングで誰と組んでいるかを取得する。未計算なら最大マッチングも求める。",
        "returnFormat": "list[int]",
        "returnDescription": "隣接リストから構築した場合は長さVで、結果[v]は元の頂点vの相手。未マッチは-1。左右の頂点数を指定した場合は長さL+Rで、左頂点iをi、右頂点jをL+jとして添字と相手を表す。取得ごとに新しいリストを返す。",
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "pairs"): {
        "description": "現在の最大マッチングに含まれる辺を列挙する。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "隣接リストから構築した場合は元の頂点番号のペア(u, v)。両端の大小順は保証しない。左右の頂点数を指定した場合は(left, right)で、各側の頂点番号を使う。",
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "minimum_vertex_cover"): {
        "description": "すべての辺について少なくとも一方の端点を含む、頂点数最小の集合を求める。",
        "returnFormat": "list[int] | tuple[list[int], list[int]]",
        "returnDescription": "隣接リストから構築した場合は、選ばれた元の頂点番号の昇順リスト。左右の頂点数を指定した場合は(left_vertices, right_vertices)で、各側の選ばれた頂点番号を昇順で格納する。選ばれる頂点数は最大マッチングの辺数と等しい。",
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "maximum_independent_set"): {
        "description": "辺で結ばれた二頂点を同時に選ばないように、できるだけ多くの頂点を選ぶ。孤立頂点はすべて含む。",
        "returnFormat": "list[int] | tuple[list[int], list[int]]",
        "returnDescription": "隣接リストなら元の頂点番号の昇順リスト。左右の頂点数を指定した場合は (left, right) の各リストに左右それぞれの番号を昇順で返す。右の番号に L は足さない。選ばれるのは minimum_vertex_cover() に含まれない V - solve() 個の頂点。",
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "minimum_edge_cover"): {
        "description": "すべての左右頂点を少なくとも一本の選択辺へ接続する、辺数最小の集合を求める。",
        "returnFormat": "list[tuple[int, int]] | None",
        "returnDescription": "隣接リストから構築した場合は元の頂点番号のペア(u, v)の列。それ以外は各側の番号による(left, right)の列。孤立頂点があって全頂点を覆えなければNone。存在する場合の辺数はV-matching_size。空グラフでは空リスト。",
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "dulmage_mendelsohn"): {
        "description": "最大マッチングに対する交互路からDulmage--Mendelsohn分解を構築する。",
        "returnFormat": "list[list[int]]",
        "returnDescription": "頂点のグループ列。隣接リストから構築した場合は元の頂点番号、それ以外は左頂点leftをleft、右頂点rightをleft_size+rightで表す。先頭は未マッチ右頂点へ交互路で到達できる側、末尾は未マッチ左頂点から到達できる側で、その間は残りの強連結成分をトポロジカル順に並べる。自動彩色では各連結成分の最小番号の頂点を左側にする。",
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "essential_vertices"): {
        "description": "すべての最大マッチングで必ずマッチされる頂点を判定する。",
        "returnFormat": "list[bool] | tuple[list[bool], list[bool]]",
        "returnDescription": "隣接リストから構築した場合は長さVのリストで、結果[v]は元の頂点vがどの最大マッチングでもマッチされる場合だけTrue。それ以外は(left_flags, right_flags)で、各側の頂点番号順に同じ判定を格納する。",
    },
    ("graph_matching/GeneralMatching.py", "GeneralMatching", "pairs"): {
        "description": "構築時に得た最大マッチングの辺を重複なく列挙する。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "各要素はマッチした無向辺(first, second)。常にfirst < second。",
    },
    ("graph_matching/GeneralMatching.py", "GeneralMatching", "essential_vertices"): {
        "description": "すべての最大マッチングで必ずマッチされる頂点を判定する。",
        "returnFormat": "list[bool]",
        "returnDescription": "頂点番号順の真偽値列。結果[v]は、頂点vがどの最大マッチングでも必ず何らかの辺とマッチされる場合だけTrue。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "graph_matching/BipartiteMatching.py": {
        **COMPLEXITY_BY_MODULE.get("graph_matching/BipartiteMatching.py", {}),
        "BipartiteMatching": "隣接リストから構築 O(V+E)、左右の頂点数から構築 O(V)",
        "add_edge": "ならし O(1)。自動彩色で同色の二頂点を結ぶ場合は再構築 O(V+E)",
        "solve": "O((V+E)√V)。辺を追加せず再度呼ぶと O(1)。V は全頂点数、E は辺数",
        "pairs": "O(V) ＋ solve()",
        "mates": "O(V) ＋ solve()",
        "minimum_vertex_cover": "O(V+E) ＋ solve()。独立集合か頂点被覆の取得後は辺を追加するまで O(V)",
        "maximum_independent_set": "O(V+E) ＋ solve()。独立集合か頂点被覆の取得後は辺を追加するまで O(V)",
        "minimum_edge_cover": "O(V+E) ＋ solve()",
        "dulmage_mendelsohn": "O(V+E) ＋ solve()",
        "essential_vertices": "O(V+E) ＋ solve()",
    },
    "graph_matching/GeneralMatching.py": {
        "GeneralMatching": "O(VE)",
        "pairs": "O(V)",
        "essential_vertices": "O(VE)",
    },
})


# MASPyPy/libraryを追加候補の参照元として精査した第一バッチ。
SEARCH_TERMS_BY_MODULE.update({
    "optimization/SMAWK.py": (
        "全単調行列",
        "totally monotone matrix",
        "行最小",
    ),
    "optimization/LARSCH.py": (
        "オンライン行最小",
        "Monge DP",
        "下三角Monge",
    ),
    "range_query/RangeMex.py": ("区間mex", "range mex"),
    "algorithm/ParallelBinarySearch.py": (
        "並列二分探索",
        "offline binary search",
    ),
    "graph_connectivity/DominatorTree.py": (
        "支配木",
        "immediate dominator",
        "Lengauer Tarjan",
    ),
})

MODULE_CAPABILITIES.update({
    "optimization/SMAWK.py": (
        "要素を必要なときだけcallbackで評価し、totally monotoneな行列の各行の最小列を求められる。",
        "同じ最小値を取る列が複数ある場合は、最小の列番号を返す。",
    ),
    "optimization/LARSCH.py": (
        "下三角Monge行列のrow 0, 1, ...について、列0からrowまでの最小位置を順番に取得できる。",
        "行列全体を保存せず、callbackで必要な要素だけを評価する。",
    ),
    "range_query/RangeMex.py": (
        "区間ごとに 0、1、2、… のうち最初に欠ける値を調べる。",
        "区間が重なっていても、指定した順に答えが並ぶ。",
    ),
    "algorithm/ParallelBinarySearch.py": (
        "同じ更新列を共有する複数の単調判定について、true側とfalse側の境界をまとめて二分探索できる。",
        "判定方向に応じてokとngを入れ替え、最初にtrueとなる時刻と最後にtrueである時刻の両方を求められる。",
    ),
    "graph_connectivity/DominatorTree.py": (
        "有向グラフで、rootから頂点vへ至るすべてのpathが最後に共通して通るimmediate dominatorを求められる。",
        "rootから到達できない頂点も含む隣接listをそのまま渡せる。",
    ),
})
MODULE_CAPABILITIES["random/Random.py"] += (
    "指定した組数のbalanced bracket stringを一様ランダムに生成できる。",
    "Monge不等式を満たす整数行列を、再現可能なランダムテストとして生成できる。",
)

API_DETAILS_BY_SYMBOL.update({
    ("optimization/SMAWK.py", None, "smawk"): {
        "description": "totally monotoneな行列について、各行で最小値を取る最小の列番号を求める。",
        "argumentDescriptions": {
            "rows": "行数。",
            "columns": "列数。rowsが正なら1以上でなければならない。",
            "value": "value(row, column)で行列要素を返すcallback。betterを指定する場合は不要。",
            "better": "better(row, candidate, current)でcandidate列の方が真に小さいときTrueを返すcallback。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さrowsの列result。result[row]はその行で最小値を取る最小の列番号。",
    },
    ("optimization/LARSCH.py", "LARSCH", "get_argmin"): {
        "description": "まだ返していない次のrowについて、列0からrowまでの最小位置を返す。",
        "returnFormat": "int",
        "returnDescription": "次のrowで最小値を取る最小のcolumn。row 0から順に1個ずつ返す。",
    },
    ("optimization/LARSCH.py", "LARSCH", "reset"): {
        "description": "同じ行列のrow 0からargminを取り直せる状態へ戻す。",
        "returnFormat": "None",
        "returnDescription": "値は返さない。次のget_argminがrow 0を処理するように内部位置を戻す。",
    },
    ("range_query/RangeMex.py", None, "range_mex"): {
        "description": "各区間に現れない最小の非負整数を求める。元の列は変更しない。",
        "argumentDescriptions": {
            "values": "長さ N の整数列。負数や重複を含んでよい。",
            "queries": r"半開区間 $$[l,r)$$ を表す整数の組を Q 個渡す。$$0 \le l \le r \le N$$ を満たさないときは `ValueError`。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さ Q のリスト。`queries[i] = (l, r)` なら `ans[i]` は `values[l:r]` の mex。空区間では 0。",
    },
    ("algorithm/ParallelBinarySearch.py", None, "parallel_binary_search"): {
        "description": "同じ時系列更新に対する複数の単調な判定をまとめて二分探索し、各queryのtrue側境界を求める。",
        "argumentDescriptions": {
            "query_count": "判定するqueryの個数。checkへ0からquery_count-1を渡す。",
            "ok": "すべてのqueryでcheckがTrueだと既知の更新回数。",
            "ng": "すべてのqueryでcheckがFalseだと既知の更新回数。okより小さくても大きくてもよい。",
            "reset": "引数なしで、更新を0回適用した状態へ戻すcallback。探索roundごとに呼ぶ。",
            "update": "update(t)で0-indexedのt番目の更新を1回適用するcallback。",
            "check": "現在まで更新した状態で、check(query)がそのqueryの判定結果をboolで返すcallback。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さquery_countの列result。ng < okならresult[q]は最初にTrueとなる更新回数、ok < ngなら最後にTrueである更新回数。",
    },
    ("graph_connectivity/DominatorTree.py", None, "dominator_tree"): {
        "description": "rootからvへの全有向pathに含まれる頂点のうち、vに最も近いstrict dominatorを各vについて求める。",
        "argumentDescriptions": {
            "graph": "graph[u]にuから出る行き先v、または先頭要素がvのtupleを並べた有向隣接list。",
            "root": "pathの始点とする頂点。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "頂点数と同じ長さのidom。idom[root]=root、到達不能な頂点は-1、それ以外のidom[v]はvのimmediate dominator。",
    },
    ("random/Random.py", "Random", "brackets"): {
        "description": "指定した組数のbalanced bracket stringを一様ランダムに生成する。",
        "argumentDescriptions": {
            "pairs": "openingとclosingをそれぞれ使う個数。",
            "opening": "opening bracketとして出力する文字列。",
            "closing": "closing bracketとして出力する文字列。",
        },
        "returnFormat": "str",
        "returnDescription": "openingとclosingをpairs個ずつ含み、左から読んだ各prefixでopening数がclosing数以上となる文字列。",
    },
    ("random/Random.py", "Random", "monge"): {
        "description": "Monge不等式を満たすランダムな整数行列を生成する。",
        "argumentDescriptions": {
            "rows": "生成する行数。",
            "columns": "生成する列数。",
            "difference_max": "隣接4要素のMonge差へ使う0以上の乱数の上限。",
            "offset": "各行・各列へ加える独立な整数offsetの絶対値上限。",
        },
        "returnFormat": "list[list[int]]",
        "returnDescription": r"rows行columns列のmatrix。$i_1<i_2, j_1<j_2$ に対して $A_{i_1,j_1}+A_{i_2,j_2}\le A_{i_1,j_2}+A_{i_2,j_1}$ を満たす。",
    },
})

CLASS_DETAILS_BY_SYMBOL[("optimization/LARSCH.py", "LARSCH")] = {
    "description": "下三角Monge行列をcallbackで評価し、各rowのargminをrow順にオンライン取得する。",
    "constructorCreates": "size行の下三角行列を表すvalue(row, column)を保持する。get_argminを呼ぶたびに次のrowについて、0以上row以下で最小値を取る最小columnを返せる。",
    "argumentDescriptions": {
        "size": "行数。",
        "value": "value(row, column)で下三角行列の要素を返すcallback。0 <= column <= row < sizeの範囲で呼ばれる。",
    },
}

COMPLEXITY_BY_MODULE.update({
    "optimization/SMAWK.py": {
        "smawk": "O(rows + columns) 回のvalueまたはbetter呼び出し、O(rows + columns) memory",
    },
    "optimization/LARSCH.py": {
        "LARSCH": "構築 O(log N) time、O(log N) memory",
        "get_argmin": "全N回を通して O(N) 回のvalue呼び出し（1回あたり償却 O(1)）",
        "reset": "O(log N)",
    },
    "range_query/RangeMex.py": {
        "range_mex": "時間 O((N+Q) log(N+2))、追加領域 O(N+Q)",
    },
    "algorithm/ParallelBinarySearch.py": {
        "parallel_binary_search": "最大 ⌈log₂|ok−ng|⌉ ラウンド（同値なら 0）。各回 reset 1 回、update は最大 max(ok,ng) 回、check は最大 query_count 回",
    },
    "graph_connectivity/DominatorTree.py": {
        "dominator_tree": "O((V+E) alpha(V)) time、O(V+E) memory",
    },
})
COMPLEXITY_BY_MODULE["random/Random.py"].update({
    "brackets": "O(pairs)",
    "monge": "O(rows * columns)",
})


# MASPyPy/libraryを追加候補の参照元として精査した第二バッチ。
SEARCH_TERMS_BY_MODULE.update({
    "graph_connectivity/ComplementGraph.py": (
        "補グラフ", "complement graph", "補グラフBFS",
    ),
    "range_query/RangeXorBasis.py": (
        "区間XOR基底", "range xor basis", "部分集合XOR",
    ),
    "shortest_path/KShortestWalks.py": (
        "k shortest walk", "sidetrack", "Eppstein",
    ),
    "graph_matching/StableMatching.py": (
        "安定結婚", "stable marriage", "Gale Shapley",
    ),
    "tree_query/TreeWaveletMatrix.py": (
        "木上wavelet matrix", "path kth", "部分木k番目",
    ),
})

MODULE_CAPABILITIES.update({
    "graph_connectivity/ComplementGraph.py": (
        "元の隣接listで辺が存在しない異なる頂点対を辺とみなし、補グラフを明示構築せずにBFSできる。",
        "無向グラフの補グラフを連結成分へ分けられる。元のグラフが密でも、補辺を列挙せず処理する。",
    ),
    "range_query/RangeXorBasis.py": (
        "静的な非負整数列の複数の半開区間について、区間内の値が張るXOR線形基底を一括計算できる。",
        "各区間から任意個の値を選んだsubset XORとinitialとのXORを最大化できる。",
    ),
    "shortest_path/KShortestWalks.py": (
        "非負辺重みの有向グラフで、sourceからtargetへ至るwalkのコストを小さい順に最大k個列挙できる。",
        "既存KShortestPathsと異なり、同じ頂点・辺を何度でも通るwalkを対象にする。cycleや平行辺も区別する。",
    ),
    "graph_matching/StableMatching.py": (
        "両側の厳密な希望順を満たすstable matchingのうち、first側の各要素にとって最適なものを求められる。",
        "希望listを途中で切ることで、相手によってmatchingを拒否できる不完全listも扱える。",
    ),
    "tree_query/TreeWaveletMatrix.py": (
        "静的な木の2頂点間pathまたはrooted subtreeについて、k番目に小さい頂点値を求められる。",
        "path・部分木内で、半開値域lower以上upper未満に入る頂点数を数えられる。負数と重複値も扱える。",
    ),
})

API_DETAILS_BY_SYMBOL.update({
    ("graph_connectivity/ComplementGraph.py", None, "complement_bfs"): {
        "description": "元のgraphに辺がない異なる頂点対を辺とみなし、その補グラフでsourceからBFSする。",
        "argumentDescriptions": {
            "graph": "graph[v]に元の有向辺の行き先、または先頭要素が行き先のtupleを並べた隣接list。補辺そのものは渡さない。",
            "source": "補グラフ上の距離を測る始点。",
        },
        "returnFormat": "tuple[list[int], list[int]]",
        "returnDescription": "第1要素はdistance、第2要素はparent。どちらも頂点番号順の長さVの列。",
        "returnParts": (
            {
                "name": "distance", "format": "list[int]",
                "description": "distance[v]は補グラフでのsourceからvへの最短辺数。到達不能なら-1。",
            },
            {
                "name": "parent", "format": "list[int]",
                "description": "parent[v]はBFS木でvの直前にある頂点。sourceと到達不能頂点では-1。",
            },
        ),
    },
    ("graph_connectivity/ComplementGraph.py", None, "complement_components"): {
        "description": "無向graphの補グラフを連結成分へ分ける。",
        "argumentDescriptions": {
            "graph": "各無向辺を両端の隣接listへ入れた元グラフ。要素は行き先、または先頭要素が行き先のtuple。",
        },
        "returnFormat": "list[list[int]]",
        "returnDescription": "補グラフの連結成分を発見順に並べた列。各内側listにはその成分の頂点をBFS発見順で1回ずつ格納する。",
    },
    ("range_query/RangeXorBasis.py", None, "range_xor_basis"): {
        "description": "各半開区間内の値から任意個を選んで作れるXOR全体を張る線形基底を求める。",
        "argumentDescriptions": {
            "values": "非負整数を並べた静的な入力列。",
            "queries": r"半開区間 $[\mathrm{left},\mathrm{right})$ を表す2要素列の並び。",
        },
        "returnFormat": "list[list[int]]",
        "returnDescription": "queriesと同じ長さのbases。bases[q]はqueries[q]内の値と同じsubset XOR全体を張る独立な整数列で、最高bitが高い順に並ぶ。",
    },
    ("range_query/RangeXorBasis.py", None, "range_max_xor"): {
        "description": "各半開区間から任意個の値を選び、そのXORとinitialとのXORを最大化する。",
        "argumentDescriptions": {
            "values": "非負整数を並べた静的な入力列。",
            "queries": r"半開区間 $[\mathrm{left},\mathrm{right})$ を表す2要素列の並び。",
            "initial": "各queryでsubset XORと組み合わせる共通の非負整数。空subsetも選べる。",
        },
        "returnFormat": "list[int]",
        "returnDescription": r"queriesと同じ長さのresult。result[q]は $\max_{S\subseteq[\mathrm{left},\mathrm{right})}(\mathrm{initial}\mathbin{\mathtt{xor}}\bigoplus_{i\in S}\mathrm{values}[i])$。",
    },
    ("shortest_path/KShortestWalks.py", None, "k_shortest_walks"): {
        "description": "sourceからtargetへ至るwalkを辺列の違いで区別し、コストを小さい順に最大k個列挙する。",
        "argumentDescriptions": {
            "vertex_count": "有向グラフの頂点数。",
            "edges": "有向辺を(from, to, nonnegative_cost)で並べた列。平行辺は別の辺として扱う。",
            "source": "walkの始点。",
            "target": "walkの終点。",
            "k": "先頭から取得するwalk数の上限。0以下なら空listを返す。",
        },
        "returnFormat": "list[number]",
        "returnDescription": "存在するwalkのコストを小さい順に最大k個並べた列。walkがk個未満なら存在する分だけ返し、source=targetでは空walkのコスト0が先頭になる。",
    },
    ("graph_matching/StableMatching.py", None, "stable_matching"): {
        "description": "first側から順に提案し、blocking pairがないmatchingのうちfirst側最適なものを求める。",
        "argumentDescriptions": {
            "first_preferences": "first_preferences[first]に、受け入れ可能なsecond番号を希望が高い順に重複なく並べる。省略したsecondは受け入れない。",
            "second_preferences": "second_preferences[second]に、受け入れ可能なfirst番号を希望が高い順に重複なく並べる。省略したfirstは受け入れない。",
        },
        "returnFormat": "tuple[list[int], list[int]]",
        "returnDescription": "第1要素はmatch_first、第2要素はmatch_second。両側から同じmatchingを参照できる。",
        "returnParts": (
            {
                "name": "match_first", "format": "list[int]",
                "description": "match_first[first]は対応するsecond番号。matchingされなければ-1。",
            },
            {
                "name": "match_second", "format": "list[int]",
                "description": "match_second[second]は対応するfirst番号。matchingされなければ-1。",
            },
        ),
    },
    ("tree_query/TreeWaveletMatrix.py", "TreeWaveletMatrix", "kth_path"): {
        "description": "firstからsecondまでの両端を含む単純path上で、k番目に小さい頂点値を返す。",
        "argumentDescriptions": {"first": "pathの一端。", "second": "pathの他端。", "k": "小さい方から数えた順位。0 <= k < path頂点数。"},
        "returnFormat": "int",
        "returnDescription": "path上の頂点値を重複込みで昇順に並べたときのk番目の値。",
    },
    ("tree_query/TreeWaveletMatrix.py", "TreeWaveletMatrix", "count_path"): {
        "description": "firstからsecondまでの両端を含む単純path上で、指定値域に入る頂点数を数える。",
        "argumentDescriptions": {"first": "pathの一端。", "second": "pathの他端。", "lower": "含める値の下端。", "upper": "含めない値の上端。"},
        "returnFormat": "int",
        "returnDescription": r"path上で $\mathrm{lower}\le\mathrm{values}[v]<\mathrm{upper}$ を満たす頂点vの個数。",
    },
    ("tree_query/TreeWaveletMatrix.py", "TreeWaveletMatrix", "kth_subtree"): {
        "description": "constructorで指定したrootに対するvertex部分木で、k番目に小さい頂点値を返す。",
        "argumentDescriptions": {"vertex": "部分木の根。vertex自身を含む。", "k": "小さい方から数えた順位。0 <= k < 部分木頂点数。"},
        "returnFormat": "int",
        "returnDescription": "vertex部分木の頂点値を重複込みで昇順に並べたときのk番目の値。",
    },
    ("tree_query/TreeWaveletMatrix.py", "TreeWaveletMatrix", "count_subtree"): {
        "description": "constructorで指定したrootに対するvertex部分木で、指定値域に入る頂点数を数える。",
        "argumentDescriptions": {"vertex": "部分木の根。vertex自身を含む。", "lower": "含める値の下端。", "upper": "含めない値の上端。"},
        "returnFormat": "int",
        "returnDescription": r"vertex部分木で $\mathrm{lower}\le\mathrm{values}[v]<\mathrm{upper}$ を満たす頂点vの個数。",
    },
    ("tree_query/TreeWaveletMatrix.py", "TreeWaveletMatrix", "tolist"): {
        "description": "constructorへ渡した頂点値を頂点番号順のlistとして返す。",
        "returnFormat": "list[int]",
        "returnDescription": "長さVの列result。result[v]は頂点vへ設定した値。",
    },
    ("tree_query/TreeWaveletMatrix.py", "TreeWaveletMatrix", "__str__"): {
        "description": "constructorへ渡した頂点値を頂点番号順のlist形式で表示する。",
        "returnFormat": "str",
        "returnDescription": "頂点番号順のvaluesをPython listと同じ形式で表した文字列。",
    },
    ("tree_query/TreeWaveletMatrix.py", "TreeWaveletMatrix", "__repr__"): {
        "description": "型名とconstructorへ渡した頂点値をデバッグ用に表示する。",
        "returnFormat": "str",
        "returnDescription": "`TreeWaveletMatrix(values)`の形で、valuesを頂点番号順のlistとして含む文字列。",
    },
})

CLASS_DETAILS_BY_SYMBOL[("tree_query/TreeWaveletMatrix.py", "TreeWaveletMatrix")] = {
    "description": "静的な頂点値をHLD順にWavelet Matrixへ格納し、木のpath・部分木で順位と値域個数を検索する。",
    "constructorCreates": "treeの各頂点値を保持する。kth_path・count_pathで2頂点間pathを、kth_subtree・count_subtreeでrooted subtreeを検索できる。",
    "argumentDescriptions": {
        "tree": "連結な無向木の隣接list。要素は行き先、または先頭要素が行き先のtuple。",
        "values": "頂点番号順に1個ずつ並べた長さVの整数列。負数と重複を許す。",
        "root": "kth_subtreeとcount_subtreeで親子関係を決める根。path queryの結果には影響しない。",
    },
}

COMPLEXITY_BY_MODULE.update({
    "graph_connectivity/ComplementGraph.py": {
        "complement_bfs": "O(V+E) time、O(V) memory（Eは元graphの辺数）",
        "complement_components": "O(V+E) time、O(V) memory（無向辺を両方向に数えた元graphの辺数をEとする）",
    },
    "range_query/RangeXorBasis.py": {
        "range_xor_basis": "O((N+Q) B) time、O(N+Q+QB) memory（Bは値の最大bit長、出力を含む）",
        "range_max_xor": "O((N+Q) B) time、O(N+Q) memory（Bは値とinitialの最大bit長）",
    },
    "shortest_path/KShortestWalks.py": {
        "k_shortest_walks": "O((V+E) log V + E log E + K log K) time、O(V + E log E + K) memory",
    },
    "graph_matching/StableMatching.py": {
        "stable_matching": "O(P) time、O(P+N+M) memory（Pは両側の希望listの合計長）",
    },
    "tree_query/TreeWaveletMatrix.py": {
        "TreeWaveletMatrix": "O(V log S) time、O(V log S) memory（Sは異なる頂点値の個数）",
        "kth_path": "O(log V log S)", "count_path": "O(log V log S)",
        "kth_subtree": "O(log S)", "count_subtree": "O(log S)",
        "tolist": "O(V)", "__str__": "O(V)", "__repr__": "O(V)",
    },
})

# 後段の既存complexity定義へ、第六バッチで増えたmethodを合流する。
COMPLEXITY_BY_MODULE["graph/TwoSAT.py"].update({
    "add_variable": "O(1)",
    "add_at_most_one": "O(K) time・追加節・補助変数",
})


# 第七弾: 既存 API の補強と、独立して使う静的クエリ・木・幾何 API。
SEARCH_TERMS_BY_MODULE.update({
    "range_query/StaticRangeFrequency.py": (
        "区間頻度", "range frequency", "出現回数",
    ),
    "tree_query/TreeMo.py": (
        "木上Mo", "Mo on tree", "オフラインパスクエリ",
    ),
    "tree_query/TreeMonoid.py": (
        "木上モノイド", "HLD セグ木", "パスクエリ",
    ),
    "geometry/ConvexLayers.py": (
        "凸包レイヤー", "onion decomposition", "玉ねぎ分解",
    ),
    "geometry/Delaunay.py": ("ドロネー三角形分割", "ドロネー分割", "平面三角形分割"),
    "geometry/EuclideanMST.py": ("ユークリッド最小全域木", "平面点最小全域木", "EMST"),
    "graph_enumeration/MinimumCostCycle.py": (
        "最小重み閉路", "minimum weight cycle", "有向閉路",
    ),
})

SEARCH_TERMS_BY_SYMBOL.update({
    ("string/PrefixFunction.py", "prefix_function"): (
        "KMP", "prefix table", "失敗関数",
    ),
    ("string/StringSearch.py", "kmp_search"): (
        "KMP", "文字列検索", "パターンマッチング",
    ),
    ("union_find/WeightedUnionFind.py", "RollbackWeightedUnionFind"): (
        "重み付きUndo Union-Find", "potential rollback DSU",
    ),
})

MODULE_CAPABILITIES.update({
    "range_query/StaticRangeFrequency.py": (
        "変更されない列について、値 value の半開区間 [left, right) 内の出現数を数えられる。",
        "指定した値の k 番目の出現位置や、全出現位置も取得できる。",
    ),
    "tree_query/TreeMo.py": (
        "静的な木上の多数のパスクエリを、頂点の追加・削除 callback だけ定義して一括処理できる。",
        "LCA を内部で補い、各 query では両端を含む単純 path 上の頂点が active になる。",
    ),
    "tree_query/TreeMonoid.py": (
        "頂点値の一点更新、path 積、rooted subtree 積を処理できる。",
        "非可換な演算でも、path_prod(u, v) は u から v へ並ぶ順番を保つ。",
    ),
    "tree/SubtreeDiameter.py": (
        "根付き木のすべての頂点について、その頂点を根とする部分木の直径を一括計算できる。",
        "各部分木について直径の長さだけでなく、直径を結ぶ二つの端点も返す。",
    ),
    "geometry/ConvexLayers.py": (
        "点集合から外側の凸包を順に剥がし、各点が何層目にあるか調べられる。",
        "境界上の共線点を同じ layer でまとめて除くか選べる。",
    ),
    "geometry/LineGeometry.py": (
        "無限直線への射影・直線対称点・点と直線の距離を求められる。",
        "二本の無限直線に一意な交点がある場合、その座標を求められる。",
    ),
    "graph_enumeration/MinimumCostCycle.py": (
        "非負重み付き有向グラフから、辺重みの総和が最小の有向閉路を復元できる。",
        "最小費用だけでなく、閉路を通る頂点列と元の入力における辺番号列も返す。",
    ),
})

CLASS_DETAILS_BY_SYMBOL.update({
    ("range_query/StaticRangeFrequency.py", "StaticRangeFrequency"): {
        "description": "不変な列を値ごとの出現位置列へ索引化し、半開区間内の同値要素数を二分探索で数える。",
        "constructorCreates": "values の各値について昇順の出現 index を保持する。構築後に values を変更する API は持たない。",
        "argumentDescriptions": {"values": "検索対象となる不変な値の列。要素は hashable である必要がある。"},
    },
    ("ordered_set/PointSetRangeFrequency.py", "PointSetRangeFrequency"): {
        "description": "列の1要素を変更しながら、指定した値が半開区間内にいくつあるか数える。",
        "constructorCreates": "初期値をコピーする。setで1要素を置き換え、queryで更新後の列の出現回数を調べられる。",
        "argumentDescriptions": {"values": "hashableな要素の列。整数Nなら長さNの全要素0の列。"},
    },
    ("tree_query/TreeMo.py", "TreeMo"): {
        "description": "Euler tour 上の区間へ木の path を写し、Mo のアルゴリズムで active な頂点集合を差分更新する。",
        "constructorCreates": "add_query で path を登録し、run で callback を呼びながら登録順の答えを返せる状態を作る。",
        "argumentDescriptions": {
            "tree": "連結な無向木の隣接 list。各要素は隣接頂点番号。",
            "root": "Euler tour と LCA 前処理に使う根。path の内容には影響しない。",
            "query_count": "予定 query 数。省略時の block 幅の推定に使う。",
            "block_size": "Mo 順序の block 幅。None なら頂点数と query 数から決める。",
        },
    },
    ("tree_query/TreeMonoid.py", "TreeMonoid"): {
        "description": "頂点ごとに値を持ち、パス上の値を通る順にまとめる。部分木の値もまとめて取得できる。",
        "constructorCreates": "set・get で頂点値を扱い、path_prod と subtree_prod で積を取得できる状態を作る。",
        "argumentDescriptions": {
            "tree": "連結な無向木の隣接 list。",
            "op": "結合則を満たす二項演算。可換でなくてもよい。",
            "identity": "op の単位元。",
            "values": "頂点番号順に並べた初期値。",
            "root": "部分木を定める根。",
        },
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("string/PrefixFunction.py", None, "prefix_function"): {
        "description": "各接頭辞について、先頭と末尾で一致する最長の長さを求める。接頭辞全体は除く。",
        "argumentDescriptions": {"sequence": "比較可能な要素を並べた文字列または列。"},
        "returnFormat": "list[int]",
        "returnDescription": "本文と同じ長さの配列。result[i] は sequence[:k] と sequence[i+1-k:i+1] が等しくなる最大の k（0 ≤ k ≤ i）。",
    },
    ("string/StringSearch.py", None, "kmp_search"): {
        "description": "KMP 法で連続して一致する箇所をすべて探す。重なる出現も含む。",
        "argumentDescriptions": {"sequence": "検索対象の列。", "pattern": "探す文字列または列。"},
        "returnFormat": "list[int]",
        "returnDescription": "開始位置を昇順に並べた配列。空列を探すと、末尾を含む 0 から len(sequence) までの全位置を返す。",
    },
    ("graph_flow/MaxFlow.py", "MaxFlowGraph", "residual_graph"): {
        "description": "現在の flow に対応する残余グラフを、頂点ごとの隣接 list として取り出す。",
        "argumentDescriptions": {"include_zero": "True なら残余容量 0 の向きも含める。"},
        "returnFormat": "list[list[tuple[int, number]]]",
        "returnDescription": "result[u] の各 (v, capacity) は、残余グラフで u から v へ capacity だけ追加で流せることを表す。",
    },
    ("graph_flow/MaxFlow.py", "MaxFlowGraph", "min_cut_edges"): {
        "description": "現在の残余グラフで source から到達可能な側から外側へ出る元の辺を列挙する。",
        "argumentDescriptions": {"source": "minimum cut の source 側を決める始点。通常は flow に使った source。"},
        "returnFormat": "list[tuple[int, int, int, number, number]]",
        "returnDescription": "各要素は (edge_id, from, to, capacity, flow)。辺番号は add_edge が返した番号と一致する。",
    },
    ("range_query/StaticRangeFrequency.py", "StaticRangeFrequency", "count"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ に value が現れる回数を返す。",
        "argumentDescriptions": {"value": "数える値。", "left": "含める左端 index。", "right": "含めない右端 index。None なら列末尾。"},
        "returnFormat": "int",
        "returnDescription": "指定区間で values[i] == value となる index i の個数。",
    },
    ("range_query/StaticRangeFrequency.py", "StaticRangeFrequency", "kth"): {
        "description": "value が列全体で k 番目に現れる位置を返す。k は 0 始まり。",
        "argumentDescriptions": {"value": "探す値。", "k": "0 始まりの出現順。"},
        "returnFormat": "int",
        "returnDescription": "該当する元の列の index。k 番目の出現がなければ -1。",
    },
    ("range_query/StaticRangeFrequency.py", "StaticRangeFrequency", "positions"): {
        "description": "value が現れる位置を昇順ですべて返す。",
        "argumentDescriptions": {"value": "探す値。"},
        "returnFormat": "tuple[int, ...]",
        "returnDescription": "values[index] == value を満たす全 index の昇順 tuple。内部 list は公開しない。",
    },
    ("tree_query/TreeMo.py", "TreeMo", "add_query"): {
        "description": "両端を含む first--second path を query として登録する。",
        "argumentDescriptions": {"first": "path の一端。", "second": "path の他端。"},
        "returnFormat": "int",
        "returnDescription": "0 始まりの query ID。run の返り値では同じ位置に答えが入る。",
    },
    ("tree_query/TreeMo.py", "TreeMo", "run"): {
        "description": "登録した path を Mo 順に巡回し、active 頂点の差分だけ callback へ渡して答える。",
        "argumentDescriptions": {
            "add": "頂点が現在の path に入るたび add(vertex) として呼ばれる。",
            "remove": "頂点が現在の path から外れるたび remove(vertex) として呼ばれる。",
            "get": "現在の active 頂点が query path と一致する時に引数なしで呼ばれ、その返り値を答えにする。",
        },
        "returnFormat": "list[object]",
        "returnDescription": "登録 query 数と同じ長さの list。answer[query_id] は、その path が active な時の get() の返り値。",
    },
    ("tree_query/TreeMonoid.py", "TreeMonoid", "path_prod"): {
        "description": "first から second へ進む単純 path 上の値を、その向きの順序で op により畳み込む。",
        "argumentDescriptions": {"first": "path の始点。", "second": "path の終点。", "edge": "True なら LCA に置かれた値を除き、辺値として扱う。"},
        "returnFormat": "object",
        "returnDescription": "first から second へ並ぶ対象値を左から op で結合したモノイド要素。空なら identity。",
    },
    ("tree_query/TreeMonoid.py", "TreeMonoid", "subtree_prod"): {
        "description": "constructor の root で定まる vertex の部分木にある値を HLD 順に畳み込む。",
        "argumentDescriptions": {"vertex": "部分木の根。", "edge": "True なら vertex 自身の位置の値を除く。"},
        "returnFormat": "object",
        "returnDescription": "部分木の Euler/HLD 順区間を op で結合したモノイド要素。対象が空なら identity。",
    },
    ("tree/SubtreeDiameter.py", None, "subtree_diameters"): {
        "description": "すべての頂点について、その頂点を根とする部分木の重み付き直径と端点を一括で求める。",
        "argumentDescriptions": {"tree": "隣接頂点、または (隣接頂点, 非負重み) を並べた無向木。", "root": "部分木の親子関係を決める根。"},
        "returnFormat": "list[tuple[number, int, int]]",
        "returnDescription": "result[v] は (distance, endpoint1, endpoint2)。両端は v の部分木内にあり、その二点間距離が distance。",
    },
    ("geometry/ConvexLayers.py", None, "convex_layers"): {
        "description": "外側の凸包を除く操作を点がなくなるまで繰り返し、層ごとの境界点を返す。",
        "argumentDescriptions": {"points": "(x, y) の列。同じ座標は一つにまとめる。整数座標なら幾何判定に丸め誤差を生じない。", "keep_collinear": "True なら辺の途中の点も同じ層で除く。False なら凸包の頂点だけを除き、辺の途中の点は次の層へ残す。"},
        "returnFormat": "list[list[tuple[number, number]]]",
        "returnDescription": "外側から内側の順に並ぶ層の list。各層は辞書順最小の点から反時計回りに並び、始点は末尾に重複しない。全点が共線の層は辞書順。空入力なら []。",
    },
    ("geometry/Delaunay.py", None, "delaunay_edges"): {
        "description": "整数座標の点をドロネー三角形分割し、その無向辺を返す。重複点は代表点へ長さ0の辺で接続する。",
        "argumentDescriptions": {"points": "整数座標 (x, y) の列。重複・共線を許す。入力の並びは変更しない。"},
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "各 (u, v) は入力の points[u] と points[v] を結ぶ無向辺。順序と向きは未規定。共線なら座標順に隣り合う点の鎖、空入力や一点なら []。重複点は同じ座標の最初の入力番号へ接続する。",
    },
    ("geometry/EuclideanMST.py", None, "euclidean_mst"): {
        "description": "全点を結ぶ線分の長さの合計が最小になる木を求める。ドロネー分割の候補辺だけを調べ、距離の二乗で厳密に比較する。",
        "argumentDescriptions": {"points": "整数座標 (x, y) の列。同じ座標も別の入力点として数える。入力の並びは変更しない。"},
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "長さ max(0, len(points) - 1) の list。各 (u, v) は points[u] と points[v] を結ぶ木の無向辺で、短い順に並ぶ。同じ長さの順序と辺の向きは未規定。距離の合計は含まない。空入力や一点なら []。",
    },
    ("geometry/ConvexLayers.py", None, "onion_depth"): {
        "description": "各入力点が外側から何層目の凸包で除かれるかを求める。",
        "argumentDescriptions": {"points": "(x, y) の入力列。重複点も元の個数を保つ。整数座標なら幾何判定に丸め誤差を生じない。", "keep_collinear": "True なら辺の途中の点も同じ層で除く。False なら凸包の頂点だけを除く。"},
        "returnFormat": "list[int]",
        "returnDescription": "入力と同じ長さの list。result[i] は points[i] の層番号で、最外層が 0、次が 1。同じ座標は同じ番号。空入力なら []。",
    },
    ("graph_enumeration/MinimumCostCycle.py", None, "minimum_cost_cycle"): {
        "description": "非負重み付き有向グラフに存在する有向閉路のうち、辺重み総和が最小のものを復元する。",
        "argumentDescriptions": {"n": "頂点数。", "edges": "(from, to, nonnegative_weight) を入力順に並べた有向辺列。"},
        "returnFormat": "tuple[number, list[int], list[int]] | None",
        "returnDescription": "閉路がなければ None。あれば (cost, vertices, edge_ids) で、vertices[0] == vertices[-1]、edge_ids[i] は vertices[i] から vertices[i+1] への入力辺番号。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "string/StringSearch.py": {**COMPLEXITY_BY_MODULE.get("string/StringSearch.py", {}), "kmp_search": "O(N+M)"},
    "graph/EulerianTrail.py": {**COMPLEXITY_BY_MODULE.get("graph/EulerianTrail.py", {}), "eulerian_trail": "O(E log E) with lexicographic=True、otherwise O(V+E)", "eulerian_cycle": "O(E log E) with lexicographic=True、otherwise O(V+E)"},
    "graph_flow/MaxFlow.py": {**COMPLEXITY_BY_MODULE.get("graph_flow/MaxFlow.py", {}), "residual_graph": "O(V+E)", "min_cut_edges": "O(V+E)"},
    "range_query/StaticRangeFrequency.py": {"StaticRangeFrequency": "構築 O(N)", "count": "O(log N)", "kth": "O(1)", "positions": "O(K) to create returned tuple"},
    "tree_query/TreeMo.py": {"TreeMo": "構築 O(V log V)", "lca": "O(log V)", "add_query": "O(log V)", "order": "O(Q log Q)", "run": "O((V+Q) sqrt(Q) C + Q G) typical"},
    "tree_query/TreeMonoid.py": {"TreeMonoid": "構築 O(V)", "set": "O(log V)", "get": "O(1)", "path_prod": "O(log^2 V)", "subtree_prod": "O(log V)"},
    "tree/SubtreeDiameter.py": {"subtree_diameters": "O(V) time、O(V) memory"},
    "geometry/ConvexLayers.py": {"convex_layers": "O(N log² N)。keep_collinear=False は最悪 O(N² log N)。追加空間 O(N)。N は入力点数。", "onion_depth": "O(N log² N)。keep_collinear=False は最悪 O(N² log N)。追加空間 O(N)。N は入力点数。"},
    "geometry/Delaunay.py": {"delaunay_edges": "O(N log N)、追加空間 O(N)。N は入力点数。整数演算を定数時間とする。"},
    "geometry/EuclideanMST.py": {"euclidean_mst": "O(N log N)、追加空間 O(N)。N は入力点数。整数演算を定数時間とする。"},
    "geometry/LineGeometry.py": {"projection": "O(1)", "reflection": "O(1)", "distance_to_line": "O(1)", "line_intersection": "O(1)"},
    "graph_enumeration/MinimumCostCycle.py": {"minimum_cost_cycle": "O(V E log V) time、O(V+E) memory"},
})

API_DETAILS_BY_SYMBOL[("tree_query/TreeMonoid.py", "TreeMonoid", "get")] = {
    "description": "指定した頂点に現在保存されているモノイド要素を返す。",
    "argumentDescriptions": {"vertex": "値を読む頂点番号。"},
    "returnFormat": "object",
    "returnDescription": "直近の set、または constructor の values で vertex に設定された値。path の集約値ではない。",
}

MODULE_CAPABILITIES["tree/CentroidDecomposition.py"] = (
    "tree_centroid functionで、木を一点で除いた各連結成分が半分以下になる重心を求められる。",
    "CentroidDecomposition classで、重心分解木の親子関係と各頂点から重心祖先への距離を構築できる。",
    "CentroidDistanceFenwick classで、頂点値の一点更新と距離区間を条件にした総和queryを処理できる。",
)
CLASS_DETAILS_BY_SYMBOL[("tree/CentroidDecomposition.py", "CentroidDecomposition")] = {
    "description": (
        "元の木を重心で再帰的に分割し、重心分解木のparent・depth・childrenと、"
        "各元頂点から重心祖先までの距離情報を構築するclass。頂点値の更新や総和は扱わない。"
    ),
    "constructorCreates": (
        "重心分解木を構築し、root・parent・depth・children・order・pathsから"
        "分解結果を読める状態を作る。treeへ整数Nを渡した場合は、add_edge後にbuildを呼ぶ。"
    ),
    "argumentDescriptions": {
        "tree": "無向木の隣接list、または後からadd_edgeする頂点数N。",
        "build": "隣接listを渡したとき、初期化中に重心分解の構築まで行うか。",
    },
}
CLASS_DETAILS_BY_SYMBOL[("tree/CentroidDecomposition.py", "CentroidDistanceFenwick")].update({
    "argumentDescriptions": {
        "tree": "連結な重みなし木の隣接list。",
        "values": "各頂点の初期値を頂点番号順に並べた長さVのiterable。省略時はすべて0。",
    },
})
API_DETAILS_BY_SYMBOL.update({
    ("tree/CentroidDecomposition.py", None, "tree_centroid"): {
        "description": "頂点を除いた後のすべての連結成分が元の頂点数の半分以下になる centroid を求める。",
        "argumentDescriptions": {"tree": "連結な無向木の隣接 list。"},
        "returnFormat": "list[int]",
        "returnDescription": "条件を満たす centroid 頂点の list。木では一つまたは二つ、空の木では空 list。",
    },
    ("tree/CentroidDecomposition.py", "CentroidDecomposition", "add_edge"): {
        "description": "頂点数Nだけで初期化した未構築の木へ、無向辺first--secondを追加する。",
        "argumentDescriptions": {
            "first": "追加する辺の一方の頂点番号。",
            "second": "追加する辺のもう一方の頂点番号。",
        },
        "returnFormat": "None",
        "returnDescription": "値は返さない。build前の内部隣接listへ無向辺を追加する。",
    },
    ("tree/CentroidDecomposition.py", "CentroidDecomposition", "build"): {
        "description": "登録済みの木から重心分解木と、各頂点から重心祖先への距離情報を構築する。",
        "returnFormat": "int",
        "returnDescription": "重心分解木のrootに対応する、元の木の頂点番号。",
    },
    ("tree/CentroidDecomposition.py", "CentroidDecomposition", "ancestors"): {
        "description": "元の頂点vertexに対する重心祖先を、重心分解木のroot側からvertex自身まで返す。",
        "argumentDescriptions": {"vertex": "元の木の頂点番号。"},
        "returnFormat": "list[tuple[int, int, int]]",
        "returnDescription": (
            "各要素は(centroid, distance, branch)。centroidは重心祖先の元頂点番号、"
            "distanceは元の木での距離、branchはcentroidを除いたときvertexが属する"
            "隣接成分番号。vertex自身の要素だけbranch=-1。"
        ),
    },
    ("tree/CentroidDecomposition.py", "CentroidDecomposition", "bfs_layer"): {
        "description": (
            "重心分解木でdepthがlayer以上の頂点だけを通り、startと同じ連結成分を"
            "元の木上で列挙する。"
        ),
        "argumentDescriptions": {
            "start": "列挙を始める元の木の頂点番号。",
            "layer": "通過を許す重心分解木のdepth下限。",
        },
        "returnFormat": "tuple[list[int], list[int]]",
        "returnDescription": (
            "(vertices, parents)。verticesはstartから列挙した頂点、parents[i]は"
            "その探索木でのvertices[i]の親。parents[0]は-1。startのdepthがlayer未満なら両方空list。"
        ),
        "returnParts": (
            {"name": "vertices", "format": "list[int]", "description": "条件を満たす連結成分の頂点をstartから探索した順に並べたlist。"},
            {"name": "parents", "format": "list[int]", "description": "verticesと同じ長さの探索木の親頂点list。先頭だけ-1。"},
        ),
    },
})
COMPLEXITY_BY_MODULE["tree/CentroidDecomposition.py"] = {
    **COMPLEXITY_BY_MODULE.get("tree/CentroidDecomposition.py", {}),
    "tree_centroid": "O(V) time、O(V) memory",
    "CentroidDecomposition": "O(V log V) time、O(V log V) memory",
    "add_edge": "O(1)",
    "build": "O(V log V) time、O(V log V) memory",
    "ancestors": "O(1)。保持済みlistを返し、その長さはO(log V)",
    "bfs_layer": "O(K)。Kは列挙する頂点数",
    "CentroidDistanceFenwick": "O(V log V)時間・領域。Vは頂点数",
    "add": "O(log^2 V)",
    "set": "O(log^2 V)",
    "query": "O(log^2 V)",
}

API_DETAILS_BY_SYMBOL[("algorithm/RangeQueries.py", "Mo", "add_query")] = {
    "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ をオフライン query として登録する。",
    "argumentDescriptions": {
        "left": "query に含める左端 index。",
        "right": "query に含めない右端 index。",
    },
    "returnFormat": "int",
    "returnDescription": "0 始まりの query ID。run の返り値では同じ index にこの query の答えが入る。",
}


# 第八弾: 静的 range query、凸図形、matching 辺分類と既存 API の補強。
SEARCH_TERMS_BY_MODULE.update({
    "range_query/RangeMajority.py": (
        "区間過半数", "range majority", "Boyer Moore",
    ),
    "range_query/StaticRangeMode.py": (
        "区間最頻値", "range mode", "最頻出要素", "最頻値の位置",
    ),
    "geometry/ConvexPolygon.py": (
        "凸多角形", "point in convex polygon", "内外判定", "接線", "極点", "最大内積", "支持点",
        "最小幅", "回転キャリパー", "平行線", "rotating calipers",
    ),
    "geometry/CircleGeometry.py": (
        "円の交点", "circle intersection", "接点",
    ),
})

SEARCH_TERMS_BY_SYMBOL.update({
    ("graph_matching/BipartiteMatching.py", "allowed_edges"): (
        "allowed edge", "最大マッチングに使える辺",
    ),
    ("graph_matching/BipartiteMatching.py", "essential_edges"): (
        "essential edge", "必須マッチング辺",
    ),
    ("tree/LCA.py", "path_intersection"): (
        "パス交差", "tree path intersection", "共通区間",
    ),
    ("graph_connectivity/FunctionalGraph.py", "first_meeting"): (
        "同期移動", "functional graph meeting", "初回合流",
    ),
})

MODULE_CAPABILITIES.update({
    "range_query/RangeMajority.py": (
        "半開区間で要素数の半分を超えて現れる値と、その正確な出現回数を求める。",
        "setで1要素を置き換えられる。指定した値の出現回数だけを数えることもできる。",
        "更新前は出現位置の二分探索、更新後は値ごとの平衡木で候補の出現回数を確認する。答えをランダムに推測しない。",
    ),
    "range_query/StaticRangeMode.py": (
        "区間内で最も多く現れる値と回数を求める。同率なら先に現れた値を選ぶ。",
        "値の代わりに、その値が区間内で最初に現れる位置を取得できる。",
    ),
    "geometry/ConvexPolygon.py": (
        "点が凸多角形の内部・境界・外部のどこにあるかを判定する。",
        "指定した方向との内積が最大になる頂点を求める。",
        "外部の点から引いた 2 本の接線の接点を求める。",
        "凸多角形全体を平行な 2 直線で挟むときの最小幅を求める。",
    ),
    "geometry/CircleGeometry.py": (
        "円と無限直線、二つの円の交点を求められる。",
        "円の外の点から引いた接線が円に触れる一つまたは二つの接点を求められる。",
    ),
})

CLASS_DETAILS_BY_SYMBOL.update({
    ("range_query/RangeMajority.py", "RangeMajority"): {
        "description": "区間の過半数候補を異なる値同士の打ち消しで絞り、出現回数を数えて厳密に検証する。点更新にも対応する。",
        "constructorCreates": "valuesをコピーして保持する。majorityで過半数の値と回数、countで指定値の回数を取得し、setで要素を変更できる。",
        "argumentDescriptions": {"values": "検索対象の列。要素は辞書のキーに使える値。整数・文字列・tuple・Noneなどを扱える。"},
    },
    ("range_query/StaticRangeMode.py", "StaticRangeMode"): {
        "description": "更新のない配列で、区間の最頻値とその最初の位置を求める。",
        "constructorCreates": "配列をコピーし、区間を一つずつ指定して最頻値・位置・出現回数を調べられるようにする。",
        "argumentDescriptions": {
            "values": "辞書のキーに使える値の列。大小比較は不要。",
            "block_size": "ブロック幅 B。正整数を指定する。省略時は配列長 N の平方根を切り捨てた値（最小 1）。",
        },
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon"): {
        "description": "周に沿って並べた頂点から、繰り返し検索するための凸多角形を作る。",
        "constructorCreates": "location で点の位置、support で内積が最大の頂点、tangents で外部からの接点、min_width で最小幅を求められる。構築後に頂点は変更しない。",
        "argumentDescriptions": {
            "polygon": "時計回りまたは反時計回りの座標 (x, y) の列。始点の再掲、連続する重複、辺の途中の点も可。",
            "validate": "True なら閉じ点を除いた後に 3 点以上ある場合、曲がる向きの不一致や面積 0 を ValueError にする。自己交差は検査しない。",
        },
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("range_query/RangeMajority.py", "RangeMajority", "count"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ に value が現れる回数を返す。",
        "argumentDescriptions": {"value": "数える値。", "left": "含める左端 index。", "right": "含めない右端 index。"},
        "returnFormat": "int",
        "returnDescription": "指定区間で values[i] == value を満たす index i の個数。",
    },
    ("range_query/RangeMajority.py", "RangeMajority", "set"): {
        "description": "index番目の要素をvalueへ置き換える。以後の問い合わせには新しい値を反映する。",
        "argumentDescriptions": {"value": "辞書のキーに使える新しい値。Noneも可。"},
        "returnFormat": "None", "returnDescription": "値は返さない。指定位置だけを変更し、列の長さは変えない。",
    },
    ("range_query/RangeMajority.py", "RangeMajority", "tolist"): {
        "description": "更新を反映した現在の列を取得する。",
        "returnFormat": "list[object]", "returnDescription": "長さNの新しいlist。result[i]は現在のi番目の値。要素自身はコピーしない。",
    },
    ("range_query/RangeMajority.py", "RangeMajority", "__str__"): {
        "description": "現在の列を添字順に表示する。",
        "returnFormat": "str", "returnDescription": "tolist()と同じ内容のlist表記。問い合わせや更新の状態は変えない。",
    },
    ("range_query/RangeMajority.py", "RangeMajority", "__repr__"): {
        "description": "型名と現在の列を表示する。",
        "returnFormat": "str", "returnDescription": "RangeMajority([...])形式の文字列。中身はtolist()と同じ。",
    },
    ("range_query/RangeMajority.py", "RangeMajority", "majority"): {
        "description": r"半開区間 $[\mathrm{left},\mathrm{right})$ に長さの半分を超えて現れる値を探す。",
        "argumentDescriptions": {"left": "含める左端 index。", "right": "含めない右端 index。"},
        "returnFormat": "tuple[object, int] | None",
        "returnDescription": "厳密な過半数があれば (value, count)。なければ None。空区間も None。value自体がNoneなら(None, count)を返す。",
        "returnParts": (
            {"name": "value", "format": "object", "description": "区間内で厳密な過半数を占める唯一の値。"},
            {"name": "count", "format": "int", "description": "その value が指定区間に現れる正確な回数。"},
        ),
    },
    ("range_query/RangeMajority.py", "RangeMajority", "is_majority"): {
        "description": "value が指定半開区間の厳密な過半数か判定する。",
        "argumentDescriptions": {"value": "調べる値。", "left": "含める左端 index。", "right": "含めない右端 index。"},
        "returnFormat": "bool", "returnDescription": "valueの出現回数が区間長の半分を超えるならTrue。空区間ならFalse。",
        "returnFormat": "bool",
        "returnDescription": "value の出現数が (right-left)/2 より大きければ True。",
    },
    ("range_query/StaticRangeMode.py", "StaticRangeMode", "count"): {
        "description": "半開区間 [left, right) に value がいくつあるか数える。",
        "argumentDescriptions": {"value": "数えたい値。", "left": "区間の先頭。", "right": "区間の末尾の次。"},
        "returnFormat": "int",
        "returnDescription": "区間内で value に等しい要素の個数。空区間や見つからない場合は 0。",
    },
    ("range_query/StaticRangeMode.py", "StaticRangeMode", "mode"): {
        "description": "半開区間 [left, right) で最も多く現れる値と回数を返す。",
        "argumentDescriptions": {"left": "区間の先頭。", "right": "区間の末尾の次。"},
        "returnFormat": "tuple[object | None, int]",
        "returnDescription": "同率なら先に現れる値を選ぶ。空区間は (None, 0)。",
        "returnParts": (
            {"name": "value", "format": "object | None", "description": "最頻値。配列の要素が None の場合もある。"},
            {"name": "count", "format": "int", "description": "最頻値の出現回数。空区間のときだけ 0。"},
        ),
    },
    ("range_query/StaticRangeMode.py", "StaticRangeMode", "mode_index"): {
        "description": "半開区間 [left, right) で最頻値が最初に現れる位置と回数を返す。",
        "argumentDescriptions": {"left": "区間の先頭。", "right": "区間の末尾の次。"},
        "returnFormat": "tuple[int | None, int]",
        "returnDescription": "同率なら区間内で最も左の位置を選ぶ。空区間は (None, 0)。",
        "returnParts": (
            {"name": "index", "format": "int | None", "description": "元の配列での添字。区間の先頭からの距離ではない。空区間なら None。"},
            {"name": "count", "format": "int", "description": "その値の区間内の出現回数。空区間なら 0。"},
        ),
    },
    ("range_query/StaticRangeMode.py", "StaticRangeMode", "modes"): {
        "description": "ブロック単位の最頻値の表を初回の参照時に作る。",
        "returnFormat": "list[list[object | None]]",
        "returnDescription": "modes[i][j] はブロック i の先頭からブロック j の末尾までの最頻値。i > j の欄は None。表は共有する。",
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon", "location"): {
        "description": "点が凸多角形の内部・境界・外部のどこにあるか判定する。",
        "argumentDescriptions": {"point": "判定する (x, y)。"},
        "returnFormat": "int",
        "returnDescription": "内部なら 1、辺または頂点上なら 0、外部なら -1。",
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon", "contains"): {
        "description": "点が凸多角形に含まれるか bool で返す。",
        "argumentDescriptions": {"point": "判定する (x, y)。", "boundary": "True なら辺・頂点上も含むとみなす。"},
        "returnFormat": "bool",
        "returnDescription": "内部なら True。境界上では boundary の値、外部なら False。",
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon", "support"): {
        "description": "指定した方向に最も突き出た頂点を求める。",
        "argumentDescriptions": {"direction": "方向ベクトル (dx, dy)。長さを 1 にする必要はない。"},
        "returnFormat": "tuple[int, int] | None",
        "returnDescription": "`x * dx + y * dy` が最大になる頂点 (x, y)。同点なら座標の辞書順で最小の点。方向が (0, 0) なら全頂点が同点。空なら None。",
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon", "tangents"): {
        "description": "外部の点から凸多角形に引いた 2 本の接線の接点を求める。",
        "argumentDescriptions": {"point": "接線を引く点 P の座標 (x, y)。"},
        "returnFormat": "tuple[tuple[int, int], tuple[int, int]] | None",
        "returnDescription": "接点の組 (a, b)。辺と重なるときは P に近い端点。P が内部・境界上、または頂点が空なら None。",
        "returnParts": (
            {"name": "a", "format": "tuple[int, int]", "description": "P から a へ向かうと、多角形全体が進行方向の右側か直線上にある。"},
            {"name": "b", "format": "tuple[int, int]", "description": "P から b へ向かうと、多角形全体が進行方向の左側か直線上にある。"},
        ),
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon", "min_width"): {
        "description": "凸多角形全体を挟む平行な 2 直線の間隔を、向きを自由に選んで最小にする。",
        "returnFormat": "float",
        "returnDescription": "2 直線の距離の最小値。空・1 点・線分では 0.0。",
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon", "min_width2"): {
        "description": "整数座標の凸多角形で、最小幅の二乗を丸めずに求める。",
        "returnFormat": "fractions.Fraction",
        "returnDescription": "最小幅の二乗を表す既約分数。空・1 点・線分では 0。分子は numerator、分母は denominator で取り出せる。",
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon", "tolist"): {
        "description": "保持している頂点列のコピーを得る。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "末尾の閉じ点を 1 つ除いた反時計回りの座標列。途中の共線点や連続する重複は残す。",
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon", "__str__"): {
        "description": "保持している頂点を周回順に表示する。",
        "returnFormat": "str", "returnDescription": "tolist() と同じ頂点列の文字列表現。",
    },
    ("geometry/ConvexPolygon.py", "ConvexPolygon", "__repr__"): {
        "description": "型名と頂点列を表示する。",
        "returnFormat": "str", "returnDescription": "ConvexPolygon([...]) の括弧内に頂点列が並ぶ。",
    },
    ("geometry/CircleGeometry.py", None, "circle_line_intersections"): {
        "description": "円と、二点を通る無限直線の共有点を求める。線分との交差判定ではない。",
        "argumentDescriptions": {"center": "円の中心 (x, y)。", "radius": "0 以上の半径。", "line_start": "直線上の一点。", "line_end": "直線上の異なる一点。", "eps": "接するかを判定する許容誤差。"},
        "returnFormat": "list[tuple[float, float]]",
        "returnDescription": "交点を 0、1、2 個含む list。二交点は line_start から line_end へ進む順。",
    },
    ("geometry/CircleGeometry.py", None, "circle_circle_intersections"): {
        "description": "二つの円の共有点を求める。",
        "argumentDescriptions": {"first_center": "一つ目の円の中心。", "first_radius": "一つ目の半径。", "second_center": "二つ目の円の中心。", "second_radius": "二つ目の半径。", "eps": "一致・接触判定の許容誤差。"},
        "returnFormat": "list[tuple[float, float]] | None",
        "returnDescription": "交点が有限なら 0、1、2 点の list。二円が一致し共有点が無限個なら None。",
    },
    ("geometry/CircleGeometry.py", None, "tangent_points"): {
        "description": "point から円へ引ける接線について、円上の接点を求める。",
        "argumentDescriptions": {"center": "円の中心。", "radius": "0 以上の半径。", "point": "接線を引く点。", "eps": "円上・内部判定の許容誤差。"},
        "returnFormat": "list[tuple[float, float]]",
        "returnDescription": "point が円内なら空 list、円上なら point 一つ、円外なら二つの接点。",
    },
    ("tree/LCA.py", "LCA", "on_path"): {
        "description": "first から second へ進むときに vertex を通るか調べる。",
        "argumentDescriptions": {"vertex": "調べる頂点。", "first": "経路の一端。", "second": "経路の他端。"},
        "returnFormat": "bool",
        "returnDescription": "3頂点が同じ木にあり、vertex が両端を含む経路上なら True。",
    },
    ("tree/LCA.py", "LCA", "path_intersection"): {
        "description": "first と second を結ぶ経路のうち、third と fourth を結ぶ経路と重なる部分を求める。",
        "argumentDescriptions": {"first": "1本目の一端。", "second": "1本目の他端。", "third": "2本目の一端。", "fourth": "2本目の他端。"},
        "returnFormat": "tuple[int, int] | None",
        "returnDescription": "共通部分の両端 (u, v)。順序は不定。1頂点だけなら (v, v)、交わらない場合や成分が異なる場合は None。",
    },
    ("graph_connectivity/FunctionalGraph.py", "FunctionalGraph", "first_meeting"): {
        "description": "2 点から同時に出発し、毎秒 1 歩ずつ進んで初めて同じ頂点にいる時刻を求める。",
        "argumentDescriptions": {"first": "一つ目の開始頂点。", "second": "二つ目の開始頂点。"},
        "returnFormat": "int",
        "returnDescription": "最小の非負整数 t で move(first,t) == move(second,t) となるもの。永遠に会わなければ -1。",
    },
    ("graph_connectivity/FunctionalGraph.py", "FunctionalGraph", "meeting_vertex"): {
        "description": "2 点から同時に出発し、毎秒 1 歩ずつ進んで初めて出会う時刻と頂点を求める。",
        "argumentDescriptions": {"first": "一つ目の開始頂点。", "second": "二つ目の開始頂点。"},
        "returnFormat": "tuple[int, int] | None",
        "returnDescription": "会うなら (time, vertex)。永遠に会わなければ None。",
        "returnParts": (
            {"name": "time", "format": "int", "description": "両方が同じ速度で進んだ最小の辺数。"},
            {"name": "vertex", "format": "int", "description": "その時刻に両方がいる頂点番号。"},
        ),
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "allowed_edges"): {
        "description": "少なくとも一つの最大マッチングに含められる辺を列挙する。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "隣接リストから構築した場合は元の頂点番号のペア(u, v)、それ以外は各側の番号による(left, right)の列。同じ端点対を重複追加していても一度だけ返す。",
    },
    ("graph_matching/BipartiteMatching.py", "BipartiteMatching", "essential_edges"): {
        "description": "すべての最大マッチングに必ず含まれる辺を列挙する。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "隣接リストから構築した場合は元の頂点番号のペア(u, v)、それ以外は各側の番号による(left, right)の列。現在solveが選んだ辺のうち、どの最大マッチングにも必要なもの。",
    },
    ("algorithm/Sorting.py", None, "inverse_permutation"): {
        "description": "逆置換を求める。",
        "argumentDescriptions": {"permutation": "0 以上 n 未満を一度ずつ含む長さ n の列。"},
        "returnFormat": "list[int]",
        "returnDescription": "inverse[permutation[i]] == i を満たす長さ n の置換。",
    },
    ("algorithm/Sorting.py", None, "compose_permutations"): {
        "description": "添字に second、first の順に適用した合成置換を求める。",
        "argumentDescriptions": {"first": "長さ N の置換。", "second": "first と同じ長さの置換。"},
        "returnFormat": "list[int]",
        "returnDescription": "result[i] = first[second[i]] を満たす置換。",
    },
    ("algorithm/Sorting.py", None, "permutation_cycles"): {
        "description": "置換を互いに素な巡回置換に分解する。",
        "argumentDescriptions": {"permutation": "0 以上 N 未満を一度ずつ含む長さ N の列。", "include_fixed": "True なら固定点も長さ 1 の巡回として含める。"},
        "returnFormat": "list[list[int]]",
        "returnDescription": "各巡回は最小の要素から permutation を順にたどった列。巡回同士は先頭の要素の昇順に並ぶ。",
    },
    ("algorithm/Sorting.py", None, "permutation_power"): {
        "description": "置換の整数乗を求める。",
        "argumentDescriptions": {"permutation": "0 以上 N 未満を一度ずつ含む長さ N の列。", "exponent": "整数。負の場合は逆置換を用いる。"},
        "returnFormat": "list[int]",
        "returnDescription": "result[i] は i に置換または逆置換を abs(exponent) 回適用した結果。指数 0 なら恒等置換。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "range_query/RangeMajority.py": {
        "RangeMajority": "O(N)時間・領域。Nは列の長さ。hash・等値比較をO(1)とする",
        "set": "初めて値を変更するときO(N)、以降は期待O(log(N+1))、最悪O(N)。同じ値ならO(1)。hash・等値比較をO(1)とする",
        "count": "更新前O(log(N+1))。更新後は期待O(log(N+1))、最悪O(N)。hash・等値比較をO(1)とする",
        "majority": "更新前O(log(N+1))。更新後は期待O(log(N+1))、最悪O(N)。hash・等値比較をO(1)とする",
        "is_majority": "更新前O(log(N+1))。更新後は期待O(log(N+1))、最悪O(N)。hash・等値比較をO(1)とする",
        "tolist": "O(N)時間・追加領域", "__str__": "O(N+出力文字数)", "__repr__": "O(N+出力文字数)",
    },
    "range_query/StaticRangeMode.py": {
        "StaticRangeMode": "期待 O(NK) 時間、O(N + K²) 領域。K = ceil(N/B) はブロック数。値が2種類以下または全て異なる場合は時間・領域ともに O(N)",
        "count": "期待 O(log(N+1))。ハッシュと等値比較は O(1) とする",
        "mode": "O(B)。B はブロック幅。値が2種類以下または全て異なる場合は O(1)",
        "mode_index": "O(B)。B はブロック幅。値が2種類以下または全て異なる場合は O(1)",
        "modes": "初回 O(K²) 時間・領域、以後 O(1)。K はブロック数",
    },
    "geometry/ConvexPolygon.py": {
        "ConvexPolygon": "O(N) 時間・領域。N は入力頂点数",
        "location": "O(log(N+2))", "contains": "O(log(N+2))",
        "support": "O(log(N+2))", "tangents": "O(log(N+2))",
        "min_width": "O(N) 時間・追加領域 O(1)", "min_width2": "O(N) 時間・追加領域 O(1)",
        "tolist": "O(N)", "__str__": "O(N+出力長)", "__repr__": "O(N+出力長)",
    },
    "geometry/CircleGeometry.py": {"circle_line_intersections": "O(1)", "circle_circle_intersections": "O(1)", "tangent_points": "O(1)"},
    "algorithm/Sorting.py": {**COMPLEXITY_BY_MODULE.get("algorithm/Sorting.py", {}), "inverse_permutation": "O(N)", "compose_permutations": "O(N)", "permutation_cycles": "O(N)", "permutation_power": "O(N)"},
    "tree/LCA.py": {**COMPLEXITY_BY_MODULE.get("tree/LCA.py", {}), "on_path": "O(1)", "path_intersection": "O(1)"},
    "graph_connectivity/FunctionalGraph.py": {
        "FunctionalGraph": "O(N) 時間・空間",
        "move": "閉路に着く前は O(log N)、閉路上は O(1)。整数演算を O(1) とする",
        "dist": "O(1)",
        "root": "O(1)",
        "in_cycle": "O(1)",
        "cycle_size": "O(1)",
        "reachable_size": "O(1)",
        "get_cycle": "O(1)",
        "lca": "O(log N)",
        "subtree": "O(1)",
        "vertex_at": "O(1)",
        "first_meeting": "O(log N)",
        "meeting_vertex": "O(log N)",
    },
    "graph_matching/BipartiteMatching.py": {**COMPLEXITY_BY_MODULE.get("graph_matching/BipartiteMatching.py", {}), "allowed_edges": "期待 O(V+E) ＋ solve()", "essential_edges": "O(V+E) ＋ solve()"},
})


# 第九弾: distinct・重み付きWavelet Matrix・bridge forestとflow/dominator query。
SEARCH_TERMS_BY_MODULE.update({
    "range_query/StaticRangeDistinct.py": (
        "区間distinct", "range distinct", "異なる値の個数",
    ),
    "range_query/OfflineRangeDistinct.py": (
        "区間distinct", "区間の種類数", "static range count distinct", "異なる値の個数",
    ),
    "range_query/WeightedWaveletMatrix.py": (
        "重み付きWavelet Matrix", "range kth sum", "区間値域和",
    ),
    "graph_connectivity/BridgeForest.py": (
        "橋木", "bridge tree", "橋の本数", "2-edge-connected components",
    ),
})

SEARCH_TERMS_BY_SYMBOL.update({
    ("graph_flow/MaxFlow.py", "flow_paths"): (
        "flow decomposition", "フロー分解", "パス復元",
    ),
    ("graph_connectivity/DominatorTree.py", "dominates"): (
        "支配判定", "dominance query",
    ),
})

MODULE_CAPABILITIES.update({
    "range_query/StaticRangeDistinct.py": (
        "区間を一つずつ指定し、その中に何種類の値があるかを数える。",
        "直前の答えを使って次の区間を決められる。",
    ),
    "range_query/OfflineRangeDistinct.py": (
        "すべての区間を先に渡し、それぞれに現れる値の種類数を入力順に受け取る。",
        "同じ値が何度出ても1種類と数える。空区間の答えは0。",
    ),
    "range_query/WeightedWaveletMatrix.py": (
        "位置の半開区間と値の半開区間を同時に指定し、該当要素へ付けた重みの総和を求められる。",
        "値の上限を指定し、該当する要素の個数と重み和を一度の探索で求められる。",
        "区間内で値が小さい方または大きい方からk個を選んだときの重み和を求められる。",
        "weightsを省略すると値自身を重みとし、range sumやk smallest sumにそのまま使える。",
    ),
    "graph_connectivity/BridgeForest.py": (
        "無向グラフを2-edge-connected componentへ縮約し、元の二頂点間にある橋の本数とedge ID列を求められる。",
        "指定した橋を削除すると二頂点が分断されるか、path上のk番目の橋はどれかをqueryできる。",
    ),
})
MODULE_CAPABILITIES["graph_flow/MaxFlow.py"] += (
    "現在流れているflowの値を頂点ごとに確認し、source--sink pathと各pathの流量へ分解できる。",
)
MODULE_CAPABILITIES["graph_connectivity/DominatorTree.py"] += (
    "構築した支配木上でdominates・nearest common dominator・rootからのdominator pathを繰り返しqueryできる。",
)

CLASS_DETAILS_BY_SYMBOL.update({
    ("range_query/StaticRangeDistinct.py", "StaticRangeDistinct"): {
        "description": "区間を指定するたびに、その中に現れる値の種類数を求める。",
        "constructorCreates": "構築時の列について `count(left, right)` を何度でも呼べる。列は更新できない。",
        "argumentDescriptions": {"values": "要素を辞書のキーにできる列。整数、文字列、タプルなどを使える。"},
    },
    ("range_query/WeightedWaveletMatrix.py", "WeightedWaveletMatrix"): {
        "description": "値で安定分割する各levelに重みprefix sumを持つ静的Wavelet Matrix。",
        "constructorCreates": "位置区間・値域・値の順位を条件にした重み和を対数時間で取得できる状態を作る。",
        "argumentDescriptions": {
            "values": "順序比較できる検索keyの列。",
            "weights": "各keyに対応する加算可能な重み。Noneならvalues自身を重みにする。",
        },
    },
    ("graph_connectivity/BridgeForest.py", "BridgeForest"): {
        "description": "LowLinkと2-edge-connected component分解からbridge forestとbinary liftingを構築する。",
        "constructorCreates": "元の頂点番号とedge IDを保ったまま、橋のpath queryを処理できる状態を作る。",
        "argumentDescriptions": {
            "n": "0からn-1までの頂点を持つ無向グラフの頂点数。",
            "edges": "(u, v)を入力順に並べた無向辺列。位置がedge IDになる。多重辺も許す。",
        },
    },
    ("graph_connectivity/DominatorTree.py", "DominatorTree"): {
        "description": "有向グラフのimmediate dominator treeを作り、Euler順とbinary liftingで支配関係をqueryする。",
        "constructorCreates": "rootから到達できる頂点についてdominates・nearest_common_dominator・dominator_pathを使える状態を作る。",
        "argumentDescriptions": {
            "graph": "graph[u]にuから出る行き先、または先頭要素が行き先のtupleを並べた有向隣接list。",
            "root": "すべての支配関係の始点。",
        },
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("range_query/OfflineRangeDistinct.py", None, "range_distinct"): {
        "description": "各区間に何種類の値があるかを一括で数える。同じ値の出現回数は問わない。",
        "argumentDescriptions": {
            "values": "長さ N の列。要素を辞書のキーにできれば、大小比較は不要。",
            "queries": "半開区間 [left, right) を表す端点の組を Q 個並べたもの。0 ≤ left ≤ right ≤ N を満たさない場合は ValueError。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さ Q のリスト。result[i] は i 番目の区間に現れる値の種類数。空区間は 0、問い合わせがなければ空リスト。",
    },
    ("range_query/StaticRangeDistinct.py", "StaticRangeDistinct", "count"): {
        "description": "半開区間 [left, right) に含まれる値の種類数を数える。範囲外なら IndexError。",
        "argumentDescriptions": {"left": "区間に含める左端。", "right": "区間に含めない右端。列の長さまで指定できる。"},
        "returnFormat": "int",
        "returnDescription": "set(values[left:right])の要素数。空区間では0。",
    },
    ("range_query/WeightedWaveletMatrix.py", "WeightedWaveletMatrix", "total"): {
        "description": "指定した位置の半開区間にある全要素の重み和を返す。",
        "argumentDescriptions": {"left": "含める左端index。", "right": "含めない右端index。"},
        "returnFormat": "number",
        "returnDescription": "weights[left:right]の総和。weights省略時はvaluesの区間和。",
    },
    ("range_query/WeightedWaveletMatrix.py", "WeightedWaveletMatrix", "sum_lt"): {
        "description": r"位置が $[\mathrm{left},\mathrm{right})$ にあり、valueがupper未満である要素の重みを合計する。",
        "argumentDescriptions": {"left": "含める位置の左端。", "right": "含めない位置の右端。", "upper": "含めない値の上端。"},
        "returnFormat": "number",
        "returnDescription": "条件を満たす各indexに対応するweightの総和。",
    },
    ("range_query/WeightedWaveletMatrix.py", "WeightedWaveletMatrix", "count_sum_lt"): {
        "description": "位置区間内で値がupper未満の要素を選び、個数と重み和を一度の探索で求める。",
        "argumentDescriptions": {"left": "含める位置の左端。", "right": "含めない位置の右端。", "upper": "含めない値の上端。"},
        "returnFormat": "tuple[int, number]",
        "returnDescription": "(count, total)。countは条件を満たす要素数、totalはその要素に対応するweightsの総和。weights省略時はvalues自身の総和。該当要素がなければ(0, 0)。",
    },
    ("range_query/WeightedWaveletMatrix.py", "WeightedWaveletMatrix", "range_sum"): {
        "description": r"位置が $[\mathrm{left},\mathrm{right})$、valueが $[\mathrm{lower},\mathrm{upper})$ にある要素の重みを合計する。",
        "argumentDescriptions": {"left": "含める位置の左端。", "right": "含めない位置の右端。", "lower": "含める値の下端。", "upper": "含めない値の上端。"},
        "returnFormat": "number",
        "returnDescription": "位置と値域の両条件を満たす各indexに対応するweightの総和。",
    },
    ("range_query/WeightedWaveletMatrix.py", "WeightedWaveletMatrix", "sum_k_smallest"): {
        "description": "位置区間の要素をvalue昇順に並べ、先頭k個に対応する重みを合計する。",
        "argumentDescriptions": {"left": "含める位置の左端。", "right": "含めない位置の右端。", "k": "選ぶ要素数。0から区間長まで。"},
        "returnFormat": "number",
        "returnDescription": "k個の重み和。同じvalue同士は元のindex順で選ぶ。k=0なら0。",
    },
    ("range_query/WeightedWaveletMatrix.py", "WeightedWaveletMatrix", "sum_k_largest"): {
        "description": "位置区間の要素をvalue降順に見て、先頭k個に対応する重みを合計する。",
        "argumentDescriptions": {"left": "含める位置の左端。", "right": "含めない位置の右端。", "k": "選ぶ要素数。0から区間長まで。"},
        "returnFormat": "number",
        "returnDescription": "valueが大きい側のk個の重み和。境界の同値要素は元のindexが後のものから選ぶ。k=0なら0。",
    },
    ("graph_connectivity/BridgeForest.py", "BridgeForest", "bridge_distance"): {
        "description": "元の二頂点を結ぶpathが必ず通る橋の本数を返す。",
        "argumentDescriptions": {"first": "一端の元頂点番号。", "second": "他端の元頂点番号。"},
        "returnFormat": "int",
        "returnDescription": "同じ連結成分ならpath上の橋の本数。もともと非連結なら-1。",
    },
    ("graph_connectivity/BridgeForest.py", "BridgeForest", "bridge_path"): {
        "description": "firstからsecondへ進むときに通る橋を順番に列挙する。",
        "argumentDescriptions": {"first": "pathの始点。", "second": "pathの終点。"},
        "returnFormat": "list[int] | None",
        "returnDescription": "橋のedge IDをfirst側から順に並べたlist。同じ2-edge-connected componentなら空list、非連結ならNone。",
    },
    ("graph_connectivity/BridgeForest.py", "BridgeForest", "kth_bridge"): {
        "description": "firstからsecondへ進むpathでk番目に通る橋を返す。",
        "argumentDescriptions": {"first": "pathの始点。", "second": "pathの終点。", "k": "0始まりの橋の順番。"},
        "returnFormat": "int",
        "returnDescription": "constructorへ渡したedges内のedge ID。非連結や範囲外のkは例外。",
    },
    ("graph_connectivity/BridgeForest.py", "BridgeForest", "is_bridge_separator"): {
        "description": "指定edgeを一本削除したとき、もともと連結なfirstとsecondが別成分になるか判定する。",
        "argumentDescriptions": {"edge_id": "constructorへ渡したedges内の位置。", "first": "調べる一方の頂点。", "second": "調べる他方の頂点。"},
        "returnFormat": "bool",
        "returnDescription": "edge_idが橋で、その両側にfirstとsecondが分かれる場合だけTrue。もともと非連結ならFalse。",
    },
    ("graph_flow/MaxFlow.py", "MaxFlowGraph", "flow_value"): {
        "description": "現在のflowについて、sourceから外へ出る流量からsourceへ入る流量を引いた正味値を求める。",
        "argumentDescriptions": {"source": "正味流出量を調べる頂点。sinkで呼ぶと通常は負のflow値になる。"},
        "returnFormat": "number",
        "returnDescription": "元の有向辺に現在流れているflowのnet outflow。",
    },
    ("graph_flow/MaxFlow.py", "MaxFlowGraph", "flow_paths"): {
        "description": "現在の正のflowからsource--sink pathを取り出し、各pathに流す量と辺列を復元する。循環flowは返さない。",
        "argumentDescriptions": {"source": "各pathの始点。", "sink": "各pathの終点。"},
        "returnFormat": "list[tuple[number, list[int], list[int]]]",
        "returnDescription": "各要素は(amount, vertices, edge_ids)。verticesはsourceからsinkまで、edge_ids[i]はvertices[i]からvertices[i+1]へ向かう元の辺。amountの総和は保存されたsource--sink flow値。",
        "returnParts": (
            {"name": "amount", "format": "number", "description": "このpathへ割り当てた正の流量。"},
            {"name": "vertices", "format": "list[int]", "description": "sourceとsinkを両方含むpathの頂点列。"},
            {"name": "edge_ids", "format": "list[int]", "description": "頂点間を結ぶadd_edgeの返り値の列。長さはverticesより1短い。"},
        ),
    },
    ("graph_connectivity/DominatorTree.py", "DominatorTree", "dominates"): {
        "description": "rootからvertexへ至るすべての有向pathがdominatorを通るか判定する。",
        "argumentDescriptions": {"dominator": "支配頂点の候補。", "vertex": "支配されるか調べる頂点。"},
        "returnFormat": "bool",
        "returnDescription": "両頂点がrootから到達可能で、dominatorがvertexを支配すればTrue。頂点自身も自身を支配する。",
    },
    ("graph_connectivity/DominatorTree.py", "DominatorTree", "nearest_common_dominator"): {
        "description": "firstとsecondをともに支配する頂点のうち、支配木で最も深いものを返す。",
        "argumentDescriptions": {"first": "一方の頂点。", "second": "他方の頂点。"},
        "returnFormat": "int",
        "returnDescription": "支配木上のLCAにあたる頂点番号。どちらかがrootから到達不能なら-1。",
    },
    ("graph_connectivity/DominatorTree.py", "DominatorTree", "dominator_path"): {
        "description": "vertexを支配する全頂点をrootからvertexの順に返す。",
        "argumentDescriptions": {"vertex": "支配頂点列を求める頂点。"},
        "returnFormat": "list[int]",
        "returnDescription": "rootとvertexを両方含むimmediate dominator tree上のpath。到達不能なら空list。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "range_query/StaticRangeDistinct.py": {"StaticRangeDistinct": "期待 O(N log(N+2)) 時間・O(N log(N+2)) 空間", "count": "O(log(N+2))"},
    "range_query/OfflineRangeDistinct.py": {"range_distinct": "期待 O((N+Q) log(L+2)) 時間・O(N+Q) 空間。L は空でない区間の左端の種類数。"},
    "range_query/WeightedWaveletMatrix.py": {"WeightedWaveletMatrix": "構築 O(N log S) time・O(N log S) memory", "total": "O(1)", "sum_lt": "O(log S)", "count_sum_lt": "O(log S)。Sは異なる値の種類数。", "range_sum": "O(log S)", "sum_k_smallest": "O(log S)", "sum_k_largest": "O(log S)"},
    "graph_connectivity/BridgeForest.py": {"BridgeForest": "構築 O((V+E) log V) time・O(V log V+E) memory", "bridge_distance": "O(log V)", "bridge_path": "O(log V+K)", "kth_bridge": "O(log V)", "is_bridge_separator": "O(1)"},
    "graph_flow/MaxFlow.py": {**COMPLEXITY_BY_MODULE.get("graph_flow/MaxFlow.py", {}), "flow_value": "O(E)", "flow_paths": "O(E(V+E)) worst、返すpath数はO(E)"},
    "graph_connectivity/DominatorTree.py": {**COMPLEXITY_BY_MODULE.get("graph_connectivity/DominatorTree.py", {}), "DominatorTree": "構築 O((V+E) alpha(V)+V log V)", "dominates": "O(1)", "nearest_common_dominator": "O(log V)", "dominator_path": "O(K)"},
})


# 順列のstrong common intervalを表す順列木。
SEARCH_TERMS_BY_MODULE.update({
    "algorithm/PermutationTree.py": (
        "順列木",
        "common interval decomposition tree",
        "strong interval tree",
        "共通区間",
    ),
})

MODULE_CAPABILITIES.update({
    "algorithm/PermutationTree.py": (
        "順列の区間のうち、値が連続する整数の集合になるものを共通区間と呼ぶ。",
        "共通区間を順列木で表し、区間ごとの位置と値域を求める。",
        "すべての共通区間を列挙する。個数だけなら列挙せずに求められる。",
    ),
})

CLASS_DETAILS_BY_SYMBOL.update({
    ("algorithm/PermutationTree.py", "PermutationTree"): {
        "description": "ほかの共通区間と部分的に重ならない共通区間を、包含関係に従って木にする。",
        "constructorCreates": "根の番号は `root`。節点 v は半開区間 `[left[v], right[v])` を表し、最小値と最大値は `minimum[v]`、`maximum[v]`。",
        "argumentDescriptions": {
            "permutation": "0 以上 N 未満の各整数を 1 回ずつ含む、空でない順列。",
        },
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("algorithm/PermutationTree.py", "PermutationTree", "children"): {
        "description": "指定した節点の子を左から順に求める。",
        "returnFormat": "list[int]",
        "returnDescription": "子の節点番号を並べたリスト。葉なら `[]`。リストを変更しても木には影響しない。",
        "argumentDescriptions": {
            "node": "親となる節点の番号。",
        },
    },
    ("algorithm/PermutationTree.py", "PermutationTree", "count_intervals"): {
        "description": "共通区間を列挙せずに数える。",
        "returnFormat": "int",
        "returnDescription": "長さ 1 の各区間と順列全体を含む共通区間の総数。",
    },
    ("algorithm/PermutationTree.py", "PermutationTree", "intervals"): {
        "description": "順列のすべての共通区間を半開区間で列挙する。",
        "returnFormat": "list[tuple[int, int]]",
        "returnDescription": "各要素は半開区間 `[left, right)` を表す 2 整数。`permutation[left:right]` の値は連続する整数になる。区間は辞書順とは限らない。",
    },
    ("algorithm/PermutationTree.py", "PermutationTree", "tolist"): {
        "description": "各節点の情報を節点番号順に並べる。",
        "returnFormat": "list[dict[str, object]]",
        "returnDescription": "第 i 要素は節点 i の辞書。`kind` は種類を示す文字列、`left` と `right` は区間の端点、`minimum` と `maximum` は区間の最小値と最大値、`parent` は親の番号、`children` は子の番号のリスト。",
    },
    ("algorithm/PermutationTree.py", "PermutationTree", "__str__"): {
        "description": "全節点の情報を文字列にする。",
        "returnFormat": "str",
        "returnDescription": "`tolist()` の結果を文字列にしたもの。",
    },
    ("algorithm/PermutationTree.py", "PermutationTree", "__repr__"): {
        "description": "型名と全節点の情報を文字列にする。",
        "returnFormat": "str",
        "returnDescription": "`PermutationTree([...])` 形式の文字列。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "algorithm/PermutationTree.py": {
        "children": "O(C) 時間・領域（C は子の数）",
        "__repr__": "O(N)",
        "PermutationTree": "構築 O(N log N) 時間、O(N) 領域",
        "count_intervals": "O(N)",
        "intervals": "O(N+K) 時間、O(K) 領域（K は共通区間の個数）",
        "tolist": "O(N)",
        "__str__": "O(N)",
    },
})

SEARCH_TERMS_BY_MODULE.update({
    "optimization/ProjectSelection.py": (
        "燃やす埋める",
        "project selection problem",
        "最小カットモデリング",
        "最大閉包",
    ),
})

SEARCH_TERMS_BY_SYMBOL.update({
    ("optimization/ProjectSelection.py", "add_cost_01"): (
        "含意制約",
        "01禁止",
    ),
    ("optimization/ProjectSelection.py", "add_cost_10"): (
        "含意制約",
        "10禁止",
    ),
})

MODULE_CAPABILITIES.update({
    "optimization/ProjectSelection.py": (
        "0/1変数の一変数コストと二変数コストを合計し、最小コストの割当を求められる。",
        "有限の正負コストをそのまま追加し、同じ変数対の項をbuild時に合算して最小カットへ変換できる。",
        "math.infを禁止する割当へ指定し、非負の有限容量だけを持つMaxFlowGraphを構築できる。",
        "各変数が3状態以上を取るMongeコストにはKProjectSelectionを使える。",
    ),
})

CLASS_DETAILS_BY_SYMBOL.update({
    ("optimization/ProjectSelection.py", "ProjectSelection"): {
        "description": (
            "0/1変数へコストと利益を追加し、合計コスト最小の割当を"
            "s-t最小カットで求める。"
        ),
        "constructorCreates": (
            "variable_count個の0/1変数を持つ空の問題を作る。各add methodで項を追加し、"
            "min_costで最適値と割当を求めるか、buildでMaxFlowGraphへ変換できる。"
        ),
        "argumentDescriptions": {
            "variable_count": "0/1変数の個数。",
        },
    },
    ("optimization/ProjectSelection.py", "KProjectSelection"): {
        "description": (
            "変数ごとに異なる個数の順序付き状態を持つ問題で、一変数コストと"
            "Mongeな二変数コストの合計を最小化する。"
        ),
        "constructorCreates": (
            "sizes[i]個の状態を取る変数iを作る。add_unary_costとadd_pair_costで"
            "コストを追加し、min_costで最適値と各変数の状態番号を求められる。"
        ),
        "argumentDescriptions": {
            "sizes": "sizes[i]が変数iの状態数を表す、各要素が1以上の列。",
        },
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_constant_cost"): {
        "description": "どの割当にも同じ値だけ加わる定数コストを追加する。",
        "argumentDescriptions": {"cost": "追加する有限の正負コスト。"},
        "returnFormat": "None",
        "returnDescription": "問題の定数項へcostを加える。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_constant_profit"): {
        "description": "どの割当でも得られる利益を追加し、合計コストから差し引く。",
        "argumentDescriptions": {"profit": "追加する有限の正負利益。"},
        "returnFormat": "None",
        "returnDescription": "問題の定数項からprofitを引く。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_unary_cost"): {
        "description": "一つの0/1変数が取る状態ごとのコストを追加する。",
        "argumentDescriptions": {
            "variable": "対象の変数。",
            "cost_zero": "変数が0のとき加えるコスト。正負の有限値またはmath.inf。",
            "cost_one": "変数が1のとき加えるコスト。正負の有限値またはmath.inf。",
        },
        "returnFormat": "None",
        "returnDescription": "指定変数の二つの状態へコストを加算する。math.infの状態は禁止される。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_unary_profit"): {
        "description": "一つの0/1変数が取る状態ごとの利益を追加する。",
        "argumentDescriptions": {
            "variable": "対象の変数。",
            "profit_zero": "変数が0のとき得る有限の正負利益。",
            "profit_one": "変数が1のとき得る有限の正負利益。",
        },
        "returnFormat": "None",
        "returnDescription": "指定した利益を対応する状態のコストから差し引く。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_cost_0"): {
        "description": "指定変数が0のときだけ加わるコストを追加する。",
        "argumentDescriptions": {"variable": "対象の変数。", "cost": "0のとき加える正負の有限値またはmath.inf。"},
        "returnFormat": "None",
        "returnDescription": "variable=0のコストへcostを加える。math.infなら0を禁止する。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_cost_1"): {
        "description": "指定変数が1のときだけ加わるコストを追加する。",
        "argumentDescriptions": {"variable": "対象の変数。", "cost": "1のとき加える正負の有限値またはmath.inf。"},
        "returnFormat": "None",
        "returnDescription": "variable=1のコストへcostを加える。math.infなら1を禁止する。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_profit_0"): {
        "description": "指定変数が0のときだけ得られる利益を追加する。",
        "argumentDescriptions": {"variable": "対象の変数。", "profit": "0のとき得る有限の正負利益。"},
        "returnFormat": "None",
        "returnDescription": "variable=0のコストからprofitを引く。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_profit_1"): {
        "description": "指定変数が1のときだけ得られる利益を追加する。",
        "argumentDescriptions": {"variable": "対象の変数。", "profit": "1のとき得る有限の正負利益。"},
        "returnFormat": "None",
        "returnDescription": "variable=1のコストからprofitを引く。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_cost_01"): {
        "description": "firstが0、secondが1の組合せだけにコストを追加する。",
        "argumentDescriptions": {
            "first": "組合せの第1変数。",
            "second": "組合せの第2変数。",
            "cost": "(0, 1)へ加える正負の有限値またはmath.inf。",
        },
        "returnFormat": "None",
        "returnDescription": "同じ変数対の2x2コスト表へ加算する。math.infなら(0, 1)を禁止する。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_cost_10"): {
        "description": "firstが1、secondが0の組合せだけにコストを追加する。",
        "argumentDescriptions": {
            "first": "組合せの第1変数。",
            "second": "組合せの第2変数。",
            "cost": "(1, 0)へ加える正負の有限値またはmath.inf。",
        },
        "returnFormat": "None",
        "returnDescription": "同じ変数対の2x2コスト表へ加算する。math.infなら(1, 0)を禁止する。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_pair_cost"): {
        "description": "二つの0/1変数の組合せ4通りに対応するコスト表を追加する。",
        "argumentDescriptions": {
            "first": "costsの行を選ぶ第1変数。",
            "second": "costsの列を選ぶ第2変数。",
            "costs": "2x2の表。costs[a][b]を(first, second)=(a, b)のとき加える。math.infはその組合せを禁止する。",
        },
        "returnFormat": "None",
        "returnDescription": "同じ変数対の既存表へ4要素を加算する。合算後のsubmodularityはbuild時に検査する。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_pair_profit"): {
        "description": "二つの0/1変数の組合せ4通りに対応する利益表を追加する。",
        "argumentDescriptions": {
            "first": "profitsの行を選ぶ第1変数。",
            "second": "profitsの列を選ぶ第2変数。",
            "profits": "2x2の有限値表。profits[a][b]を(first, second)=(a, b)のとき得る。",
        },
        "returnFormat": "None",
        "returnDescription": "各利益の符号を反転し、同じ変数対のコスト表へ加算する。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_profit_00"): {
        "description": "二変数がともに0のときだけ得られる利益を追加する。",
        "argumentDescriptions": {"first": "第1変数。", "second": "第2変数。", "profit": "(0, 0)で得る有限の正負利益。"},
        "returnFormat": "None",
        "returnDescription": "(first, second)=(0, 0)のコストからprofitを引く。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_profit_11"): {
        "description": "二変数がともに1のときだけ得られる利益を追加する。",
        "argumentDescriptions": {"first": "第1変数。", "second": "第2変数。", "profit": "(1, 1)で得る有限の正負利益。"},
        "returnFormat": "None",
        "returnDescription": "(first, second)=(1, 1)のコストからprofitを引く。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_profit_all_zero"): {
        "description": "指定した全変数が0のときだけ得られる利益を追加する。",
        "argumentDescriptions": {"variables": "同時に0であることを要求する変数のiterable。", "profit": "条件成立時に得る有限の非負利益。"},
        "returnFormat": "None",
        "returnDescription": "一つの補助頂点を使う高次項を問題へ追加する。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "add_profit_all_one"): {
        "description": "指定した全変数が1のときだけ得られる利益を追加する。",
        "argumentDescriptions": {"variables": "同時に1であることを要求する変数のiterable。", "profit": "条件成立時に得る有限の非負利益。"},
        "returnFormat": "None",
        "returnDescription": "一つの補助頂点を使う高次項を問題へ追加する。",
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "build"): {
        "description": "登録した全項を合算・検査し、非負の有限容量だけを持つ最小カット問題へ変換する。",
        "returnFormat": "tuple[MaxFlowGraph, number]",
        "returnDescription": "(graph, offset)。最小コストはoffset + graph.flow(source, sink)。sourceとsinkはProjectSelectionの同名属性を使う。",
        "returnParts": (
            {"name": "graph", "format": "MaxFlowGraph", "description": "登録した目的関数を表す非負有限容量のflow graph。"},
            {"name": "offset", "format": "number", "description": "graphの最小cut値へ足す定数。"},
        ),
    },
    ("optimization/ProjectSelection.py", "ProjectSelection", "min_cost"): {
        "description": "登録した全コストの合計を最小にする0/1割当を求める。",
        "returnFormat": "tuple[number, list[int]]",
        "returnDescription": "(value, assignment)。valueは最小合計コスト、assignment[i]は変数iへ割り当てた0または1。禁止条件が矛盾すればValueError。",
        "returnParts": (
            {"name": "value", "format": "number", "description": "登録した利益を負値として含む最小合計コスト。"},
            {"name": "assignment", "format": "list[int]", "description": "変数番号順の0/1割当。"},
        ),
    },
    ("optimization/ProjectSelection.py", "KProjectSelection", "add_constant_cost"): {
        "description": "どの状態割当にも同じ値だけ加わる定数コストを追加する。",
        "argumentDescriptions": {"cost": "追加する有限の正負コスト。"},
        "returnFormat": "None",
        "returnDescription": "問題の定数項へcostを加える。",
    },
    ("optimization/ProjectSelection.py", "KProjectSelection", "add_constant_profit"): {
        "description": "どの状態割当でも得られる利益を追加する。",
        "argumentDescriptions": {"profit": "追加する有限の正負利益。"},
        "returnFormat": "None",
        "returnDescription": "問題の定数項からprofitを引く。",
    },
    ("optimization/ProjectSelection.py", "KProjectSelection", "add_unary_cost"): {
        "description": "一つの多値変数について、状態ごとのコストを追加する。",
        "argumentDescriptions": {"variable": "対象の変数。", "costs": "長さsizes[variable]の列。costs[state]がその状態で加わるコスト。"},
        "returnFormat": "None",
        "returnDescription": "指定変数の各状態へ対応するコストを加算する。",
    },
    ("optimization/ProjectSelection.py", "KProjectSelection", "add_pair_cost"): {
        "description": "二つの順序付き多値変数の状態の組合せごとのMongeコストを追加する。",
        "argumentDescriptions": {
            "first": "表の行を選ぶ変数。",
            "second": "表の列を選ぶ変数。",
            "costs": "sizes[first]行sizes[second]列のMonge表。costs[x][y]が状態(x, y)のコスト。",
        },
        "returnFormat": "None",
        "returnDescription": "二変数コストを内部の0/1変数と最小カット辺へ追加する。MongeでなければValueError。",
    },
    ("optimization/ProjectSelection.py", "KProjectSelection", "min_cost"): {
        "description": "登録した全コストの合計を最小にする各変数の状態を求める。",
        "returnFormat": "tuple[number, list[int]]",
        "returnDescription": "(value, assignment)。valueは最小合計コスト、assignment[i]は0以上sizes[i]未満の状態番号。",
        "returnParts": (
            {"name": "value", "format": "number", "description": "最小合計コスト。"},
            {"name": "assignment", "format": "list[int]", "description": "変数番号順の状態番号。"},
        ),
    },
})

COMPLEXITY_BY_MODULE.update({
    "optimization/ProjectSelection.py": {
        "ProjectSelection": "構築 O(N) time・O(N) memory",
        "add_constant_cost": "O(1)",
        "add_constant_profit": "O(1)",
        "add_unary_cost": "O(1)",
        "add_unary_profit": "O(1)",
        "add_cost_0": "O(1)",
        "add_cost_1": "O(1)",
        "add_profit_0": "O(1)",
        "add_profit_1": "O(1)",
        "add_cost_01": "期待 O(1)",
        "add_cost_10": "期待 O(1)",
        "add_pair_cost": "期待 O(1)",
        "add_pair_profit": "期待 O(1)",
        "add_profit_00": "期待 O(1)",
        "add_profit_11": "期待 O(1)",
        "add_profit_all_zero": "O(K) time・O(K) memory、Kはvariablesの長さ",
        "add_profit_all_one": "O(K) time・O(K) memory、Kはvariablesの長さ",
        "build": "O(N+P+H) time・O(N+P+H) memory、Pは異なる変数対数、Hは高次項の変数出現数",
        "min_cost": "buildに加えてDinicのworst O(V^2 E)",
        "KProjectSelection": "構築 O(S) time・O(S) memory、S=sum(sizes)",
        "KProjectSelection.add_unary_cost": "O(sizes[variable])",
        "KProjectSelection.add_pair_cost": "O(sizes[first] sizes[second])",
        "KProjectSelection.min_cost": "内部ProjectSelectionのmin_costに加えてO(S)",
    },
})

SEARCH_TERMS_BY_MODULE["graph_flow/PushRelabel.py"] = (
    "プッシュリラベル", "最高ラベル", "Goldberg-Tarjan", "HLPP",
)

MODULE_CAPABILITIES.update({
    "graph_flow/PushRelabel.py": (
        "容量付き有向グラフの最大流を、最高ラベル方式のPush–Relabel法で求める。",
        "流量に上限を付け、同じ始点・終点で続きを流せる。辺の追加後にも再実行できる。",
        "計算後の各辺の流量と、最小カットの始点側を取得できる。",
    ),
    "graph_flow/AdvancedFlow.py": (
        "無向グラフの任意の二頂点間の最小カット値を、Gomory–Hu木のパス上の最小辺重みとして表せる。",
        "始点・終点を指定せず、無向グラフ全体の最小カット値と分割の片側を求められる。",
    ),
})

CLASS_DETAILS_BY_SYMBOL[("graph_flow/PushRelabel.py", "PushRelabel")] = {
    "description": "非負整数容量の有向グラフで最大流と最小カットを求める。高さ最大の頂点を先に処理し、global relabelとgap relabelで探索を省く。",
    "constructorCreates": "n頂点・辺なしのグラフを作る。add_edgeで辺を追加してflowで流し、get_edgeで各辺の流量、min_cutで最小カットの始点側を取得できる。",
    "argumentDescriptions": {"n": "頂点数。非負整数。"},
}

API_DETAILS_BY_SYMBOL.update({
    ("graph_flow/PushRelabel.py", "PushRelabel", "add_vertex"): {
        "description": "辺を持たない頂点を一つ追加する。",
        "returnFormat": "int",
        "returnDescription": "追加した頂点の番号。追加前の頂点数と等しい。",
    },
    ("graph_flow/PushRelabel.py", "PushRelabel", "add_edge"): {
        "description": "sourceからtargetへ、指定した容量の有向辺を一本追加する。初期流量は0。平行辺は別々の辺として保持する。",
        "argumentDescriptions": {"source": "辺の始点。", "target": "辺の終点。", "capacity": "非負整数の容量。固定上限はない。floatのinfは不可。"},
        "returnFormat": "int",
        "returnDescription": "追加した辺のID。追加順に0, 1, 2, …で、get_edgeとchange_edgeへ渡せる。逆辺の内部IDは返さない。",
    },
    ("graph_flow/PushRelabel.py", "PushRelabel", "get_edge"): {
        "description": "指定した辺の両端・容量・現在の流量を取得する。",
        "argumentDescriptions": {"index": "add_edgeが返した辺ID。"},
        "returnFormat": "tuple[int, int, int, int]",
        "returnDescription": "(source, target, capacity, flow)。追加した有向辺の向きで表し、0 <= flow <= capacity。",
        "returnParts": (
            {"name": "source", "format": "int", "description": "辺の始点。"},
            {"name": "target", "format": "int", "description": "辺の終点。"},
            {"name": "capacity", "format": "int", "description": "辺の容量。残余容量ではない。"},
            {"name": "flow", "format": "int", "description": "現在この辺をsourceからtargetへ流れている量。"},
        ),
    },
    ("graph_flow/PushRelabel.py", "PushRelabel", "edges"): {
        "description": "追加したすべての辺の情報をまとめて取得する。",
        "returnFormat": "list[tuple[int, int, int, int]]",
        "returnDescription": "辺ID順のリスト。結果[i]は辺iの(source, target, capacity, flow)で、get_edge(i)と同じ。残余逆辺は含めない。",
    },
    ("graph_flow/PushRelabel.py", "PushRelabel", "change_edge"): {
        "description": "指定した辺の容量と流量を置き換える。変更後も途中の頂点の流量保存が成り立つよう、呼び出し側で整合性を保つ必要がある。",
        "argumentDescriptions": {"index": "add_edgeが返した辺ID。", "capacity": "変更後の非負整数容量。", "flow": "変更後の整数流量。0以上capacity以下。"},
        "returnFormat": "None",
        "returnDescription": "辺と逆辺の残余容量を更新する。最大流は再計算しない。",
    },
    ("graph_flow/PushRelabel.py", "PushRelabel", "flow"): {
        "description": "現在の残余グラフに追加のフローを流す。終了時には余剰流を始点へ戻し、途中の頂点の流入量と流出量を一致させる。",
        "argumentDescriptions": {"source": "流れを送る始点。", "sink": "受け取る終点。sourceとは異なる頂点。", "flow_limit": "今回追加して流す量の上限。非負整数。Noneなら最大限流す。同じ始点・終点で繰り返すと続きを流せる。"},
        "returnFormat": "int",
        "returnDescription": "この呼び出しで追加して流せた量。累計流量ではない。上限0、終点へ到達できない場合、すでに最大まで流した場合は0。辺の流量はget_edgeやedgesで取得できる。",
    },
    ("graph_flow/PushRelabel.py", "PushRelabel", "min_cut"): {
        "description": "正の残余容量の辺をたどってsourceから到達できる頂点を求める。最大流を最後まで流した後は、最小カットの始点側に一致する。",
        "returnFormat": "list[bool]",
        "returnDescription": "長さnのリスト。結果[v]がTrueなら頂点vは始点側。Falseなら反対側。flowを上限付きで途中停止しただけでは最小カットとは限らない。",
    },
    ("graph_flow/AdvancedFlow.py", None, "gomory_hu_tree"): {
        "description": "任意の二頂点間の最小カット値を表すGomory–Hu木を作る。二頂点を結ぶ木のパス上で最小の辺重みが、その二頂点間の最小カット値になる。",
        "argumentDescriptions": {"n": "無向グラフの頂点数。", "edges": "(u, v, capacity)の列。非負整数容量の無向辺を一度ずつ渡す。平行辺を許す。", "flow_class": "nを渡して構築し、add_edge・flow・min_cutを使える最大流クラス。既定はPushRelabel。"},
        "returnFormat": "list[tuple[int, int, int]]",
        "returnDescription": "木の辺(u, parent, cut_value)をu=1, …, n-1の順で並べたリスト。nが0または1なら空。非連結グラフでは重み0の辺も含む。",
    },
    ("graph_flow/AdvancedFlow.py", None, "stoer_wagner_min_cut"): {
        "description": "無向グラフを空でない二組に分け、組をまたぐ辺の重みの合計を最小にする分割を求める。",
        "argumentDescriptions": {"n": "頂点数。", "edges": "(u, v, weight)の列。非負重みの無向辺を一度ずつ渡す。平行辺は重みを合算し、自己ループは無視する。"},
        "returnFormat": "tuple[number, list[int]]",
        "returnDescription": "(cut_value, one_side)。cut_valueは最小カットの重みで、整数重みならint、小数重みならその加算結果の型。one_sideは分割の片側の頂点番号リスト。非連結なら重み0。n=0では(0, [])、n=1では(0, [0])。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "graph_flow/PushRelabel.py": {
        "PushRelabel": "O(V) time・memory。辺追加後の保持領域 O(V+E)",
        "add_vertex": "償却 O(1)",
        "add_edge": "償却 O(1)",
        "get_edge": "O(1)",
        "edges": "O(E) time・memory",
        "change_edge": "O(1)",
        "flow": "O(V^2 sqrt(E))、追加領域 O(V)。辺なしの場合 O(V)",
        "min_cut": "O(V+E) time・O(V) memory",
    },
    "graph_flow/AdvancedFlow.py": {
        "gomory_hu_tree": "V-1回の最大流と O(V(V+E))。最大流1回をTとすると O(VT+V(V+E))",
        "stoer_wagner_min_cut": "O(V^3+E) time・O(V^2) memory",
    },
})

MODULE_CAPABILITIES["tree/HeavyLightDecomposition.py"] = (
    "木のパスを少数の区間に分け、segtreeなどでパス全体の集計・更新を行える。",
    "部分木を一つの半開区間として取得できる。頂点・辺の両方を扱える。",
    "パスをたどる順序と各区間の向きを取得し、行列積や関数合成にも使える。",
)

CLASS_DETAILS_BY_SYMBOL[("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition")] = {
    "description": "木の頂点を並べ替え、パスと部分木を配列上の区間で扱えるようにする。",
    "constructorCreates": "rootを根とするHLDを構築する。indexで値の配置先、subtreeで部分木区間、pathやpath_orderedでパスの区間を取得できる。値の保持・加算・集計は別のデータ構造で行う。",
    "argumentDescriptions": {
        "edge": "空でない木の隣接リスト。edge[v]に隣接頂点の番号を並べ、無向辺を両端へ登録する。重み付きtupleや一般グラフは渡さない。",
        "root": "根にする頂点。部分木と辺の親子関係はこの根を基準に決まる。",
    },
}

API_DETAILS_BY_SYMBOL.update({
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "lca"): {
        "description": "uとvの共通祖先のうち、最も深い頂点を求める。",
        "returnFormat": "int", "returnDescription": "最小共通祖先の頂点番号。u=vならu。",
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "dist"): {
        "description": "uからvまでのパスに含まれる辺の本数を求める。",
        "returnFormat": "int", "returnDescription": "重みを考慮しない距離。u=vなら0。",
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "kth_ancestor"): {
        "description": "vから親方向へk本の辺をたどった頂点を求める。",
        "argumentDescriptions": {"k": "上へ移動する辺数。0ならv自身。"},
        "returnFormat": "int", "returnDescription": "移動先の頂点番号。根を越える場合、またはkが負なら-1。",
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "jump"): {
        "description": "uからvに向かってパス上をk本の辺だけ進む。",
        "argumentDescriptions": {"k": "uから進む辺数。0ならu、dist(u, v)ならv。"},
        "returnFormat": "int", "returnDescription": "移動先の頂点番号。kが負、またはパスの長さを超える場合は-1。",
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "next_on_path"): {
        "description": "uからvへ向かう最初の一辺の行き先を求める。",
        "returnFormat": "int", "returnDescription": "パス上でuの次にある頂点番号。u=vなら-1。",
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "vertices_on_path"): {
        "description": "uからvへたどる順に、パス上の全頂点を列挙する。",
        "returnFormat": "list[int]", "returnDescription": "両端を含む頂点番号のリスト。長さはdist(u, v)+1で、先頭はu、末尾はv。u=vなら[u]。",
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "subtree"): {
        "description": "vを根とする部分木を覆う、一つの半開区間を取得する。部分木加算・部分木和などの対象区間に使う。",
        "argumentDescriptions": {"edge": "Falseならv自身を含む頂点。Trueなら部分木内部の辺だけで、vと親を結ぶ辺は含めない。辺の値は子側の頂点のindexに置く。"},
        "returnFormat": "tuple[int, int]",
        "returnDescription": "l, rを受け取り、HLD順の半開区間 `[l, r)` を使う。edge=Falseなら `[tin[v], tout[v])`、Trueなら `[tin[v]+1, tout[v])`。葉の辺区間は空。",
        "returnParts": (
            {"name": "l", "format": "int", "description": "区間の左端。含む。"},
            {"name": "r", "format": "int", "description": "区間の右端。含まない。"},
        ),
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "path_ordered"): {
        "description": "uからvへたどる順にパスを区間へ分け、各区間を読む方向も返す。行列積・関数合成など、順序で結果が変わる操作に使う。",
        "argumentDescriptions": {"edge": "Falseなら両端を含む頂点、Trueならパス上の辺。辺の値は子側の頂点のindexに置く。Trueのときreverse=Trueは子から親、Falseは親から子へ進む向き。"},
        "returnFormat": "list[tuple[int, int, bool]]",
        "returnDescription": "uからvへの順に並んだ(l, r, reverse)のリスト。各区間は `[l, r)`。reverse=Falseならlからr-1、Trueならr-1からlへ読む。辺の方向別の値は自動変換しないため、必要なら順方向・逆方向の集計値を用意する。u=vかつedge=Trueなら空リスト。",
    },
    ("tree/HeavyLightDecomposition.py", "HeavyLightDecomposition", "vertex"): {
        "description": "HLD順の位置を、元の頂点番号へ戻す。",
        "argumentDescriptions": {"i": "HLD順の配列位置。0以上n未満。"},
        "returnFormat": "int", "returnDescription": "その位置にある頂点rev[i]。vertex(index(v))はvになる。",
    },
})

COMPLEXITY_BY_MODULE["tree/HeavyLightDecomposition.py"] = {
    "HeavyLightDecomposition": "O(N) 時間・領域。Nは頂点数",
    "lca": "O(log N)",
    "dist": "O(log N)",
    "kth_ancestor": "O(log N)",
    "jump": "O(log N)",
    "next_on_path": "O(log N)",
    "vertices_on_path": "O(K log N)。Kは返す頂点数",
    "subtree": "O(1)",
    "path": "O(log N)",
    "path_ordered": "O(log N)",
    "index": "O(1)",
    "vertex": "O(1)",
}

MODULE_CAPABILITIES.update({
    "combinatorics/Langford.py": (
        "1からnを2回ずつ並べ、二つのkの間にk位置を挟む列をO(n)で構築する。",
        "通常版が存在しないnでも、末尾から2番目を穴にするhooked版を構築できる。",
    ),
    "combinatorics/Skolem.py": (
        "1からnを2回ずつ並べ、二つのkの出現位置の差がkとなる列をO(n)で構築する。",
        "通常版に加え、末尾から2番目に一つだけ穴を置くhooked版を扱う。",
    ),
})

SEARCH_TERMS_BY_MODULE.update({
    "combinatorics/Langford.py": ("ラングフォード", "穴あき", "hooked Langford"),
    "combinatorics/Skolem.py": ("スコーレム", "穴あき", "hooked Skolem"),
})

API_DETAILS_BY_SYMBOL.update({
    ("combinatorics/Langford.py", None, "langford"): {
        "description": "1からnを2回ずつ配置し、二つのkの出現位置i < jが$j-i=k+1$となる列を一つ作る。",
        "argumentDescriptions": {
            "n": "使う最大の数。非負整数。",
            "hooked": "Trueなら末尾から2番目に穴を置く。Falseなら穴なし。自動切替ではない。",
        },
        "returnFormat": "list[int] | None",
        "returnDescription": "1からnを各2回含むリスト。通常版は長さ2nで、n mod 4が0または3のとき存在する。穴あり版は長さ2n+1で、n mod 4が1または2のとき存在し、result[2*n-1]だけが0になる。穴も距離に数える。指定した種類が存在しなければNone。n=0は通常版なら[]、穴あり版ならNone。",
    },
    ("combinatorics/Skolem.py", None, "skolem"): {
        "description": "1からnを2回ずつ配置し、二つのkの出現位置i < jが$j-i=k$となる列を一つ作る。",
        "argumentDescriptions": {
            "n": "使う最大の数。非負整数。",
            "hooked": "Trueなら末尾から2番目に穴を置く。Falseなら穴なし。自動切替ではない。",
        },
        "returnFormat": "list[int] | None",
        "returnDescription": "1からnを各2回含むリスト。通常版は長さ2nで、n mod 4が0または1のとき存在する。穴あり版は長さ2n+1で、n mod 4が2または3のとき存在し、result[2*n-1]だけが0になる。穴も距離に数える。指定した種類が存在しなければNone。n=0は通常版なら[]、穴あり版ならNone。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "combinatorics/Langford.py": {"langford": "O(n) 時間・領域。存在しない場合はO(1)"},
    "combinatorics/Skolem.py": {"skolem": "O(n) 時間・領域。存在しない場合はO(1)"},
})

SEARCH_TERMS_BY_MODULE["optimization/MongeShortestPaths.py"] = (
    "k辺最短路", "k-辺最短路", "d辺最短路", "辺数制約", "Alien trick", "Aliens trick", "WQS二分探索",
)

MODULE_CAPABILITIES["optimization/MongeShortestPaths.py"] = (
    "Monge性を満たす重みのDAGで、辺数をちょうどk本に固定した最短距離を求める。",
    "整数重みではペナルティ探索でk回のDPを避ける。負の重みも扱える。",
    "辺数制約なしの各頂点への距離と、すべての辺数に対する距離も求められる。",
)

API_DETAILS_BY_SYMBOL.update({
    ("optimization/MongeShortestPaths.py", None, "monge_shortest_paths"): {
        "description": "頂点0から各頂点までの最短距離を、辺数を制限せずに求める。",
        "argumentDescriptions": {
            "target": "最後の頂点N。頂点は0からNまで。非負整数。",
            "cost": "cost(i, j)はi < jの辺重み。すべて有限値で、$a<b<c<d$に対し$w(a,c)+w(b,d)\\le w(a,d)+w(b,c)$を満たすこと。",
            "infinity": "既定の未到達表現。全てのi < jに有限の辺があるため、返り値の全頂点に到達できる。",
        },
        "returnFormat": "list[number]",
        "returnDescription": "長さN+1のリスト。result[v]は0からvへの最短距離。result[0]=0。経路の頂点列は含まない。",
    },
    ("optimization/MongeShortestPaths.py", None, "monge_d_edge_shortest_path"): {
        "description": "頂点0からtargetへ、辺をちょうどedge_count本使って到達する最小コストを求める。整数重みでは辺に共通のペナルティを加えて最適な辺数を調整する。",
        "argumentDescriptions": {
            "target": "最後の頂点N。頂点は0からNまで。非負整数。",
            "edge_count": "使う辺数k。『k本以下』ではなく『ちょうどk本』。",
            "cost": "cost(i, j)はi < jの辺重み。すべて有限値で、$a<b<c<d$に対し$w(a,c)+w(b,d)\\le w(a,d)+w(b,c)$を満たすこと。負数も可。",
            "infinity": "指定した辺数で到達できない場合に返す値。到達可能なコストの上限ではない。",
            "integer": "Trueでは全辺の重みがintであることが必要。FalseならfloatやFractionなどにも対応する辺数別DPを使う。",
        },
        "returnFormat": "number | infinity",
        "returnDescription": "条件を満たす経路の最小コスト一つ。経路そのものは返さない。N>0では1<=k<=Nの場合に到達でき、それ以外はinfinity。N=k=0では0。",
    },
    ("optimization/MongeShortestPaths.py", None, "enumerate_monge_d_edge_shortest_paths"): {
        "description": "0からtargetへの最短距離を、使用する辺数ごとにすべて求める。",
        "argumentDescriptions": {
            "target": "最後の頂点N。非負整数。",
            "cost": "cost(i, j)はi < jの辺重み。すべて有限値で、$a<b<c<d$に対し$w(a,c)+w(b,d)\\le w(a,d)+w(b,c)$を満たすこと。",
            "infinity": "0辺では到達できない場合のresult[0]。",
        },
        "returnFormat": "list[number]",
        "returnDescription": "長さN+1のリスト。result[k]はちょうどk辺を使う最短距離。N>0ではresult[0]=infinity、N=0では[0]。",
    },
})

CLASS_DETAILS_BY_SYMBOL.update({
    ("ordered_set/BinaryTrie.py", "BinaryTrie"): {
        "description": "重複を含む非負整数を管理し、順位とXOR最小・最大の要素を求める。",
        "constructorCreates": "空の整数multiset。add・discardで個数を変え、kth・bisect_leftで順位、xor_min・xor_maxでXORの相手を探せる。xor_allで全要素を一括変換できる。",
        "argumentDescriptions": {"bit_length": "扱う整数のビット数B。正整数。登録値と全体XORのマスクは0以上2**B未満。"},
    },
    ("ordered_set/BinaryTrieMonoid.py", "BinaryTrieMonoid"): {
        "description": "整数キーごとに値を一つ保持し、キーの半開区間にある値をモノイドで集約する。",
        "constructorCreates": "空の整数キーmap。setで値を設定し、prodでキーの昇順の積、all_prodで全体の積を求める。同じキーへのsetは上書き。値がidentityでも登録キーとして残る。",
        "argumentDescriptions": {
            "op": "結合則を満たすop(a, b)。引数を変更しないこと。非可換でもよい。",
            "identity": "opの左右の単位元。未登録キーと空区間の値。",
            "bit_length": "キーのビット数B。正整数。登録キーは0以上2**B未満。",
            "commutative": "Trueはopが可換であるという利用者の宣言。この場合だけ非ゼロのxor_allを許す。可換性は自動検査しない。",
        },
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode"): {
        "description": "正の有理数一つのStern–Brocot木上の位置を保持し、子孫・祖先への移動と境界・LCAの取得を行う。",
        "constructorCreates": "numerator/denominatorを既約分数にした位置。getで分子・分母を取得でき、左右の子孫や祖先へ移動できる。木全体は構築せず、同方向の移動をまとめた経路だけを保持する。",
        "argumentDescriptions": {
            "numerator": "正整数の分子。pathを渡した場合は使わない。",
            "denominator": "正整数の分母。pathを渡した場合は使わない。",
            "path": "根1/1からの移動回数の列。正数は右、負数は左、0は不可。例[1, -1]は右へ1回・左へ1回で3/2。同方向の連続要素は統合する。",
        },
    },
})

MODULE_CAPABILITIES.update({
    "ordered_set/BinaryTrie.py": (
        "整数multisetの追加・削除、k番目、小さい値の個数を扱う。",
        "XORが最小・最大になる登録値を探し、全体へのXORも行える。",
        "分岐しない経路を省略し、削除した領域を再利用する。",
    ),
    "ordered_set/BinaryTrieMonoid.py": (
        "整数キーへ値を設定し、半開区間のキーに属する値を昇順に集約する。",
        "和・最小値・行列積など、任意のモノイドを使える。",
        "可換モノイドでは全キーのXORを一括で変更できる。",
    ),
    "rational/SternBrocotNode.py": (
        "正の有理数をStern–Brocot木上の位置と圧縮経路へ変換する。",
        "左右へまとめて進む、祖先へ戻る、二つの位置のLCAを求める。",
        "現在の分数と、その位置を囲む左右の境界分数を取得する。",
    ),
})

SEARCH_TERMS_BY_MODULE.update({
    "ordered_set/BinaryTrie.py": ("圧縮二分トライ", "Patricia trie", "XOR最小", "整数多重集合"),
    "ordered_set/BinaryTrieMonoid.py": ("圧縮二分トライ", "Patricia trie", "モノイド", "疎な区間積"),
    "rational/SternBrocotNode.py": ("スターンブロコ木", "スターン・ブロコ木", "有理数の木"),
})

API_DETAILS_BY_SYMBOL.update({
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "add"): {
        "description": "valueの個数をamount個増やす。",
        "argumentDescriptions": {"value": "0以上2**bit_length未満の整数。範囲外はValueError。", "amount": "増やす個数。正でない場合は変更しない。"},
        "returnFormat": "None", "returnDescription": "値は返さず、multisetを更新する。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "count_value"): {
        "description": "valueが現在何個あるかを返す。",
        "returnFormat": "int", "returnDescription": "valueの個数。未登録またはビット範囲外なら0。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "discard"): {
        "description": "valueを最大amount個削除する。足りない場合は存在する個数だけ削除する。",
        "argumentDescriptions": {"amount": "削除する個数の上限。正でない場合は変更しない。"},
        "returnFormat": "int", "returnDescription": "実際に削除した個数。未登録なら0。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "xor_all"): {
        "description": "全ての登録値をvalueとのXORに置き換える。個数は変わらない。",
        "argumentDescriptions": {"value": "0以上2**bit_length未満の整数マスク。範囲外はValueError。"},
        "returnFormat": "None", "returnDescription": "値は返さず、以降の検索・更新が見る整数値を変える。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "kth"): {
        "description": "重複を含めて昇順に並べたindex番目の整数を返す。",
        "argumentDescriptions": {"index": "0以上len(tree)未満。範囲外はIndexError。"},
        "returnFormat": "int", "returnDescription": "現在の登録値。全体XORを反映した順序で選ぶ。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "min"): {
        "description": "現在の最小の登録値を返す。",
        "returnFormat": "int", "returnDescription": "最小の整数。空ならIndexError。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "max"): {
        "description": "現在の最大の登録値を返す。",
        "returnFormat": "int", "returnDescription": "最大の整数。空ならIndexError。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "bisect_left"): {
        "description": "value未満の登録値の個数を、重複込みで返す。",
        "argumentDescriptions": {"value": "比較する整数。登録可能範囲の外でもよい。"},
        "returnFormat": "int", "returnDescription": "0以上len(tree)以下の個数。value自身の個数は含めない。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "xor_min"): {
        "description": "valueとのXORが最小になる登録値を返す。",
        "argumentDescriptions": {"value": "比較相手の非負整数。bit_lengthを超えてもよい。"},
        "returnFormat": "int", "returnDescription": "XORした結果ではなく、相手となる登録値x。最小XOR値はx ^ value。空ならIndexError。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "xor_max"): {
        "description": "valueとのXORが最大になる登録値を返す。",
        "argumentDescriptions": {"value": "比較相手の非負整数。bit_lengthを超えてもよい。"},
        "returnFormat": "int", "returnDescription": "XORした結果ではなく、相手となる登録値x。最大XOR値はx ^ value。空ならIndexError。",
    },
    ("ordered_set/BinaryTrie.py", "BinaryTrie", "tolist"): {
        "description": "現在の登録値を重複を含む昇順リストとして取り出す。",
        "returnFormat": "list[int]", "returnDescription": "長さlen(tree)の新しいリスト。全体XORも反映する。変更してもtreeは変わらない。",
    },
    ("ordered_set/BinaryTrieMonoid.py", "BinaryTrieMonoid", "set"): {
        "description": "keyの値をvalueへ置き換える。未登録なら新しく登録する。",
        "argumentDescriptions": {"key": "0以上2**bit_length未満の整数。範囲外はValueError。", "value": "モノイドの要素。identityも登録できる。"},
        "returnFormat": "None", "returnDescription": "値は返さず、keyの値と祖先の集約値を更新する。",
    },
    ("ordered_set/BinaryTrieMonoid.py", "BinaryTrieMonoid", "get"): {
        "description": "keyに設定されている値を返す。",
        "returnFormat": "object", "returnDescription": "keyの現在値。未登録またはビット範囲外ならidentity。",
    },
    ("ordered_set/BinaryTrieMonoid.py", "BinaryTrieMonoid", "discard"): {
        "description": "keyとその値を削除する。",
        "returnFormat": "bool", "returnDescription": "登録済みで削除したならTrue。未登録またはビット範囲外ならFalse。",
    },
    ("ordered_set/BinaryTrieMonoid.py", "BinaryTrieMonoid", "prod"): {
        "description": "半開区間[left, right)にあるキーの値を、現在のキーの昇順でopにより畳み込む。",
        "argumentDescriptions": {"left": "含む側の整数下限。登録可能範囲外でもよい。", "right": "含まない側の整数上限。登録可能範囲外でもよい。"},
        "returnFormat": "object", "returnDescription": "対象の値を左から順に合成したモノイドの要素。対象なし、またはleft >= rightならidentity。",
    },
    ("ordered_set/BinaryTrieMonoid.py", "BinaryTrieMonoid", "all_prod"): {
        "description": "全ての登録キーの値をキーの昇順でopにより畳み込んだ積を返す。",
        "returnFormat": "object", "returnDescription": "全体の集約値。空ならidentity。",
    },
    ("ordered_set/BinaryTrieMonoid.py", "BinaryTrieMonoid", "xor_all"): {
        "description": "全キーをmaskとのXORに置き換える。各キーに紐づく値は変えない。",
        "argumentDescriptions": {"mask": "0以上2**bit_length未満。非ゼロならcommutative=Trueが必要。条件違反はValueError。"},
        "returnFormat": "None", "returnDescription": "値は返さず、以降のget・set・prodなどが見るキーを変更する。",
    },
    ("ordered_set/BinaryTrieMonoid.py", "BinaryTrieMonoid", "items"): {
        "description": "全体XORを反映した現在のキーと値を昇順に列挙する。",
        "returnFormat": "list[tuple[int, object]]", "returnDescription": "各要素が(key, value)の新しいリスト。identityを設定したキーも含む。値のobject自体はコピーしない。",
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode", "lower_bound"): {
        "description": "現在位置の左境界の分数を返す。登録集合の二分探索ではない。",
        "returnFormat": "tuple[int, int]", "returnDescription": "(分子, 分母)の組。現在の分数より小さい境界。根1/1では(0, 1)。",
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode", "upper_bound"): {
        "description": "現在位置の右境界の分数を返す。",
        "returnFormat": "tuple[int, int]", "returnDescription": "(分子, 分母)の組。現在の分数より大きい境界。(1, 0)は正の無限大を表すので、そのまま除算しない。",
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode", "depth"): {
        "description": "根1/1から現在位置までの辺数を返す。",
        "returnFormat": "int", "returnDescription": "移動回数の合計。圧縮経路の要素数ではない。根なら0。",
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode", "go_left"): {
        "description": "左の子方向へsteps本の辺をまとめて進み、現在位置を更新する。",
        "argumentDescriptions": {"steps": "進む辺数。正でなければ変更しない。"},
        "returnFormat": "SternBrocotNode", "returnDescription": "更新後のself。新しいオブジェクトは作らない。",
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode", "go_right"): {
        "description": "右の子方向へsteps本の辺をまとめて進み、現在位置を更新する。",
        "argumentDescriptions": {"steps": "進む辺数。正でなければ変更しない。"},
        "returnFormat": "SternBrocotNode", "returnDescription": "更新後のself。新しいオブジェクトは作らない。",
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode", "go_parent"): {
        "description": "祖先方向へsteps本の辺を戻り、現在位置を更新する。",
        "argumentDescriptions": {"steps": "戻る辺数。0は移動せず成功。負数または現在のdepthより大きければ失敗。"},
        "returnFormat": "bool", "returnDescription": "移動できればTrue。失敗ならFalseで、位置・経路・深さを変更しない。",
    },
    ("rational/SternBrocotNode.py", "SternBrocotNode", "lca"): {
        "description": "二つの位置の共通祖先のうち、最も深い位置を求める。",
        "argumentDescriptions": {"first": "第1のSternBrocotNode。", "second": "第2のSternBrocotNode。"},
        "returnFormat": "SternBrocotNode", "returnDescription": "LCAの位置を保持する新しいSternBrocotNode。get()で分子・分母を取得できる。入力の二つは変更しない。",
    },
})

COMPLEXITY_BY_MODULE.update({
    "ordered_set/BinaryTrie.py": {
        "BinaryTrie": "O(1)", "__init__": "O(1)",
        **{name: "O(B)（Bはbit_length。整数演算をO(1)とする）" for name in
           ("add", "discard", "count_value", "kth", "min", "max", "bisect_left", "xor_min", "xor_max", "__contains__")},
        "xor_all": "O(1)", "__len__": "O(1)",
        "tolist": "O(N)（Nは重複込みの要素数）",
        "__str__": "O(N + 出力文字数)", "__repr__": "O(N + 出力文字数)",
    },
    "ordered_set/BinaryTrieMonoid.py": {
        "BinaryTrieMonoid": "O(1)", "__init__": "O(1)",
        "set": "O(B) 回の整数操作とop（Bはbit_length）",
        "discard": "O(B) 回の整数操作とop（Bはbit_length）",
        "get": "O(B)（Bはbit_length）",
        "prod": "O(B) 回の整数操作とop（Bはbit_length）",
        "all_prod": "O(1)", "xor_all": "O(1)", "__len__": "O(1)",
        "items": "O(D)（Dは登録キー数）",
        "__str__": "O(D + 出力文字数)", "__repr__": "O(D + 出力文字数)",
    },
    "rational/SternBrocotNode.py": {
        "SternBrocotNode": "O(log(max(numerator, denominator))) 回の整数演算。path指定時はO(len(path))",
        "__init__": "O(log(max(numerator, denominator))) 回の整数演算。path指定時はO(len(path))",
        "get": "O(1)", "lower_bound": "O(1)", "upper_bound": "O(1)", "depth": "O(1)",
        "go_left": "償却 O(1) 回の整数演算", "go_right": "償却 O(1) 回の整数演算",
        "go_parent": "O(1 + K) 回の整数演算（Kは取り除く圧縮経路の要素数）",
        "lca": "O(min(R1, R2)) 回の整数演算（R1・R2は入力の圧縮経路の要素数）",
    },
})

for _trie_module, _trie_class in (
    ("ordered_set/BinaryTrie.py", "BinaryTrie"),
    ("ordered_set/BinaryTrieMonoid.py", "BinaryTrieMonoid"),
):
    API_DETAILS_BY_SYMBOL[(_trie_module, _trie_class, "__len__")] = {
        "description": "保持している個数を返す。",
        "returnFormat": "int",
        "returnDescription": "重複込みの整数の個数。" if _trie_class == "BinaryTrie" else "登録されている異なるキーの個数。identityを設定したキーも数える。",
    }
    for _method in ("__str__", "__repr__"):
        API_DETAILS_BY_SYMBOL[(_trie_module, _trie_class, _method)] = {
            "description": "現在の論理内容を文字列として表示する。",
            "returnFormat": "str",
            "returnDescription": "昇順の整数リストの文字列表現。" if _trie_class == "BinaryTrie" else "キーの昇順のdictの文字列表現。",
        }
        if _method == "__repr__":
            API_DETAILS_BY_SYMBOL[(_trie_module, _trie_class, _method)]["returnDescription"] += "先頭に型名を付ける。"

COMPLEXITY_BY_MODULE["rational/SternBrocotNode.py"]["lca"] = "O(1 + min(R1, R2)) 回の整数演算（R1・R2は入力の圧縮経路の要素数）"

MODULE_CAPABILITIES["tree/DSUOnTree.py"] = (
    "頂点の追加・削除で更新できる集計を、全頂点の部分木について求める。色の種類数や頻度などに使う。",
    "集計対象が各部分木と一致した状態でqueryを呼ぶ。答えの保存は呼出し側で行う。",
)
CLASS_DETAILS_BY_SYMBOL[("tree/DSUOnTree.py", "DSUOnTree")] = {
    "description": "部分木の集計に必要な、頂点の追加・削除の順序を準備する。",
    "constructorCreates": "rootを根とする親子関係・部分木サイズ・Euler順を保持する。runへ集計の更新関数を渡すと全頂点の部分木を処理できる。集計値自体は保持しない。",
    "argumentDescriptions": {
        "tree": "空でない無向木の隣接リスト。tree[v]に隣接頂点番号を並べ、各辺を両端へ登録する。",
        "root": "根にする頂点。部分木の範囲はこの根を基準に決まる。",
    },
}
COMPLEXITY_BY_MODULE["tree/DSUOnTree.py"] = {
    "DSUOnTree": "O(N) 時間・領域。Nは頂点数",
    "index": "O(1)",
    "run": "O(N log N × (1 + Ta + Tr) + N × (Tq + Ts))。Ta・Tr・Tq・Tsはadd・remove・query・resetの1回の時間。queryはN回、resetは高々N−1回。callback以外の追加領域O(1)",
}

SEARCH_TERMS_BY_MODULE["fps/MultivariateFPS.py"] = ("二変数FPS", "2変数FPS", "多変数冪級数", "bivariate", "疎な二変数")
API_DETAILS_BY_SYMBOL[("convolution/MultivariateMultiplication.py", None, "multivariate_multiplication")] = {
    "description": "2つの多変数多項式を掛け、各変数の次数がbaseで指定した上限未満の項だけを返す。",
    "argumentDescriptions": {
        "first": "長さproduct(base)の係数列。2変数でbase=(W,H)ならfirst[i+W*j]がx^i*y^jの係数。",
        "second": "firstと同じ長さ・並び順の係数列。入力の両listは変更しない。",
        "base": "各変数で保持する係数数。全て正整数。空tupleなら定数1個。",
        "mod": "係数の法。既定値998244353。Noneは不可。長さ1の軸を除いて3変数以上では必要な長さのNTTが使える法が必要。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "長さproduct(base)で入力と同じ並び順の積の係数列。2変数なら位置i+W*jが積のx^i*y^jの係数。各係数はmodで正規化される。次数上限を超えた項を循環させずに捨てる。",
}
MODULE_CAPABILITIES["fps/MultivariateFPS.py"] = (
    "各変数の次数を打ち切った係数列の積・逆数・log・exp・整数冪を求める。2変数のbase=(W,H)ではcoefficients[i+W*j]がx^i*y^jの係数。",
    "998244353では、入力の項数とサイズに応じて逆数・log・exp・定数項非0の冪を疎な漸化式へ自動で切り替える。出力が密でも使える。",
)
CLASS_DETAILS_BY_SYMBOL[("fps/MultivariateFPS.py", "MultivariateFormalPowerSeries")] = {
    "description": "変数ごとの次数上限を持つ多項式・冪級数。係数列を保持し、演算結果を同じ形の別オブジェクトとして返す。",
    "constructorCreates": "coefficientsへ正規化した係数のコピーを保持する。base=(W,H)ならxの次数W未満、yの次数H未満の係数を扱える。",
    "argumentDescriptions": {
        "coefficients": "長さproduct(base)の平坦な係数列。base=(W,H)では位置i+W*jがx^i*y^jの係数。省略時は全て0。",
        "base": "各変数で保持する係数数。各要素は正整数。2変数は(W,H)、空tupleなら定数1個。",
        "mod": "係数の法。既定値998244353を推奨。Noneは不可。3変数以上の乗算には必要な長さのNTTが使える法が必要。",
    },
}
for _method, _description, _returned in (
    ("derivative", "係数位置kの値をk倍する重み付き微分。通常の偏微分ではない。", "base=(W,H)ではxの偏微分にxを掛けた項と、yの偏微分にW*yを掛けた項の和。定数項は0。"),
    ("integral", "係数位置k>0の値をkで割り、定数項はそのまま残す。通常の不定積分ではない。", "derivativeの重みを除いた係数列。1からN−1までが法に対して可逆である必要がある。Nは係数数。"),
    ("inverse", "積が定数1になる逆数を求める。定数項は法に対して可逆であることが必要。", "入力と掛けると、各変数の次数を打ち切った範囲で定数1となる冪級数。"),
    ("logarithm", "定数項1の冪級数の形式的な対数を求める。1からN−1までが可逆であることが必要。", "定数項0のlog(f)。Nは係数数。"),
    ("exponential", "定数項0の冪級数の形式的な指数関数を求める。1からN−1までが可逆であることが必要。", "定数項1のexp(f)。Nは係数数。"),
    ("__add__", "係数ごとに足す。整数を渡す場合は定数項だけに足す。", "self+otherの係数列。"),
    ("__neg__", "全ての係数の符号を反転する。", "-selfの係数列。"),
    ("__sub__", "係数ごとに引く。整数を渡す場合は定数項だけから引く。", "self-otherの係数列。"),
    ("__rsub__", "整数または冪級数からselfを引く。", "other-selfの係数列。"),
    ("__mul__", "積を求め、baseで指定した次数を超える項を捨てる。整数の場合は全係数をその整数倍する。", "self*otherの係数列。"),
    ("__truediv__", "分母の逆数を掛ける。多項式除算の商ではない。分母の定数項は可逆であることが必要。", "otherを掛けるとselfに戻る冪級数。整数の場合は全係数をその整数で割った結果。"),
):
    API_DETAILS_BY_SYMBOL[("fps/MultivariateFPS.py", "MultivariateFormalPowerSeries", _method)] = {
        "description": _description,
        "returnFormat": "MultivariateFormalPowerSeries",
        "returnDescription": _returned + "入力と同じbase・modを持つ新しいオブジェクトで、coefficientsに平坦な係数listを保持する。入力は変更しない。",
        "argumentDescriptions": {"other": "同じbase・modの冪級数、または整数。"} if _method.startswith("__") and _method != "__neg__" else {},
    }
API_DETAILS_BY_SYMBOL[("fps/MultivariateFPS.py", "MultivariateFormalPowerSeries", "set")] = {
    "description": "指定した単項式の係数を置き換える。",
    "argumentDescriptions": {"indices_and_value": "各変数の指数を並べ、最後に係数を指定する。2変数ならset(i,j,value)でx^i*y^jの係数を設定する。"},
    "returnFormat": "None",
    "returnDescription": "値は返さない。自分のcoefficients内の1要素をmodで正規化した値へ変更する。",
}
API_DETAILS_BY_SYMBOL[("graph_connectivity/StronglyConnectedComponents.py", None, "scc_ids")] = {
    "description": "有向グラフを強連結成分へ分け、成分数と各頂点の成分番号だけを求める。逆向きグラフ・成分ごとの頂点list・縮約DAGは作らない。",
    "argumentDescriptions": {"graph": "有向隣接リスト。graph[v]の各要素は行き先の整数、または先頭要素が行き先のtuple。重みは無視する。入力は変更しない。"},
    "returnFormat": "tuple[int, list[int]]",
    "returnDescription": "(count, ids)。countは成分数、長さNのidsは各頂点の成分番号。同じ成分の頂点は同じ番号を持つ。異なる成分を結ぶ辺u→vではids[u]<ids[v]。",
    "returnParts": (
        {"name": "count", "format": "int", "description": "強連結成分の個数。空グラフでは0。"},
        {"name": "ids", "format": "list[int]", "description": "ids[v]は頂点vの成分番号。番号は0以上count未満で、縮約DAGのトポロジカル順。"},
    ),
}
COMPLEXITY_BY_MODULE["graph_connectivity/StronglyConnectedComponents.py"]["scc_ids"] = "O(N+M)時間・O(N)追加領域。Nは頂点数、Mは辺数"

MODULE_CAPABILITIES["geometry/ConvexFurthest.py"] = (
    "凸多角形の全頂点について最遠の頂点をO(N)で求める。",
)
SEARCH_TERMS_BY_MODULE["geometry/ConvexFurthest.py"] = ("各頂点の最遠点", "全最遠点", "all farthest neighbors")
API_DETAILS_BY_SYMBOL[("geometry/ConvexFurthest.py", None, "furthest_neighbors")] = {
    "description": "凸多角形の各頂点から最も遠い頂点を、SMAWKでまとめて求める。距離は二乗で比較する。",
    "argumentDescriptions": {
        "points": "座標(x,y)の列。3点以上なら相異なる狭義凸多角形の頂点を時計回りまたは反時計回りに並べる。凸性は検査しない。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "入力と同じ長さのlist。result[i]はpoints[i]から最も遠い頂点の入力添字。最遠点が複数なら一つを返す。空入力は[]、1点なら[0]。入力は変更しない。",
}
COMPLEXITY_BY_MODULE["geometry/ConvexFurthest.py"] = {
    "furthest_neighbors": "O(N)時間・O(N)追加領域。Nは頂点数。座標の整数演算をO(1)とする",
}

COMPLEXITY_BY_MODULE["fps/MultivariateFPS.py"] = {
    "MultivariateFormalPowerSeries": "O(N+D)時間・O(N+D)領域。N=product(base)、D=len(base)",
    "index": "O(D)。D=len(base)", "get": "O(D)。D=len(base)", "set": "O(D)。D=len(base)",
    **{name: "O(N)。Nは係数数" for name in ("__add__", "__neg__", "__sub__", "__rsub__", "derivative")},
    "integral": "O(N)回の剰余演算と逆元1回。Nは係数数",
    "__mul__": "2変数の積はO(N log(N+1))。一般にはO(D*N log(N+1)+D²*N)。整数倍はO(N)。Nは係数数、D=len(base)",
    "__truediv__": "分母のinverse 1回と積1回。2変数ならO(N log(N+1))。整数で割る場合はO(N)と逆元1回。Nは係数数",
    **{name: "2変数はO(N log(N+1))、一般にはO(D*N log(N+1)+D²*N)。998244353・2変数で疎な経路を使う場合はO(N*(K+1))。Kは非定数の非零項数、Nは係数数、D=len(base)" for name in ("inverse", "logarithm", "exponential")},
    "power": "998244353・定数項非0・2変数ならO(N log(N+1)+log(abs(e)+1))。疎な経路ではO(N*(K+1)+log(abs(e)+1))。それ以外はO(1+log(abs(e)+1))回の乗算、負ならinverseも1回。Kは非定数の非零項数、e=exponent、Nは係数数",
}

CLASS_DETAILS_BY_SYMBOL.update({
    ("union_find/RangeParallelUnionFind.py", "RangeParallelUnionFind"): {
        "description": "2区間の対応する位置をまとめて同じ成分へ併合する。",
        "constructorCreates": "size個の独立した成分を作る。mergeで区間同士を併合し、find・same・sizeで各要素の所属を調べられる。",
    },
    ("segment_tree/DualSegTree.py", "DualSegTree"): {
        "description": "区間への作用を入力順に適用し、各位置の値を取得する。",
        "constructorCreates": "valuesを初期値として保持する。applyで半開区間を更新し、getで現在値を取得する。整数を渡した場合は、その個数のNoneで初期化する。",
        "argumentDescriptions": {
            "mapping": "mapping(action, value)で作用後の値を返す。",
            "composition": "composition(new, old)でoldの後にnewを適用する合成作用を返す。",
            "id": "何も変更しない作用。",
        },
    },
})

API_DETAILS_BY_SYMBOL.update({
    ("union_find/RangeParallelUnionFind.py", "RangeParallelUnionFind", "merge"): {
        "description": "[first, first+length)と[second, second+length)の対応位置を同じ成分へ併合する。",
        "argumentDescriptions": {
            "length": "対応づける要素数。0以下なら何もしない。",
            "callback": "実際の要素成分が併合されるたびにcallback(root, old)を呼ぶ。rootは併合後の代表、oldは代表でなくなった成分の旧代表。返り値は使わない。",
        },
        "returnFormat": "None", "returnDescription": "連結状態を更新する。すでに同じ成分の組ではcallbackを呼ばない。",
    },
    ("union_find/RangeParallelUnionFind.py", "RangeParallelUnionFind", "find"): {
        "description": "nodeを含む成分の代表番号を返す。",
        "returnFormat": "int", "returnDescription": "nodeと同じ成分の要素番号。併合後に変わることがある。",
    },
    ("union_find/RangeParallelUnionFind.py", "RangeParallelUnionFind", "size"): {
        "description": "nodeを含む成分の要素数を返す。",
        "returnFormat": "int", "returnDescription": "nodeと連結している要素数。node自身も含む。",
    },
    ("segment_tree/DualSegTree.py", "DualSegTree", "apply"): {
        "description": "半開区間[left, right)の各値へactionを適用する。以前の更新の後に適用される。",
        "returnFormat": "None", "returnDescription": "対象区間の値を更新する。空区間では何もしない。",
    },
    ("segment_tree/DualSegTree.py", "DualSegTree", "get"): {
        "description": "indexの値に保留中の作用をすべて反映して返す。",
        "returnFormat": "入力要素型", "returnDescription": "これまでの更新を入力順に適用したindex番目の現在値。",
    },
    ("segment_tree/DualSegTree.py", "DualSegTree", "set"): {
        "description": "過去の作用を反映した後、indexの値をvalueへ置き換える。",
        "returnFormat": "None", "returnDescription": "indexの現在値だけを置き換える。以後の作用はvalueに対して適用される。",
    },
})

CLASS_DETAILS_BY_SYMBOL[("segment_tree/SegTree.py", "SegTree")] = {
    "description": "一点更新、区間の左から右への集約、条件を満たす区間の境界探索を行う。",
    "constructorCreates": "lstを初期値とする列。整数NならN個のeで初期化する。set・addで更新し、prod・max_right・min_leftで調べられる。",
    "argumentDescriptions": {
        "op": "op(a, b)で左側aと右側bを結合する。結合則が必要。",
        "e": "op(e, x)とop(x, e)がxになる単位元。",
        "lst": "初期値の列、または0以上の要素数。",
    },
}
for _method, _description, _format, _returns, _arguments in (
    ("set", "i番目の値をxへ置き換える。", "None", "i番目と、それを含む区間の集約値を更新する。", {"x": "新しい値。"}),
    ("add", "i番目の値をop(x, 現在値)へ置き換える。", "None", "i番目と、それを含む区間の集約値を更新する。", {"x": "現在値の左側へ結合する値。"}),
    ("get", "i番目の現在値を取得する。", "入力要素型", "i番目に保存されている値。", {}),
    ("__getitem__", "指定位置の現在値を取得する。", "入力要素型", "index番目に保存されている値。sliceは非対応。", {}),
    ("__str__", "現在の要素列を文字列にする。", "str", "tolist()の内容の文字列。", {}),
    ("__repr__", "型名付きで現在の要素列を表示する。", "str", "SegTree([...])の形の文字列。", {}),
    ("max_right", "左端lを固定し、gが真である最大の右端を求める。", "int", "l以上n以下の右端r。g(prod(l, r))が真となる最大のr。全て満たせばn。", {"l": "固定する左端。0以上n以下。", "g": "g(e)が真で、右へ広げると真から偽へ一度だけ変わる判定。"}),
    ("min_left", "右端rを固定し、gが真である最小の左端を求める。", "int", "0以上r以下の左端l。g(prod(l, r))が真となる最小のl。全て満たせば0。", {"r": "固定する右端。0以上n以下。-1はnを表す。", "g": "g(e)が真で、左へ広げると真から偽へ一度だけ変わる判定。"}),
    ("tolist", "現在の全要素を順に取得する。", "list[object]", "長さnの新しいlist。result[i]はi番目の現在値。", {}),
):
    API_DETAILS_BY_SYMBOL[("segment_tree/SegTree.py", "SegTree", _method)] = {
        "description": _description, "returnFormat": _format,
        "returnDescription": _returns, "argumentDescriptions": _arguments,
    }
COMPLEXITY_BY_MODULE["segment_tree/SegTree.py"] = {
    "SegTree": "O(N)回のop呼び出しとO(N)個の値の保存",
    "set": "O(log(N+1))回のop呼び出し",
    "add": "O(log(N+1))回のop呼び出し",
    "get": "O(1)", "__getitem__": "O(1)", "all_prod": "O(1)",
    "prod": "O(log(N+1))回のop呼び出し",
    "max_right": "O(log(N+1))回のop・g呼び出し",
    "min_left": "O(log(N+1))回のop・g呼び出し",
    "tolist": "O(N)時間・追加領域",
    "__str__": "O(N+S)。Sは出力文字数",
    "__repr__": "O(N+S)。Sは出力文字数",
}

COMPLEXITY_BY_MODULE["segment_tree/DualSegTree.py"] = {
    "DualSegTree": "O(N)時間・領域",
    "apply": "O(log N)回のmapping・composition呼び出し",
    "get": "O(log N)回のmapping・composition呼び出し",
    "set": "O(log N)回のmapping・composition呼び出し",
    "tolist": "O(N)回のmapping・composition呼び出しと要素の列挙",
    "__str__": "tolistの計算量と各要素の文字列化",
    "__repr__": "tolistの計算量と各要素の文字列化",
}

CLASS_DETAILS_BY_SYMBOL[("linear_algebra/F2Matrix.py", "F2Matrix")] = {
    "description": "0・1成分の行列を、1行につき1個の整数で保持する。積・階数・行列式・逆行列・連立方程式の解を求められる。",
    "constructorCreates": "height行width列の行列。rows[i]の第jビットが(i,j)成分になる。rows省略時は零行列で、width省略時は正方行列。",
    "argumentDescriptions": {"rows": "各行をビット列として格納した長さheightの整数列。width以上のビットは捨てる。入力は変更しない。"},
}
MODULE_CAPABILITIES["linear_algebra/F2Matrix.py"] = (
    "0・1成分の行列積、階数、行列式、逆行列をビット演算で求める。",
    "密な行列積は8列ずつまとめ、疎な行列積は1の立つ位置だけを処理する。",
    "連立方程式の解を一つと、XORで加えられる零空間の基底をビット列で返す。",
)
for _method, _description, _format, _returned in (
    ("from_lists", "0・1成分の2次元listから行列を作る。各値の下位1ビットを使う。", "F2Matrix", "入力と同じ行・列順の新しい行列。入力は変更しない。"),
    ("identity", "対角成分だけが1の正方行列を作る。", "F2Matrix", "size行size列の単位行列。"),
    ("copy", "同じ成分を持つ独立した行列を作る。", "F2Matrix", "変更しても元の行列へ影響しないコピー。"),
    ("to_lists", "全成分を行ごとのlistへ展開する。", "list[list[int]]", "height個の行を持ち、各行はwidth個の0または1。result[i][j]が(i,j)成分。"),
    ("set", "指定成分をvalueの真偽で設定する。", "None", "valueが真なら1、偽なら0へ置き換える。"),
    ("multiply", "行列積をmod 2で求める。積はAND、和はXORで計算する。", "F2Matrix", "self.height行other.width列の新しい積。入力は変更しない。"),
    ("and_or_product", "行列積の和をOR、積をANDとして計算する。", "F2Matrix", "あるkでself[i,k]とother[k,j]がともに1なら(i,j)成分が1の行列。通常のmod 2の積とは異なる。"),
    ("sweep", "先頭pivot_end列を使って簡約行階段形へ変形する。自分のrowsを書き換える。", "tuple[int, list[int]]", "(rank, pivots)。rankは使ったピボット数、pivots[i]は変形後の第i行のピボット列。列番号は昇順。"),
    ("rank", "mod 2で線形独立な行の最大本数を求める。", "int", "0以上min(height,width)以下の階数。入力は変更しない。"),
    ("determinant", "正方行列の行列式をmod 2で求める。", "int", "可逆なら1、非可逆なら0。0行0列では1。"),
    ("inverse", "正方行列の逆行列をmod 2で求める。", "F2Matrix | None", "元の行列と掛けると単位行列になる新しい行列。非可逆ならNone。入力は変更しない。"),
    ("matvec", "行列と列ベクトルの積をmod 2で求める。", "int | list[int]", "整数入力なら出力の第iビットが第i成分。list入力なら長さheightの0・1のlist。"),
):
    API_DETAILS_BY_SYMBOL[("linear_algebra/F2Matrix.py", "F2Matrix", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returned,
    }
for _method in ("multiply", "and_or_product"):
    API_DETAILS_BY_SYMBOL[("linear_algebra/F2Matrix.py", "F2Matrix", _method)]["argumentDescriptions"] = {
        "other": "other.heightがself.widthと等しいF2Matrix。",
    }
API_DETAILS_BY_SYMBOL[("linear_algebra/F2Matrix.py", "F2Matrix", "sweep")]["argumentDescriptions"] = {
    "pivot_end": "ピボットに使う列の終端。半開区間[0,pivot_end)だけから選ぶ。省略時は全列。残りの列にも同じ行操作を適用する。",
}
API_DETAILS_BY_SYMBOL[("linear_algebra/F2Matrix.py", "F2Matrix", "matvec")]["argumentDescriptions"] = {
    "vector": "長さwidthの0・1のlist、または第jビットが第j成分を表す整数。",
}
COMPLEXITY_BY_MODULE["linear_algebra/F2Matrix.py"] = {
    "F2Matrix": "O(H*(1+ceil(W/w)))。Hは行数、Wは列数、wは整数の1桁のビット数。rows省略時はO(H+ceil(W/w))",
    "from_lists": "O(H*W*(1+ceil(W/w)))。H行W列、wは整数の1桁のビット数",
    "identity": "O(N*(1+ceil(N/w)))。N=size、wは整数の1桁のビット数",
    "copy": "O(H*(1+ceil(W/w)))。H行W列、wは整数の1桁のビット数",
    "to_lists": "O(H*W*(1+ceil(W/w)))。H行W列、wは整数の1桁のビット数",
    "get": "O(1+ceil(W/w))。Wは列数、wは整数の1桁のビット数",
    "set": "O(1+ceil(W/w))。Wは列数、wは整数の1桁のビット数",
    "multiply": "H×MとM×Kの積。最悪O(H*M*(1+ceil(M/w)+ceil(K/w)))。密なら8ビット単位の表引き、疎なら左行列の非零要素のみ走査。wは整数の1桁のビット数",
    "and_or_product": "O(H*M*(1+ceil(M/w)+ceil(K/w)))。H×MとM×Kの積、wは整数の1桁のビット数",
    "power": "O(log(exponent+1))回の行列積。指数0は単位行列の生成のみ",
    "sweep": "O(H*P*(1+ceil(W/w)))。H行W列、P=pivot_end、wは整数の1桁のビット数",
    "rank": "O(H*(min(H,W)+1)*(1+ceil(W/w)))。H行W列、wは整数の1桁のビット数",
    "determinant": "O(N²*(1+ceil(N/w)))。N行N列、wは整数の1桁のビット数",
    "inverse": "O(N²*(1+ceil(N/w)))。N行N列、wは整数の1桁のビット数",
    "matvec": "O(H*(1+ceil((H+W)/w)))。list入力ではO(W*(1+ceil(W/w)))も必要。H行W列、wは整数の1桁のビット数",
    "__mul__": "multiplyと同じ",
    "__pow__": "powerと同じ",
    "__eq__": "O(H*(1+ceil(W/w)))。H行W列、wは整数の1桁のビット数",
}

MODULE_CAPABILITIES["graph_connectivity/AdvancedConnectivity.py"] = (
    "無向グラフの二辺・三辺連結成分と、各頂点の成分番号を求める。",
    "有向辺の追加時系列から、強連結成分の併合をUnion-Findで再現する辺番号列を求める。",
)
CLASS_DETAILS_BY_SYMBOL[("graph_connectivity/AdvancedConnectivity.py", "ThreeEdgeConnectedComponents")] = {
    "description": "任意の2辺を取り除いても互いに到達できる頂点を、同じ三辺連結成分にまとめる。",
    "constructorCreates": "groupsは三辺連結成分ごとの頂点list、component[v]は頂点vの成分番号。groups2・component2は二辺連結成分に対応する。",
    "argumentDescriptions": {"n": "頂点数。", "edges": "無向辺(u,v)の列。1本につき1個を渡す。多重辺と自己ループを扱える。"},
}
API_DETAILS_BY_SYMBOL[("graph_connectivity/AdvancedConnectivity.py", None, "incremental_scc_offline")] = {
    "description": "有向辺を順番に追加したときの強連結成分の合流を、すべての時刻について求める。",
    "argumentDescriptions": {"n": "頂点数。", "edges": "追加順の有向辺(u,v)の列。処理前にすべての追加辺を渡す。入力は変更しない。"},
    "returnFormat": "list[list[int]]",
    "returnDescription": "長さMのlist。result[t]内の各辺番号iについて、元のedges[i]の両端点をUnion-Findで併合すると、時刻tの追加直後の強連結成分を再現できる。空listは併合なし。同じ辺番号は1回だけ現れ、全体で高々max(N-1,0)個。",
}
COMPLEXITY_BY_MODULE["graph_connectivity/AdvancedConnectivity.py"] = {
    "ThreeEdgeConnectedComponents": "O(N+M)時間・領域。Nは頂点数、Mは辺数",
    "__getitem__": "O(1)",
    "incremental_scc_offline": "O((N+M) log(M+2))時間、O(N+M)追加領域",
}
CLASS_DETAILS_BY_SYMBOL[("graph_matching/GeneralWeightedMatching.py", "GeneralWeightedMatching")] = {
    "description": "一般の無向グラフで、端点を共有しない辺の重み合計を最大化する。",
    "constructorCreates": "vertex_count頂点で辺のないグラフ。add_edgeで整数重みの辺を登録し、runで各頂点の相手を求める。",
    "argumentDescriptions": {"infinity": "双対更新の上限値。辺の重みより十分大きい正整数を指定する。通常は既定値を使う。"},
}
API_DETAILS_BY_SYMBOL[("graph_matching/GeneralWeightedMatching.py", "GeneralWeightedMatching", "add_edge")] = {
    "description": "2頂点の間に整数重みの無向辺を登録する。すべての辺をrunの前に追加する。",
    "argumentDescriptions": {"first": "辺の一方の端点。", "second": "辺のもう一方の端点。", "weight": "辺を選んだときに加算する整数。0以下は無視する。同じ端点間では最大値だけを保持する。"},
    "returnFormat": "None",
    "returnDescription": "登録した重みを更新する。自己ループは無視する。範囲外の頂点はIndexError。",
}
COMPLEXITY_BY_MODULE["graph_matching/GeneralWeightedMatching.py"] = {
    "GeneralWeightedMatching": "O(N²)時間・領域。N=vertex_count",
    "add_edge": "O(1)",
    "run": "初回 O(N³) 時間・O(N²) 空間。2 回目以降は配列のコピーに O(N)。整数演算は O(1) とする",
}

_threshold = "range_query/StaticThresholdSearch.py"
_threshold_name = "StaticThresholdSearch"
SEARCH_TERMS_BY_MODULE[_threshold] = ("しきい値探索", "閾値探索", "境界探索", "next_ge", "prev_ge", "next_le", "prev_le")
MODULE_CAPABILITIES[_threshold] = (
    "指定位置から右または左へ、しきい値以上の値が初めて現れる添字を探す。",
    "半開区間に限定した検索、しきい値以下の検索、等号を除いた検索にも対応する。",
)
CLASS_DETAILS_BY_SYMBOL[(_threshold, _threshold_name)] = {
    "description": "固定配列をブロックに分け、しきい値と比較するための最大値または最小値を保持する。",
    "argumentDescriptions": {
        "values": "順に並べる値のiterable。要素としきい値の大小を < で一貫して比較できること。入力は浅くコピーする。",
        "smaller": "Falseならしきい値以上、Trueならしきい値以下を探す。",
    },
    "constructorCreates": "nextで右へ、prevで左へ検索し、first・lastで半開区間内の最初・最後の位置を探せる。値の更新には対応しない。",
}
COMPLEXITY_BY_MODULE[_threshold] = {
    _threshold_name: "O(N+1)時間・領域。Nは列の長さ、比較1回をO(1)とする",
    "first": "O(log(N+2))時間・O(1)追加空間",
    "last": "O(log(N+2))時間・O(1)追加空間",
    "next": "O(log(N+2))時間・O(1)追加空間",
    "prev": "O(log(N+2))時間・O(1)追加空間",
    "__len__": "O(1)", "tolist": "O(N)時間・追加空間",
    "__str__": "O(N)と各要素の文字列化", "__repr__": "O(N)と各要素の文字列化",
}
for _method, _span, _order in (
    ("next", "[l, N)", "最小"), ("prev", "[0, r)", "最大"),
    ("first", "[l, r)", "最小"), ("last", "[l, r)", "最大"),
):
    _args = {}
    if _method != "prev":
        _args["l"] = "検索に含める左端。0からNまで。"
    if _method != "next":
        _args["r"] = "検索に含めない右端。0からNまで。"
    _args["x"] = "比較するしきい値。標準はx以上、smaller=Trueならx以下。"
    _args["strict"] = "Trueなら等号を除き、標準はxより大きい値、smaller=Trueならx未満を探す。"
    API_DETAILS_BY_SYMBOL[(_threshold, _threshold_name, _method)] = {
        "description": f"半開区間 {_span} で比較条件を満たす{_order}の添字を探す。",
        "argumentDescriptions": _args,
        "returnFormat": "int",
        "returnDescription": f"条件を満たす{_order}の添字。該当しないときは配列全体の長さN。範囲外の指定はIndexError。" + ("l > r もIndexError。" if _method in ("first", "last") else ""),
    }
for _method, _description, _format, _returns in (
    ("__len__", "検索対象の配列の長さを返す。", "int", "入力要素数N。検索に失敗した場合の返り値と同じ。"),
    ("tolist", "検索対象を入力順に取り出す。", "list[object]", "長さNの新しいlist。要素自体はコピーしない。"),
    ("__str__", "検索対象の配列を表示する。", "str", "入力順のlistの文字列表現。"),
    ("__repr__", "配列と比較方向を型名付きで表示する。", "str", "StaticThresholdSearch([...], smaller=False)などの形式。"),
):
    API_DETAILS_BY_SYMBOL[(_threshold, _threshold_name, _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
    }

SEARCH_TERMS_BY_MODULE["string/DequePalindromicTree.py"] = (
    "両端回文木", "double-ended eertree", "回文の種類数", "回文接頭辞", "回文接尾辞", "回文の総出現回数",
)
MODULE_CAPABILITIES["string/DequePalindromicTree.py"] = (
    "列の両端へ要素を追加・削除しながら、空でない回文の種類数と総出現回数を保つ。",
    "最長の回文接頭辞・接尾辞の長さをO(1)で取得する。",
)
CLASS_DETAILS_BY_SYMBOL[("string/DequePalindromicTree.py", "DequePalindromicTree")] = {
    "description": "文字列や整数列の両端を更新し、回文の種類数・総出現回数と最長回文接頭辞・接尾辞を保つ。回文は空でない連続部分列に限る。",
    "constructorCreates": "sequenceと同じ並びの列。append・appendleftで追加し、pop・popleftで削除する。query()で回文の種類数と最長回文接頭辞・接尾辞の長さ、palindrome_countで総出現回数を取得できる。",
    "argumentDescriptions": {"sequence": "hash可能な要素の反復可能オブジェクト。str・bytes・整数列など。省略時は空。入力は変更しない。"},
}
for _method, _description, _format, _returned in (
    ("append", "列の末尾へ1要素追加し、回文の情報を更新する。", "None", "末尾へsymbolを追加した状態になる。"),
    ("appendleft", "列の先頭へ1要素追加し、回文の情報を更新する。", "None", "先頭へsymbolを追加した状態になる。"),
    ("pop", "末尾の1要素を削除し、回文の情報を更新する。", "object", "削除した末尾要素。空の列ではIndexError。"),
    ("popleft", "先頭の1要素を削除し、回文の情報を更新する。", "object", "削除した先頭要素。空の列ではIndexError。"),
    ("distinct_count", "現在の列に現れる、異なる非空回文の種類数を取得する。", "int", "同じ内容の回文は出現位置が違っても1種類と数える。空の列では0。"),
    ("palindrome_count", "現在の列で回文になっている空でない区間を数える。", "int", "同じ文字列でも位置が違えば別々に数え、重なりも含む。abaならaが2回、bとabaが各1回で4。空の列では0。"),
    ("longest_prefix", "先頭から始まる最長の回文の長さを取得する。", "int", "回文となる接頭辞の最大の長さ。空の列では0。"),
    ("longest_suffix", "末尾で終わる最長の回文の長さを取得する。", "int", "回文となる接尾辞の最大の長さ。空の列では0。"),
    ("query", "回文の種類数と、最長回文接頭辞・接尾辞の長さをまとめて取得する。", "tuple[int, int, int]", "(count, prefix_length, suffix_length)。空の列では(0,0,0)。"),
    ("tolist", "現在の列を先頭から末尾の順で取り出す。", "list[object]", "長さlen(self)の新しいlist。要素自体はコピーしない。listの追加・削除では元の列は変わらない。"),
    ("__len__", "現在保持する列の長さを取得する。", "int", "列の要素数。内部の回文ノード数ではない。"),
    ("__str__", "現在の列を先頭から末尾の順で表示する。", "str", "tolist()と同じlistの文字列表現。状態は変更しない。"),
    ("__repr__", "型名と現在の列を表示する。", "str", "DequePalindromicTree([...])の形式。状態は変更しない。"),
):
    API_DETAILS_BY_SYMBOL[("string/DequePalindromicTree.py", "DequePalindromicTree", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returned,
    }
for _method in ("append", "appendleft"):
    API_DETAILS_BY_SYMBOL[("string/DequePalindromicTree.py", "DequePalindromicTree", _method)]["argumentDescriptions"] = {
        "symbol": "追加するhash可能な1要素。格納中はhash値と等値比較の意味を変えない。strなら1文字ずつ、bytesなら整数を渡す。",
    }
API_DETAILS_BY_SYMBOL[("string/DequePalindromicTree.py", "DequePalindromicTree", "query")]["returnParts"] = [
    {"name": "count", "format": "int", "description": "異なる非空回文の種類数。"},
    {"name": "prefix_length", "format": "int", "description": "最長の回文接頭辞の長さ。"},
    {"name": "suffix_length", "format": "int", "description": "最長の回文接尾辞の長さ。"},
]
COMPLEXITY_BY_MODULE["string/DequePalindromicTree.py"] = {
    "DequePalindromicTree": "期待O(N log(N+2)+1)時間、O(N+1)領域。Nは初期列の長さ。hash・等値比較1回をO(1)とする",
    "append": "償却期待O(log(L+2))。Lはこれまでの列の最大長。hash・等値比較1回をO(1)とする",
    "appendleft": "償却期待O(log(L+2))。Lはこれまでの列の最大長。hash・等値比較1回をO(1)とする",
    "pop": "償却期待O(1)。hash・等値比較1回をO(1)とする",
    "popleft": "償却期待O(1)。hash・等値比較1回をO(1)とする",
    "distinct_count": "O(1)", "palindrome_count": "O(1)", "longest_prefix": "O(1)", "longest_suffix": "O(1)",
    "query": "O(1)", "__len__": "O(1)", "tolist": "O(N)。Nは現在の列の長さ",
    "__str__": "O(N)と各要素の文字列化。Nは現在の列の長さ",
    "__repr__": "O(N)と各要素の文字列化。Nは現在の列の長さ",
}

API_DETAILS_BY_SYMBOL[("linear_algebra/Matrix.py", None, "matrix_multiply")] = {
    "description": "長方形行列firstとsecondの積を、各成分でmodを取って求める。",
    "argumentDescriptions": {
        "first": "H行D列の整数の2次元list。",
        "second": "D行W列の整数の2次元list。firstの列数とsecondの行数を一致させる。",
        "mod": "各成分を割った余りを求める法。0は指定しない。",
    },
    "returnFormat": "list[list[int]]",
    "returnDescription": "H行W列の新しい行列。result[i][j]はfirstのi行目とsecondのj列目の内積をmodで割った余り。入力は変更しない。",
}
API_DETAILS_BY_SYMBOL[("linear_algebra/Strassen.py", None, "strassen_matrix_multiply")] = {
    "description": "長方形行列firstとsecondの積をStrassen法で求める。mod=Noneなら整数の積をそのまま返す。",
    "argumentDescriptions": {
        "first": "H行D列の整数の2次元list。",
        "second": "D行W列の整数の2次元list。firstの列数とsecondの行数を一致させる。",
        "mod": "各成分を割った余りを求める法。Noneなら剰余を取らない。0は指定しない。",
        "threshold": "分割を止めて通常の行列積へ切り替える正方行列のサイズ。1以上。大きいほど分割回数が減る。",
    },
    "returnFormat": "list[list[int]]",
    "returnDescription": "H行W列の新しい行列。result[i][j]はfirstのi行目とsecondのj列目の内積。modを指定した場合はその余り。入力は変更しない。",
}
COMPLEXITY_BY_MODULE.setdefault("linear_algebra/Matrix.py", {})["matrix_multiply"] = "O(H D W)時間、O(H W + D W)追加領域。整数の四則演算をO(1)とする"
COMPLEXITY_BY_MODULE["linear_algebra/Strassen.py"] = {
    "strassen_matrix_multiply": "thresholdを定数としてO(S^log2(7))時間、O(S^2)追加領域。SはH,D,Wの最大値を切り上げた2冪。整数の四則演算をO(1)とする",
}

CLASS_DETAILS_BY_SYMBOL[("segment_tree/RangeLinearAddRangeMin.py", "RangeLinearAddRangeMin")] = {
    "description": "整数列の区間に等差数列を足し、区間の最小値とその位置を求める。",
    "constructorCreates": "values を初期列として保持する。add で加算し、query で最小値、argmin でその最も左の位置を取得できる。",
    "argumentDescriptions": {"values": "初期整数列のiterable。空の列も構築できる。"},
}
for _method, _format, _description in (
    ("tolist", "list[int]", "加算後の値を元のindex順に並べた新しいlist。内部状態は変えない。"),
    ("__str__", "str", "tolist()の文字列表現。"),
    ("__repr__", "str", "RangeLinearAddRangeMin([...])の形式で型名と現在の列を表示する。"),
):
    API_DETAILS_BY_SYMBOL[("segment_tree/RangeLinearAddRangeMin.py", "RangeLinearAddRangeMin", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _description,
    }

SEARCH_TERMS_BY_MODULE["union_find/PotentialUnionFind.py"] = (
    "群の重み付きUnion-Find", "ポテンシャル付きDSU", "非可換群", "差分制約",
)
MODULE_CAPABILITIES["union_find/PotentialUnionFind.py"] = (
    "頂点間の群の差を指定する制約を追加し、矛盾する制約は拒否する。",
    "同じ連結成分に属する2頂点の差を取得する。可逆行列・順列などの非可換群にも対応する。",
)
CLASS_DETAILS_BY_SYMBOL[("union_find/PotentialUnionFind.py", "PotentialUnionFind")] = {
    "description": "未知の頂点値に対する群の差を保つ。merge(a,b,d)はx_b=op(x_a,d)を追加し、diff(a,b)はop(inv(x_a),x_b)を返す。",
    "constructorCreates": "size個の独立した頂点。mergeで矛盾しない制約だけを追加し、diffで接続済みの頂点間の差を取得できる。",
    "argumentDescriptions": {
        "size": "頂点数。0以上。",
        "op": "群の積op(a,b)。入力を変更しない。非可換でもよい。",
        "inv": "群の逆元inv(a)。入力を変更しない。",
        "unit": "群の単位元。格納する群の要素は後から変更せず、同じ要素は==で等しくなる表現を使う。",
    },
}
for _method, _description, _format, _returned in (
    ("find", "所属する連結成分の代表頂点を取得する。", "int", "代表頂点の番号。mergeによって変わることがある。"),
    ("weight", "現在の代表頂点からnodeへの群の差を取得する。", "object", "op(inv(x_root),x_node)。代表頂点が変われば値も変わる。"),
    ("merge", "x_second=op(x_first,difference)という制約を追加する。", "bool", "矛盾しなければTrue。既知の制約と矛盾する場合はFalseを返し、その制約を追加しない。"),
    ("diff", "firstからsecondへの群の差を取得する。", "object | None", "接続済みならop(inv(x_first),x_second)。未接続ならNone。"),
    ("same", "2頂点が同じ連結成分にあるか判定する。", "bool", "既に差が定まっている2頂点ならTrue。"),
    ("size", "nodeの連結成分に含まれる頂点数を取得する。", "int", "node自身を含む頂点数。"),
    ("tolist", "各頂点の代表頂点と、その代表頂点からの差を取り出す。", "list[tuple[int, object]]", "頂点番号順の(root, op(inv(x_root),x_vertex))。群の要素自体はコピーしない。"),
    ("__str__", "各頂点の代表頂点と差を表示する。", "str", "tolist()の文字列表現。"),
    ("__repr__", "型名と各頂点の代表頂点・差を表示する。", "str", "PotentialUnionFind([...])の形式。"),
):
    API_DETAILS_BY_SYMBOL[("union_find/PotentialUnionFind.py", "PotentialUnionFind", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returned,
    }
API_DETAILS_BY_SYMBOL[("union_find/PotentialUnionFind.py", "PotentialUnionFind", "merge")]["argumentDescriptions"] = {
    "first": "差の基準となる頂点。",
    "second": "基準値にdifferenceを右から掛けた値を持つ頂点。",
    "difference": "op(inv(x_first),x_second)として指定する群の要素。",
}
API_DETAILS_BY_SYMBOL[("union_find/PotentialUnionFind.py", "PotentialUnionFind", "diff")]["argumentDescriptions"] = {
    "first": "差の基準となる頂点。",
    "second": "基準からの差を求める頂点。",
}
API_DETAILS_BY_SYMBOL[("union_find/PotentialUnionFind.py", "PotentialUnionFind", "same")]["argumentDescriptions"] = {
    "first": "接続を調べる一方の頂点。",
    "second": "接続を調べるもう一方の頂点。",
}
for _method in ("find", "weight", "size"):
    API_DETAILS_BY_SYMBOL[("union_find/PotentialUnionFind.py", "PotentialUnionFind", _method)]["argumentDescriptions"] = {"node": "対象の頂点。"}
COMPLEXITY_BY_MODULE["union_find/PotentialUnionFind.py"] = {
    "PotentialUnionFind": "O(N)時間・領域。N=size",
    **{_method: "償却O(α(N) T)。Tは群の積・逆元・等値比較1回の最大時間"
       for _method in ("find", "weight", "merge", "diff", "same", "size")},
    "tolist": "O(N α(N) T)時間、O(N)追加領域。Tは群演算1回の時間",
    "__str__": "O(N α(N) T)と各要素の文字列化",
    "__repr__": "O(N α(N) T)と各要素の文字列化",
}

SEARCH_TERMS_BY_MODULE["tree/CentroidDistanceAdd.py"] = ("距離区間加算", "輪郭更新", "contour add", "重心分解")
MODULE_CAPABILITIES["tree/CentroidDistanceAdd.py"] = (
    "重みなし木で、ある頂点からの距離が半開区間に入るすべての頂点へ加算する。",
    "更新後の頂点値を1点ずつ取得する。構築O(N log N)、更新・取得O(log² N)。",
)
CLASS_DETAILS_BY_SYMBOL[("tree/CentroidDistanceAdd.py", "CentroidDistanceAdd")] = {
    "description": "静的な重みなし木で距離区間への加算と頂点値の取得を行う。",
    "constructorCreates": "valuesを初期頂点値として持つ木。addで距離条件に合う頂点へ加算し、getで更新後の頂点値を読む。",
    "argumentDescriptions": {
        "tree": "連結な重みなし無向木の隣接list。空の木は指定しない。",
        "values": "頂点番号順の初期値。長さは頂点数と一致させる。省略時はすべて0。",
    },
}
API_DETAILS_BY_SYMBOL[("tree/CentroidDistanceAdd.py", "CentroidDistanceAdd", "add")] = {
    "description": "vertexからの距離が半開区間[lower, upper)に入る頂点へdeltaを加える。",
    "argumentDescriptions": {
        "lower": "距離の下限。下限と同じ距離の頂点も含む。",
        "upper": "距離の上限。上限と同じ距離の頂点は含まない。Noneなら上限なし。",
        "delta": "条件に合う各頂点へ加える値。負でもよい。",
    },
    "returnFormat": "None",
    "returnDescription": "条件に合う頂点値を更新する。距離範囲が空なら何も変更しない。",
}
API_DETAILS_BY_SYMBOL[("tree/CentroidDistanceAdd.py", "CentroidDistanceAdd", "get")] = {
    "description": "初期値とこれまでの距離区間加算を反映したvertexの値を取得する。",
    "returnFormat": "number",
    "returnDescription": "vertexの初期値と、vertexを対象としたすべてのaddのdeltaの合計。",
}
COMPLEXITY_BY_MODULE["tree/CentroidDistanceAdd.py"] = {
    "CentroidDistanceAdd": "O(N log N)時間・領域。Nは頂点数",
    "add": "O(log² N)", "get": "O(log² N)",
}
for _module, _owner, _cost, _format, _result in (
    ("tree/CentroidDistanceAdd.py", "CentroidDistanceAdd", "O(N log² N)", "list[number]",
     "長さNの新しいlist。頂点番号順で、result[v]はget(v)と同じ現在値。これまでの距離区間加算を反映する。"),
    ("tree/CentroidDecomposition.py", "CentroidDistanceFenwick", "O(N)", "list[number]",
     "長さNの新しいlist。頂点番号順で、result[v]は頂点vの現在値。add・setによる更新を反映し、距離範囲の合計ではない。"),
    ("range_query/StaticRangeMode.py", "StaticRangeMode", "O(N)", "list[object]",
     "構築時のvaluesを元の添字順に並べた長さNの新しいlist。要素自体はコピーせず共有する。"),
):
    for _method in ("tolist", "__str__", "__repr__"):
        API_DETAILS_BY_SYMBOL[(_module, _owner, _method)] = {
            "description": ("配列を入力順に取り出す。" if _owner == "StaticRangeMode" else
                            "現在の値を元の頂点番号・添字順に取り出す。"),
            "returnFormat": _format if _method == "tolist" else "str",
            "returnDescription": _result if _method == "tolist" else
                ("tolist()と同じ内容の文字列表現。" if _method == "__str__" else _owner + "([...])の形式。"),
        }
        COMPLEXITY_BY_MODULE[_module][_method] = _cost + "時間。Nは要素数" + ("" if _method == "tolist" else "。加えて各要素の文字列化")

SEARCH_TERMS_BY_MODULE["number_theory/MinMod.py"] = ("剰余最小値", "一次式の最小剰余")
MODULE_CAPABILITIES["number_theory/MinMod.py"] = ("連続した添字範囲で、一次式を法で割った余りの最小値を対数時間で求める。",)
COMPLEXITY_BY_MODULE["number_theory/MinMod.py"] = {
    "min_mod": "O(log(modulus+1))時間、O(1)追加領域。整数演算をO(1)とする",
}
API_DETAILS_BY_SYMBOL[("number_theory/MinMod.py", None, "min_mod")] = {
    "description": "半開区間[0, n)の整数iに対する(multiplier*i+addend)%modulusの最小値を求める。",
    "argumentDescriptions": {
        "n": "調べる項数。正の整数。",
        "modulus": "剰余の法。正の整数。",
        "multiplier": "iに掛ける整数。負でもよい。",
        "addend": "各項へ加える整数。負でもよい。",
    },
    "returnFormat": "int",
    "returnDescription": "0以上modulus未満の最小の余り。最小値を取る添字は返さない。",
}
MODULE_CAPABILITIES["rational/FractionSearch.py"] = (
    "分子・分母の上限を守り、指定した正の有理数を上下から最も近い分数で挟む。",
    "分数の大小に関して単調な判定条件の境界を探す。",
)
COMPLEXITY_BY_MODULE["rational/FractionSearch.py"] = {
    "rational_bounds": "O(log(max(numerator, denominator)+1))時間、O(1)追加領域。整数演算をO(1)とする",
    "stern_brocot_binary_search": "O((T+1) log(limit+2))時間、O(log(limit+2))追加領域。Tはpredicate1回の時間。整数演算をO(1)とする",
}
API_DETAILS_BY_SYMBOL[("rational/FractionSearch.py", None, "rational_bounds")] = {
    "description": "分子・分母がlimit以下の正の既約分数から、numerator/denominatorを上下から最も近く挟む2つを求める。",
    "argumentDescriptions": {
        "numerator": "近似したい正の有理数の分子。1以上。既約でなくてもよい。",
        "denominator": "近似したい有理数の分母。1以上。",
        "limit": "返す分数の分子・分母それぞれの上限。1以上。",
    },
    "returnFormat": "tuple[tuple[int, int], tuple[int, int]]",
    "returnDescription": "(lower, upper)。各要素は(分子, 分母)。lowerは対象以下の最大の分数、upperは対象以上の最小の分数。候補がなければlower=(0, 1)、upper=(1, 0)。対象を正確に表せる場合は上下が等しい。",
}
API_DETAILS_BY_SYMBOL[("rational/FractionSearch.py", None, "stern_brocot_binary_search")] = {
    "description": "分子・分母がlimit以下の既約分数で、単調な判定がFalseからTrueへ切り替わる境界を挟む。",
    "argumentDescriptions": {
        "predicate": "predicate((分子, 分母))が真偽値を返す関数。分数が増えるとFalseからTrueへ高々1回だけ変わる。",
        "limit": "分子・分母それぞれの上限。0以上。",
    },
    "returnFormat": "tuple[tuple[int, int], tuple[int, int]]",
    "returnDescription": "(lower, upper)。各要素は(分子, 分母)。lowerはFalseとなる最大の候補、upperはTrueとなる最小の候補。下側がなければ(0, 1)、上側がなければ(1, 0)。0が既にTrueなら上下とも(0, 1)。limit=0なら判定せず((0, 1), (1, 0))。",
}

MODULE_CAPABILITIES["combinatorics/ArbitraryBinomial.py"] = (
    "nが法より大きい場合も、素数冪や任意の合成数の法で二項係数を求める。",
    "素数冪ごとの逆階乗表とCRT係数を再利用し、多数の問い合わせを処理する。",
)
MODULE_CAPABILITIES["combinatorics/QBinomial.py"] = (
    "固定したqと素数の法でq二項係数を求める。q=0・1や小さい位数にも対応する。",
)
CLASS_DETAILS_BY_SYMBOL[("combinatorics/QBinomial.py", "QBinomial")] = {
    "description": "固定したqで重み付けした二項係数を、素数mod上で求める表。",
    "constructorCreates": "C(number, chosen)でq二項係数の剰余を繰り返し取得できる。q階乗が0になる場合は通常の二項係数との積へ分ける。",
    "argumentDescriptions": {
        "q": "q二項係数の重み。整数。負でもよく、modで正規化する。",
        "maximum": "前計算するnumberの上限。0以上。",
        "mod": "素数の法。2以上。素数であることは利用側で保証する。",
    },
}
API_DETAILS_BY_SYMBOL[("combinatorics/QBinomial.py", "QBinomial", "C")]["argumentDescriptions"] = {
    "number": "選択対象の個数n。maximum以下を指定すれば前計算の範囲で処理する。負なら0を返す。",
    "chosen": "選ぶ個数k。k<0またはk>nなら0を返す。",
}
COMPLEXITY_BY_MODULE["combinatorics/QBinomial.py"] = {
    "QBinomial": "q=0ならO(1)。それ以外はO(maximum + log mod)時間・O(maximum)領域を上限とする",
    "C": "q=0ならO(1)。n<=maximumかつn<modならO(1)。準備範囲内でn>=modならO(log_mod(n+1))。範囲外では未準備のLucas桁(a,b)ごとにO(min(b,a-b)+log mod)を追加。周期未検出かつ表の範囲外ならValueError",
}
for _owner, _description, _creates, _arguments in (
    ("PrimePowerBinomial", "素数冪の法で、nが法より大きい二項係数も求める。", "素因子を除いた階乗・逆階乗を必要な範囲まで拡張し、C(n,k)を繰り返し計算する。", {
        "prime": "法の底となる素数。2以上。素数判定は行わない。",
        "exponent": "法の指数。1以上。法はprime**exponentになる。",
    }),
    ("ArbitraryModBinomial", "固定した正の法で二項係数を求める。法が合成数でもよい。", "法を素数冪へ分解し、C(n,k)で各剰余を前計算したCRT係数により合成する。", {
        "mod": "正の法。素因数分解の保証範囲である64ビット以内を使う。1ならすべて0。",
    }),
    ("LargePrimeFactorial", "大きい素数の法で、階乗と二項係数を多項式の多点評価により求める。", "factorial(n)でn!の剰余、C(n,k)で二項係数の剰余を取得できる。計算済みの階乗値をキャッシュする。", {
        "mod": "素数の法。素数判定の保証範囲である64ビット以内を使う。",
    }),
):
    CLASS_DETAILS_BY_SYMBOL[("combinatorics/ArbitraryBinomial.py", _owner)] = {
        "description": _description, "constructorCreates": _creates,
        "argumentDescriptions": _arguments,
    }
    API_DETAILS_BY_SYMBOL[("combinatorics/ArbitraryBinomial.py", _owner, "C")]["argumentDescriptions"] = {
        "n": "選択対象の個数。法以上でもよい。負なら0を返す。",
        "k": "選ぶ個数。0<=k<=n以外なら0を返す。",
    }
COMPLEXITY_BY_MODULE["combinatorics/ArbitraryBinomial.py"] = {
    "PrimePowerBinomial": "O(e log(e+1))整数演算、O(e)領域。e=exponent。階乗表は遅延生成",
    "PrimePowerBinomial.C": "O(log_p(n+1))時間。p=prime。表をL要素拡張する呼び出しにはO(L+log M)を追加。M=p**exponent、表は最大O(M)領域",
    "ArbitraryModBinomial": "素因数分解の時間 + O(r log mod + Σ e_i log(e_i+1))整数演算。rは異なる素因数の数、e_iはその指数。階乗表は遅延生成",
    "ArbitraryModBinomial.C": "素数冪成分ごとにO(log_p(n+1))、表の拡張分を追加。大きい素数成分pではO(log_p(n+1))回の階乗計算と逆元計算（1回O(log p)）。CRT合成はO(r)",
    "LargePrimeFactorial": "素数判定のO(log mod)時間、O(1)初期領域。64ビット整数演算をO(1)とする",
    "factorial": "キャッシュ済みなら期待O(1)。未計算ならO(sqrt(n) log²(n+2))時間・O(sqrt(n) log(n+2))作業領域を目安とし、係数の整数演算をO(1)とする",
    "LargePrimeFactorial.C": "O(log_mod(n+1))桁。各桁で階乗3回と逆元計算1回。未計算の階乗1回はO(sqrt(mod) log²(mod))、逆元1回はO(log mod)",
}
API_DETAILS_BY_SYMBOL[("combinatorics/ArbitraryBinomial.py", "LargePrimeFactorial", "factorial")]["argumentDescriptions"] = {
    "n": "階乗の引数。0<=n<modでn!の剰余を求め、それ以外は0を返す。",
}

MODULE_CAPABILITIES["polynomial/PolynomialFactorization.py"] = (
    "素数の法で多項式を既約なモニック因子へ分解し、重複する因子もその回数だけ返す。",
)
API_DETAILS_BY_SYMBOL[("polynomial/PolynomialFactorization.py", None, "factor_polynomial")] = {
    "description": "最高次係数を1へ正規化した多項式を、素数mod上でそれ以上分解できない因子の積へ分ける。",
    "argumentDescriptions": {
        "polynomial": "定数項から順に並べた係数列。末尾の0は無視する。零多項式ではValueError。",
        "mod": "素数の法。2以上。素数判定は行わない。",
        "seed": "因子の分割に使う乱数のseed。同じ環境での再現に使う。",
    },
    "returnFormat": "list[list[int]]",
    "returnDescription": "各要素が既約因子の昇べき順係数列。同じ因子は重複度だけ現れ、次数・係数列の辞書順に並ぶ。非定数入力では各因子の最高次係数は1で、元の最高次係数は含まない。非零定数cだけの入力では[[c % mod]]。",
}
COMPLEXITY_BY_MODULE["polynomial/PolynomialFactorization.py"] = {
    "factor_polynomial": "期待 O(N M(N) (log mod + log(N+1)))を上限の目安とする。Nは次数、M(N)は多項式積の時間。因子次数と乱数に依存し、試行回数の最悪保証はない",
    "half_gcd": "O(M(N) log(N+1))。Nは入力の最大次数、M(N)は多項式積の時間",
    "polynomial_inverse": "O(M(N) log(N+1))。Nは入力の最大次数、M(N)は多項式積の時間",
}
COMPLEXITY_BY_MODULE["polynomial/PolynomialModularPower.py"] = {
    "polynomial_inverse_mod": "O(M(L) log(L+1))。Lは入力の最大次数、M(L)は多項式積の時間",
    "polynomial_pow_mod": "O(M(L) + M(N) log(|exponent|+1))。Nはmodulusの次数、Lは入力の最大次数、M(N)は多項式積の時間。負の指数では逆元のO(M(L) log(L+1))を追加",
}
for _name, _description, _returns in (
    ("polynomial_inverse_mod", "polynomialを掛けるとmodulusで割った余りが1になる多項式を求める。互いに素でなければZeroDivisionError。", "逆元の定数項から順の係数列。次数はmodulus未満。末尾の0は含まない。"),
    ("polynomial_pow_mod", "polynomialのexponent乗をmodulusで割った余りを求める。同じ法多項式の逆係数列を再利用する。", "剰余の定数項から順の係数列。次数はmodulus未満。零多項式は[]。exponent=0では[1]。負の指数で逆元がなければZeroDivisionError。"),
):
    API_DETAILS_BY_SYMBOL[("polynomial/PolynomialModularPower.py", None, _name)] = {
        "description": _description,
        "argumentDescriptions": {
            "polynomial": "定数項から順の係数列。",
            "modulus": "割る多項式の昇べき順係数列。末尾の0を除いた次数が1以上。",
            "mod": "係数を計算する素数の法。",
        },
        "returnFormat": "list[int]", "returnDescription": _returns,
    }
API_DETAILS_BY_SYMBOL[("polynomial/PolynomialModularPower.py", None, "polynomial_pow_mod")]["argumentDescriptions"]["exponent"] = "整数の指数。負なら多項式の逆元を先に求める。"
API_DETAILS_BY_SYMBOL[("polynomial/PolynomialFactorization.py", None, "half_gcd")] = {
    "description": "2つの多項式の最大公約多項式を求め、最高次係数を1に揃える。変換行列は返さない。",
    "argumentDescriptions": {"first": "1つ目の昇べき順係数列。", "second": "2つ目の昇べき順係数列。", "mod": "係数を計算する素数の法。"},
    "returnFormat": "list[int]",
    "returnDescription": "モニックな最大公約多項式の昇べき順係数列。互いに素なら[1]、両方とも零多項式なら[]。",
}
API_DETAILS_BY_SYMBOL[("polynomial/PolynomialFactorization.py", None, "polynomial_inverse")] = {
    "description": "firstを掛けるとmodulusで割った余りが1になる多項式を、存在するかどうかと一緒に返す。",
    "argumentDescriptions": {"first": "逆元を求める多項式の昇べき順係数列。", "modulus": "次数1以上の法多項式。昇べき順係数列。", "mod": "係数を計算する素数の法。"},
    "returnFormat": "tuple[bool, list[int]]",
    "returnDescription": "(存在するか, 逆元の昇べき順係数列)。互いに素なら(True, inverse)、逆元がなければ(False, [])。inverseの次数はmodulus未満。",
}
CLASS_DETAILS_BY_SYMBOL[("polynomial/PolynomialFactorization.py", "HalfGCD")] = {
    "description": "多項式のGCDと逆元判定をstatic methodとして持つ。状態は保持しない。",
    "constructorCreates": "gcd(first, second, mod)でモニックGCD、PolyInv(first, modulus, mod)で(存在するか, 逆元の係数列)を取得できる。instanceを作らずclassからも呼べる。",
}

API_DETAILS_BY_SYMBOL.update({
    ("polynomial/GeometricMultipointEvaluation.py", None, "multipoint_evaluation_geometric"): {
        "description": "多項式fの値を、初項initial・公比ratioの等比数列上でまとめて求める。",
        "argumentDescriptions": {
            "polynomial": "fの定数項から順の係数列。",
            "initial": "最初の評価点。0も指定できる。",
            "ratio": "評価点の公比。0・1も指定できる。",
            "count": "求める値の個数。0以上。",
            "mod": "係数を計算する素数の法。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さcountの列。result[i]はf(initial*ratio^i)をmodで割った余り。count=0なら[]。空の係数列は零多項式として扱う。",
    },
    ("polynomial/GeometricMultipointEvaluation.py", None, "interpolate_geometric"): {
        "description": "等比数列上の値から、次数len(values)未満の多項式の係数を復元する。",
        "argumentDescriptions": {
            "values": "values[i]=f(initial*ratio^i)となる値の列。係数列ではない。",
            "initial": "最初の評価点。2点以上なら0以外。",
            "ratio": "評価点の公比。すべての評価点がmod上で異なる必要がある。ratio=0は2点まで。",
            "mod": "係数を計算する素数の法。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さlen(values)の昇べき順係数列。result[j]がx^jの係数。末尾の0も保持し、空入力なら[]。評価点が重複するとValueError。",
    },
    ("polynomial/PolynomialPrefixSum.py", None, "polynomial_prefix_sum"): {
        "description": "整数点上の多項式fの累積和を、別の多項式gの係数として求める。",
        "argumentDescriptions": {
            "polynomial": "fの定数項から順の係数列。",
            "mod": "係数を計算する素数の法。fの次数+1より大きい必要がある。",
            "inclusive": "Falseなら0以上n未満、Trueなら0以上n以下のfの値を足す。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "gの定数項から順の係数列。g(n)=sum(f(i), 0<=i<n)。inclusive=Trueではi=nも含める。非零入力なら長さdeg(f)+2、零多項式なら[]。",
    },
    ("algebra/PowerTable.py", None, "power_table"): {
        "description": "整数0からlimitまでを同じ指数で累乗する。正の法では素数の冪を合成数にも使い回す。",
        "argumentDescriptions": {
            "limit": "含める上限。0以上の整数。",
            "exponent": "すべての要素に共通の非負整数の指数。",
            "mod": "正の整数の法。合成数や1も指定できる。Noneなら剰余を取らず整数で返す。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "長さlimit+1の列。result[i]=i**exponent。mod指定時は各要素をその法で割った余りにする。0**0は1とする。",
    },
    ("polynomial/PolynomialExponentialSum.py", None, "sum_polynomial_exponential"): {
        "description": "多項式fの連続した標本値から、公比ratioの重みを付けた有限和を求める。",
        "argumentDescriptions": {
            "values": "f(0), f(1), ..., f(d)の列。次数d以下のfを指定する。空列は不可。",
            "ratio": "各項に掛ける重みの公比。0・1も指定できる。",
            "count": "足す項数。0以下では0を返す。",
            "mod": "素数の法。len(values)より大きい必要がある。",
        },
        "returnFormat": "int",
        "returnDescription": "sum(ratio^i*f(i), 0<=i<count)をmodで割った余り。ratio=1なら通常の総和、ratio=0かつcount>0ならf(0)。",
    },
    ("polynomial/PolynomialExponentialSum.py", None, "limit_sum_polynomial_exponential"): {
        "description": "多項式fに等比重みを付けた無限和を、有理関数として評価する。",
        "argumentDescriptions": {
            "values": "f(0), f(1), ..., f(d)の列。次数d以下のfを指定する。空列は不可。",
            "ratio": "重みの公比。mod上で1となる値は指定できない。",
            "mod": "素数の法。len(values)より大きい必要がある。",
        },
        "returnFormat": "int",
        "returnDescription": "sum(f(i)*z^i, i>=0)を有理関数に直し、z=ratioで評価したmod上の値。数値的な収束判定や有限回の打切り和ではない。ratio=0ならf(0)。",
    },
    ("polynomial/MultipointEvaluation.py", None, "polynomial_interpolation"): {
        "description": "異なる評価点points[i]と値values[i]から、次数len(points)未満の多項式を復元する。",
        "argumentDescriptions": {"points": "mod上で互いに異なる評価点の列。", "values": "pointsと同じ長さで、values[i]=f(points[i])となる列。", "mod": "係数を計算する素数の法。"},
        "returnFormat": "list[int]", "returnDescription": "長さlen(points)の昇べき順係数列。末尾の0も保持する。空入力なら[]。",
    },
    ("polynomial/MultipointEvaluation.py", None, "interpolate_consecutive"): {
        "description": "f(0), ..., f(N-1)から、次数N未満の多項式fの値を1点で求める。",
        "argumentDescriptions": {"values": "f(0), ..., f(N-1)の標本値。1<=N<=mod。", "point": "値を求める整数点。負数やmod以上の値も指定できる。", "mod": "係数を計算する素数の法。"},
        "returnFormat": "int", "returnDescription": "f(point)をmodで割った余り。係数列ではなく1点での値を返す。",
    },
    ("polynomial/MultipointEvaluation.py", None, "sample_point_shift"): {
        "description": "f(0), ..., f(N-1)から、f(point), ..., f(point+count-1)へ連続した評価点をずらす。",
        "argumentDescriptions": {"values": "次数N未満のfの標本値f(0), ..., f(N-1)。1<=N<=mod。", "point": "出力の最初の評価点。負数やmod以上の値も指定できる。", "count": "出力する値の個数。0以上。Noneならlen(values)。", "mod": "係数を計算する素数の法。"},
        "returnFormat": "list[int]", "returnDescription": "長さcountの列。result[i]=f(point+i) mod mod。評価点がmodをまたいでも使える。係数をずらすTaylor shiftとは入力形式が異なる。",
    },
})
API_DETAILS_BY_SYMBOL[("polynomial/MultipointEvaluation.py", None, "multipoint_evaluation")]["argumentDescriptions"] = {
    "polynomial": "fの昇べき順係数列。", "points": "評価点の列。重複してもよい。", "mod": "係数を計算する素数の法。",
}
CLASS_DETAILS_BY_SYMBOL[("polynomial/MultipointEvaluation.py", "ProductTree")] = {
    "description": "評価点を固定し、複数の多項式の多点評価や、異なる値の列からの補間に積木を使い回す。",
    "constructorCreates": "pointsを保持する。evaluate(f)で各点の値、interpolate(values)で係数を取得できる。polynomialは各(x-points[i])の積の係数列。",
    "argumentDescriptions": {"points": "固定する評価点の列。補間を使う場合はmod上で互いに異なること。", "mod": "係数を計算する素数の法。"},
}
API_DETAILS_BY_SYMBOL.update({
    ("polynomial/MultipointEvaluation.py", "ProductTree", "evaluate"): {
        "description": "登録したすべての評価点で多項式fの値を求める。",
        "argumentDescriptions": {"polynomial": "fの昇べき順係数列。", "direct_threshold": "積木の下部で直接代入へ切り替える点数の上限。1以上。通常は省略してよい。"},
        "returnFormat": "list[int]", "returnDescription": "登録したpointsと同じ長さ・順番の列。result[i]=f(points[i]) mod mod。",
    },
    ("polynomial/MultipointEvaluation.py", "ProductTree", "interpolate"): {
        "description": "登録した評価点での値から、次数len(points)未満の多項式を復元する。",
        "argumentDescriptions": {"values": "登録したpointsと同じ長さの列。values[i]=f(points[i])。"},
        "returnFormat": "list[int]", "returnDescription": "長さlen(points)の昇べき順係数列。末尾の0も保持する。空の積木なら[]。",
    },
    ("polynomial/MultipointEvaluation.py", "ProductTree", "polynomial"): {
        "description": "各評価点を根に持つモニック多項式を返す。",
        "returnFormat": "list[int]", "returnDescription": "prod(x-points[i])の昇べき順係数列のコピー。長さlen(points)+1。空の積木なら[1]。",
    },
})
COMPLEXITY_BY_MODULE["polynomial/GeometricMultipointEvaluation.py"] = {
    "multipoint_evaluation_geometric": "O(M(N+C) + log mod)。Nは係数数、Cはcount、M(L)は多項式積の時間。998244353ではO((N+C) log(N+C) + log mod)",
    "interpolate_geometric": "O(M(N) + log mod)。Nは標本数、M(N)は多項式積の時間。998244353ではO(N log N + log mod)",
}
COMPLEXITY_BY_MODULE["polynomial/PolynomialPrefixSum.py"] = {
    "polynomial_prefix_sum": "O(M(N) + log mod)。Nは入力長、M(N)は多項式積の時間。998244353ではO(N log N + log mod)",
}
COMPLEXITY_BY_MODULE["polynomial/PolynomialExponentialSum.py"] = {
    "limit_sum_polynomial_exponential": "O(N + log mod)。Nは標本数",
    "sum_polynomial_exponential": "O(N + log mod + log(max(1, count)))。Nは標本数",
}
COMPLEXITY_BY_MODULE["polynomial/MultipointEvaluation.py"] = {
    "multipoint_evaluation": "O(M(L) + M(N) log(N+1))。Nは評価点数、Lは入力の係数数、M(k)は多項式積の時間",
    "polynomial_interpolation": "O(M(N) log(N+1) + log mod)。Nは標本数、M(N)は多項式積の時間",
    "interpolate_consecutive": "O(N + log mod)。Nは標本数",
    "sample_point_shift": "O(M(N+C) + (1+C/mod) log mod)。Nは標本数、Cはcount、M(k)は多項式積の時間",
    "__init__": "O(M(N) log(N+1))。Nは評価点数、M(N)は多項式積の時間",
    "polynomial": "O(N)。Nは評価点数",
    "evaluate": "O(M(L) + M(N) log(N+1) + N*direct_threshold)。Nは評価点数、Lは係数数、M(k)は多項式積の時間",
    "interpolate": "O(M(N) log(N+1) + log mod)。Nは標本数、M(N)は多項式積の時間",
}

API_DETAILS_BY_SYMBOL[("linear_algebra/F2Matrix.py", "F2Matrix", "solve")] = {
    "description": "mod 2の連立方程式Ax=bの全解を、特解と零空間の基底で表す。元の行列は変更しない。",
    "argumentDescriptions": {"vector": "右辺b。長さheightの整数列（各値の下位1ビットを使う）、または第iビットが第i成分の非負整数。整数のheight以上のビットは0であること。"},
    "returnFormat": "tuple[int, list[int]] | None",
    "returnDescription": "解がなければNone。存在すれば(particular, kernel)。ベクトルは整数の第jビットが第j成分を表す。kernelが空なら解は一意。",
    "returnParts": [
        {"name": "particular", "format": "int", "description": "Ax=bを満たす解の一つ。自由変数をすべて0としたビット列。"},
        {"name": "kernel", "format": "list[int]", "description": "Ax=0の基底。長さはwidth-rank、自由変数の列番号順。任意の要素を選んでXORしparticularへ加えると、ちょうど全解を得られる。"},
    ],
}
COMPLEXITY_BY_MODULE["linear_algebra/F2Matrix.py"]["solve"] = "O((H+W)*W*(1+ceil((W+1)/w)))。H行W列、wは整数の1桁のビット数。追加メモリO((H+W)*(1+ceil((W+1)/w)))。返す基底を含む"

CLASS_DETAILS_BY_SYMBOL[("linear_algebra/XorBasis.py", "XorBasis")] = {
    "description": "登録した非負整数の部分集合XORで作れる値を、独立な基底で保持する。",
    "constructorCreates": "containsで表現可能性、minimum・maximumで極値、kth_smallest・rankで昇順の値と位置を取得できる。intersectionは2つの空間の共通部分を返す。",
    "argumentDescriptions": {"values": "非負整数のiterable。空・0・重複も可。入力の値そのものではなく、その部分集合XORで作れる集合を管理する。"},
}
MODULE_CAPABILITIES["linear_algebra/XorBasis.py"] = (
    "整数をいくつか選んでXORしたとき、指定値を作れるかを判定する。",
    "作れる値の最小・最大・k番目・昇順位置を、全列挙せずに求める。",
    "指定した値以上の最小値、未満の最大値と個数を、基底をたどって直接求める。",
    "2つの集合の両方でXORによって作れる値を、新しい基底で表す。",
)
for _method, _description, _format, _returns in (
    ("insert", "valueを選べる値として追加し、作れる値の集合を広げる。", "bool", "valueが既存の基底で作れなければTrue。作れる値や0ならFalseで、基底数は増えない。"),
    ("__len__", "独立な基底の本数を返す。", "int", "空間の次元D。作れる値の個数は2^Dで、0を含む。"),
    ("contains", "valueが登録値の部分集合XORで作れるかを判定する。", "bool", "作れればTrue。登録した値そのものに限らない。0は常にTrue。"),
    ("kth_smallest", "作れる値を昇順に並べたときのindex番目を返す。", "int", "範囲内なら対応する非負整数。indexが0以上2^D未満でなければ-1。"),
    ("minimum", "作れる各値にxorを掛けた集合の最小値を返す。", "int", "min(xor XOR x)。xは基底で作れる値を動く。空基底ならxor。"),
    ("maximum", "作れる各値にxorを掛けた集合の最大値を返す。", "int", "max(xor XOR x)。xは基底で作れる値を動く。空基底ならxor。"),
    ("xor_kth", "作れる各値にxorを掛け、昇順に並べたときのindex番目を返す。", "int", "変換後の集合でindex番目の非負整数。範囲外なら-1。"),
    ("rank", "valueが作れる値の昇順で何番目かを返す。", "int", "作れれば0以上2^D未満の位置、作れなければ-1。空間の次元ではない。"),
    ("intersection", "両方の基底で作れる値の共通部分を求める。入力は変更しない。", "XorBasis", "共通部分を表す独立したXorBasis。contains・kth_smallestなどをそのまま使える。0しか共通しなければlen(result)=0。"),
    ("tolist", "昇順の簡約基底をコピーして返す。", "list[int]", "長さDの独立な非負整数列。全組合せで作れる値の列ではない。変更しても元の基底は変わらない。"),
    ("__str__", "昇順の基底をlistの形で表示する。", "str", "tolist()と同じ基底を文字列化する。"),
    ("__repr__", "型名と昇順の基底を表示する。", "str", "XorBasis([...])の形。表示後も状態は変わらない。"),
):
    API_DETAILS_BY_SYMBOL[("linear_algebra/XorBasis.py", "XorBasis", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
    }
for _method in ("insert", "contains", "rank"):
    API_DETAILS_BY_SYMBOL[("linear_algebra/XorBasis.py", "XorBasis", _method)]["argumentDescriptions"] = {"value": "非負整数。"}
for _method in ("minimum", "maximum", "xor_kth"):
    API_DETAILS_BY_SYMBOL[("linear_algebra/XorBasis.py", "XorBasis", _method)]["argumentDescriptions"] = {"xor": "作れる各値に掛ける非負整数のXOR値。"}
API_DETAILS_BY_SYMBOL[("linear_algebra/XorBasis.py", "XorBasis", "intersection")]["argumentDescriptions"] = {"other": "共通部分を求める相手のXorBasis。"}
COMPLEXITY_BY_MODULE["linear_algebra/XorBasis.py"] = {
    "XorBasis": "O(N*D*(1+ceil(B/w)))。Nは入力数、Dは基底数、Bは整数のbit幅、wは整数の1桁のbit数",
    **{name: "O(D*(1+ceil(B/w)))。Dは基底数、Bは整数のbit幅、wは整数の1桁のbit数"
       for name in ("insert", "contains", "kth_smallest", "minimum", "maximum", "xor_kth", "rank", "count_less", "lower_bound", "predecessor")},
    "intersection": "O((D1+D2)^2*(1+ceil(B/w)))。D1,D2は各基底数、Bは整数のbit幅、wは整数の1桁のbit数",
    "__len__": "O(1)", "tolist": "O(D)。Dは基底数",
    "__str__": "O(D)と基底の整数文字列化", "__repr__": "O(D)と基底の整数文字列化",
}
API_DETAILS_BY_SYMBOL[("geometry/ConvexHull.py", None, "convex_hull")] = {
    "description": "点をすべて囲む最小の凸多角形を求める。同じ座標の点は一度だけ使う。",
    "argumentDescriptions": {
        "points": "座標の組 (x, y) をタプルで渡す。入力順は変わらない。",
        "keep_collinear": "True なら角に加えて辺の途中にある点も残す。",
    },
    "returnFormat": "list[tuple[number, number]]",
    "returnDescription": "辞書順で最小の (x, y) から反時計回りに並べた座標列。始点は末尾に重ねない。全点が一直線なら両端のみ、keep_collinear=True なら全点を辞書順で返す。空なら []、異なる点が一つならその点だけを返す。",
}
SEARCH_TERMS_BY_SYMBOL["spatial_structure/UnionRectangle.py", "union_rectangle_perimeter"] = ("矩形和の周長", "境界長", "外周")
CLASS_DETAILS_BY_SYMBOL[("spatial_structure/UnionRectangle.py", "UnionRectangle")] = {
    "description": "長方形を一枚ずつ登録して、和集合の面積や周長を求める。",
    "constructorCreates": "空の長方形列。add(left, right, bottom, top) で追加し、run() で面積、perimeter() で周長を求める。どちらも呼ぶたびに計算し直す。",
}
MODULE_CAPABILITIES["spatial_structure/UnionRectangle.py"] = (
    "軸に平行な長方形の和集合面積を求める。重なった部分は一度だけ数える。",
    "長方形どうしが接する辺を除き、穴の縁を含めた周長を求める。",
)
API_DETAILS_BY_SYMBOL[("spatial_structure/UnionRectangle.py", None, "union_rectangle_area")] = {
    "description": "長方形の和集合面積を求める。入力は変更しない。",
    "argumentDescriptions": {"rectangles": "(left, right, bottom, top)のiterable。各領域は半開長方形[left,right)×[bottom,top)。幅または高さが0以下なら無視する。"},
    "returnFormat": "int", "returnDescription": "どれか一つ以上の長方形に含まれる面積。整数座標なら厳密な整数。空入力なら0。",
}
API_DETAILS_BY_SYMBOL[("spatial_structure/UnionRectangle.py", None, "union_rectangle_perimeter")] = {
    "description": "長方形の和集合の境界の長さを求める。入力は変更しない。",
    "argumentDescriptions": {"rectangles": "(left, right, bottom, top) の列。各領域は [left, right) × [bottom, top)。幅または高さが 0 以下なら無視する。"},
    "returnFormat": "int", "returnDescription": "離れた領域の外周と穴の縁を足した長さ。内部の共有辺は数えない。有効な長方形がなければ 0。",
}
API_DETAILS_BY_SYMBOL[("spatial_structure/UnionRectangle.py", "UnionRectangle", "add")] = {
    "description": "半開長方形[left,right)×[bottom,top)を末尾へ登録する。",
    "argumentDescriptions": {"left": "x座標の下端。", "right": "x座標の上端（含まない）。", "bottom": "y座標の下端。", "top": "y座標の上端（含まない）。"},
    "returnFormat": "None", "returnDescription": "値は返さない。幅または高さが 0 以下でも登録し、面積と周長の計算では除く。",
}
for _method, _description, _format, _returns in (
    ("run", "現在までに登録した長方形の和集合面積を求める。", "int", "重なりを一度だけ数えた面積。登録内容は保持され、再実行できる。"),
    ("perimeter", "登録した長方形の和集合の周長を求める。", "int", "外周と穴の縁の長さの合計。共有辺は数えない。有効な長方形がなければ 0。登録内容は変わらない。"),
    ("tolist", "登録した長方形を入力順にコピーして返す。", "list[tuple[int, int, int, int]]", "各要素は(left, right, bottom, top)。半開長方形[left,right)×[bottom,top)を表す。変更しても登録内容は変わらない。"),
    ("__str__", "登録した長方形をlistの形で表示する。", "str", "tolist()と同じ順序・内容の文字列。"),
    ("__repr__", "型名と登録した長方形を表示する。", "str", "UnionRectangle([...])の形。"),
):
    API_DETAILS_BY_SYMBOL[("spatial_structure/UnionRectangle.py", "UnionRectangle", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
    }
COMPLEXITY_BY_MODULE["spatial_structure/UnionRectangle.py"] = {
    "union_rectangle_area": "O(N log(N+1))時間、O(N)メモリ。Nは入力長方形数",
    "union_rectangle_perimeter": "O(N log(N+1)) 時間、O(N) メモリ。N は入力長方形数",
    "UnionRectangle": "O(1)", "add": "償却O(1)",
    "run": "O(N log(N+1))時間、O(N)追加メモリ。Nは登録長方形数",
    "perimeter": "O(N log(N+1)) 時間、O(N) 追加メモリ。N は登録長方形数",
    "tolist": "O(N)。Nは登録長方形数",
    "__str__": "O(N)と座標の文字列化", "__repr__": "O(N)と座標の文字列化",
}

MODULE_CAPABILITIES["segment_tree/RangeAssignSegTree.py"] = (
    "半開区間を同じ値で上書きし、現在の区間和・最小値・関数合成などを求める。",
    "結合的なopに対応し、非可換でも左から右の順序を保つ。",
)
SEARCH_TERMS_BY_MODULE["segment_tree/RangeAssignSegTree.py"] = (
    "区間代入", "区間上書き", "range assign", "range set", "区間関数合成",
)
CLASS_DETAILS_BY_SYMBOL[("segment_tree/RangeAssignSegTree.py", "RangeAssignSegTree")] = {
    "description": "区間を同じ値で上書きしながら、指定区間のモノイド積を求める。",
    "constructorCreates": "valuesを保持する区間代入セグ木。assignで区間上書き、setで一点上書き、prodで左から右の区間積を取得できる。",
    "argumentDescriptions": {
        "op": "左側と右側の集計値をこの順にまとめる結合的な二項演算。引数そのものを変更しないこと。",
        "identity": "opの左右両方の単位元。空区間の積にも使う。",
        "values": "初期値の列。非負整数NならidentityがN個ある列として構築する。",
    },
}
for _method, _description, _format, _returns in (
    ("assign", "半開区間[left, right)の各要素をvalueで上書きする。", "None", "指定区間の要素がすべてvalueになる。空区間なら変更しない。"),
    ("set", "indexの一要素をvalueで上書きする。", "None", "指定した要素だけをvalueへ置き換える。"),
    ("add", "indexの現在値をop(value, current)へ置き換える。", "None", "valueを先、現在値を後にopへ渡した結果で、一要素を更新する。数値加算とは限らない。"),
    ("get", "indexの現在の要素を返す。", "object", "区間上書きと一点更新を反映した、指定indexの値。"),
    ("prod", "半開区間[left, right)を左から右の順にopでまとめる。", "object", "区間内の値のモノイド積。空区間ではidentity。要素のlistではなく集計値を一つ返す。"),
    ("all_prod", "配列全体の現在の積を返す。", "object", "prod(0, len(tree))と同じ集計値。空の木ではidentity。"),
    ("tolist", "現在の要素をindex順のlistへコピーする。", "list[object]", "長さN。result[i]はget(i)と同じ値。遅延中の上書きも反映する。浅いコピーなので要素そのものは共有する。"),
    ("__len__", "保持している配列の長さを返す。", "int", "constructorで決まる要素数N。"),
    ("__str__", "現在の要素をlistの形で表示する。", "str", "tolist()を文字列にしたもの。論理的な要素は変更しない。"),
    ("__repr__", "型名と現在の要素列を表示する。", "str", "RangeAssignSegTree([...])の形。"),
):
    API_DETAILS_BY_SYMBOL[("segment_tree/RangeAssignSegTree.py", "RangeAssignSegTree", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
    }
for _method in ("assign", "prod"):
    API_DETAILS_BY_SYMBOL[("segment_tree/RangeAssignSegTree.py", "RangeAssignSegTree", _method)]["argumentDescriptions"] = {
        "left": "含む左端。0 <= left <= right <= N。",
        "right": "含まない右端。",
    }
for _method in ("assign", "set", "add"):
    API_DETAILS_BY_SYMBOL[("segment_tree/RangeAssignSegTree.py", "RangeAssignSegTree", _method)].setdefault("argumentDescriptions", {})["value"] = "代入またはopへ渡す値。Noneも通常の値として使える。"
COMPLEXITY_BY_MODULE["segment_tree/RangeAssignSegTree.py"] = {
    "RangeAssignSegTree": "O(N*T)時間、O(N)個の値と参照。Tはop一回の時間",
    **{name: "O(T log(N+1))。Tはop一回の時間" for name in ("assign", "set", "add", "prod")},
    "get": "O(log(N+1))。opの呼び出しはない",
    "all_prod": "O(1)", "__len__": "O(1)",
    "tolist": "O(N)時間・追加メモリ。opの呼び出しはない",
    "__str__": "O(N)と各要素の文字列化", "__repr__": "O(N)と各要素の文字列化",
}

MODULE_CAPABILITIES["sequence_structure/Deque.py"] = (
    "両端へ追加・削除しながら、途中の要素を添字で取得・変更する。",
    "追加・削除は償却O(1)、添字アクセスはO(1)。負のindexも使える。",
)
SEARCH_TERMS_BY_MODULE["sequence_structure/Deque.py"] = ("両端キュー", "ランダムアクセス")
CLASS_DETAILS_BY_SYMBOL[("sequence_structure/Deque.py", "Deque")] = {
    "description": "両端の追加・削除と任意位置の取得・変更を扱う可変長の列。",
    "constructorCreates": "valuesと同じ順序の列。append・appendleftで追加、pop・popleftで削除、queue[index]で取得・変更できる。",
    "argumentDescriptions": {"values": "初期列のiterable。省略時は空。列はコピーするが要素objectは共有する。"},
}
for _method, _description, _format, _returns in (
    ("append", "右端へvalueを追加する。", "None", "列の末尾がvalueになり、長さが1増える。"),
    ("appendleft", "左端へvalueを追加する。", "None", "列の先頭がvalueになり、既存要素のindexが1ずつ増える。"),
    ("pop", "右端の一要素を削除して返す。", "object", "削除前のqueue[-1]。空ならIndexError。"),
    ("popleft", "左端の一要素を削除して返す。", "object", "削除前のqueue[0]。空ならIndexError。"),
    ("__getitem__", "indexの要素を返す。", "object", "左からindex番目の現在値。負のindexは末尾から数える。範囲外はIndexError。"),
    ("__setitem__", "indexの要素をvalueへ置き換える。", "None", "長さを変えずに一要素を変更する。負のindexは末尾から数える。範囲外はIndexError。"),
    ("__len__", "現在の要素数を返す。", "int", "空なら0。両端の追加・削除を反映した列の長さ。"),
    ("tolist", "現在の列をlistへコピーする。", "list[object]", "左端から右端の順。result[i]はqueue[i]と同じ値。浅いコピーで、要素objectは共有する。"),
    ("__str__", "現在の列をlistの形で表示する。", "str", "tolist()と同じ順序の文字列。列は変更しない。"),
    ("__repr__", "型名と現在の列を表示する。", "str", "Deque([...])の形。列は変更しない。"),
):
    API_DETAILS_BY_SYMBOL[("sequence_structure/Deque.py", "Deque", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
    }
for _method in ("__getitem__", "__setitem__"):
    API_DETAILS_BY_SYMBOL[("sequence_structure/Deque.py", "Deque", _method)]["argumentDescriptions"] = {
        "index": "-len(queue)以上len(queue)未満の整数。sliceは不可。",
    }
COMPLEXITY_BY_MODULE["sequence_structure/Deque.py"] = {
    "Deque": "O(N)時間・メモリ。Nは初期列の長さ",
    **{name: "償却O(1)、一回の最悪O(N)。Nは現在の要素数" for name in ("append", "appendleft", "pop", "popleft")},
    "__getitem__": "O(1)", "__setitem__": "O(1)", "__len__": "O(1)",
    "tolist": "O(N)時間・追加メモリ。Nは現在の要素数",
    "__str__": "O(N)と要素の文字列化", "__repr__": "O(N)と要素の文字列化",
}
MODULE_CAPABILITIES["tree/ZeroOneTree.py"] = (
    "親を子より先に並べる制約の下で、0/1ラベル列や0列・1列の塊の転倒数を最小化する。",
    "最小値だけでなく、その値を達成する頂点の並び順も復元できる。",
)
for _name, _description, _arguments in (
    ("min_inversions", "0/1ラベルを持つ木を親優先で並べ、1が0より前に現れる組の個数を最小化する。", {"labels": "長さNの0/1列。labels[v]は頂点vのラベル。"}),
    ("min_block_inversions", "各頂点の0列・1列を一つの塊として親優先で並べ、転倒数を最小化する。", {
        "zero_count": "長さNの非負整数列。頂点vの塊の先頭にある0の個数。",
        "one_count": "長さNの非負整数列。頂点vの塊で0列の後ろにある1の個数。両方0の塊も可。",
    }),
):
    API_DETAILS_BY_SYMBOL[("tree/ZeroOneTree.py", None, _name)] = {
        "description": _description,
        "argumentDescriptions": {
            "parent": "長さNの親配列。rootへつながる一つの根付き木。root自身の要素は無視する。入力は変更しない。",
            "root": "根の頂点番号。Nは1以上。",
            "return_order": "Trueなら最小値と最適順序のtuple、Falseなら最小値の整数だけを返す。",
            **_arguments,
        },
        "returnFormat": "int | tuple[int, list[int]]",
        "returnDescription": "通常は最小転倒数。return_order=Trueでは(cost, order)で返す。最適順序が複数あるときは一つを選び、辞書順最小は保証しない。",
        "returnParts": [
            {"name": "cost", "format": "int", "description": "親優先の全順序の中での最小転倒数。任意精度の非負整数。"},
            {"name": "order", "format": "list[int]", "description": "長さNの頂点の順列。order[i]がi番目の頂点で、親は子より前にある。return_order=Trueの場合のみ返す。"},
        ],
    }
COMPLEXITY_BY_MODULE["tree/ZeroOneTree.py"] = {
    name: "O(N log(N+1)*T)時間、O(N)追加メモリ。Tは整数の積・比較の時間。通常の固定幅整数ならT=O(1)"
    for name in ("min_inversions", "min_block_inversions")
}

MODULE_CAPABILITIES.update({
    "graph_enumeration/CountC4PerEdge.py": ("各辺を含む4頂点の閉路を数える。平行な辺は別々の選択肢として扱う。", "重み付きでは、その辺以外の3辺の重みの積を足し合わせる。"),
    "graph_spanning/MinimumSteinerTree.py": ("指定頂点をすべて結ぶ最小費用の辺集合を復元する。指定外の頂点を経由してよい。", "指定頂点の各部分集合と終点ごとの最小費用表も求められる。"),
    "graph_enumeration/ChromaticNumber.py": ("隣り合う頂点が異なる色になる最小色数を求める。", "最小色数で塗り分けた各頂点の色番号を返す。"),
    "segment_tree/RangeLinearAddRangeMin.py": ("区間に等差数列を加える。傾きは負でもよい。", "区間の最小値と、それを取る最も左の添字を求める。"),
    "graph_enumeration/EnumerateCliques.py": ("三角形なら、三つの頂点、三つの辺、三角形自身を一度ずつ取り出す。", "コールバックを渡すと全件を保存せず、頂点を一つ加える前の計算結果を使い回せる。"),
    "graph_enumeration/MaximumIndependentSet.py": ("互いに隣接しない頂点集合のうち、要素数または重みの合計が最大のものを求める。",),
    "graph_enumeration/GraphProperties.py": ("chordal graphか判定し、成立時は頂点の除去順、不成立時は長さ4以上の誘導閉路を返す。", "別のfunctionとして、二部多重グラフの辺彩色も含む。"),
})
API_DETAILS_BY_SYMBOL[("graph_enumeration/CountC4PerEdge.py", None, "count_c4_per_edge")] = {
    "description": "入力の各辺について、その辺を含む4頂点の閉路を数える。対角線の有無は問わない。",
    "argumentDescriptions": {"n": "頂点数。", "edges": "(u, v)のlist。無向辺を各1回書く。多重辺は可、自己辺は不可。入力の並び順が辺番号になる。", "weight": "edgesと同じ長さの重み列。省略時はすべて1。負数や0も可。"},
    "returnFormat": "list[int]",
    "returnDescription": "長さlen(edges)の列。result[i]は辺iを固定し、残る3辺の重みの積を、その辺iを含む全4-cycleについて合計した値。辺i自身の重みは掛けない。平行辺でも元の各辺に一つずつ結果を返す。",
}
COMPLEXITY_BY_MODULE["graph_enumeration/CountC4PerEdge.py"] = {
    "count_c4_per_edge": "O(N log(N+1) + (M + U sqrt(U))*T)時間、O(N+M)メモリ。Uは平行辺をまとめた辺数、Tは重みの積・加算の時間。hash処理は期待時間",
}
for _name in ("minimum_steiner_tree", "steiner_tree_dp"):
    API_DETAILS_BY_SYMBOL[("graph_spanning/MinimumSteinerTree.py", None, _name)] = {
        "description": "指定頂点をすべて結ぶ最小費用と辺集合を求める。" if _name == "minimum_steiner_tree" else "指定頂点の部分集合と終点ごとに、すべてを結ぶ最小費用の表を作る。",
        "argumentDescriptions": {"n": "頂点数。", "edges": "(u, v, cost)の辺列。無向、多重辺可。costは非負整数。", "terminals": "必ず結ぶ頂点の列。重複を除いた最初の出現順を使う。指定外の頂点も経由できる。"},
        "returnFormat": "tuple[int | float, list[int]]" if _name == "minimum_steiner_tree" else "list[list[int | float]]",
        "returnDescription": "(cost, edge_ids)。解が複数なら一つを返す。指定頂点が0個・1個なら(0, [])。" if _name == "minimum_steiner_tree" else "2^K行・N列の表。table[mask][v]はmaskが表す指定頂点と頂点vをすべて結ぶ最小費用。maskのbit iは重複除去後のterminals[i]。不可能な状態とmask=0の行はfloat('inf')。",
    }
API_DETAILS_BY_SYMBOL[("graph_spanning/MinimumSteinerTree.py", None, "minimum_steiner_tree")]["returnParts"] = [
    {"name": "cost", "format": "int | float", "description": "選んだ辺の費用の合計。指定頂点を結べなければfloat('inf')。"},
    {"name": "edge_ids", "format": "list[int]", "description": "使用する元のedgesの添字。重複なし、順序は保証しない。結べなければ空list。"},
]
COMPLEXITY_BY_MODULE["graph_spanning/MinimumSteinerTree.py"] = {
    "minimum_steiner_tree": "O(3^(K-1) N + 2^(K-1) (N+M) log(N+M+1))時間、O(2^(K-1) N + M)メモリ。K>=2は重複除去後の指定頂点数。整数演算をO(1)とする",
    "steiner_tree_dp": "O(3^K N + 2^K (N+M) log(N+M+1))時間、O(2^K N + M)メモリ。Kは重複除去後の指定頂点数。整数演算をO(1)とする",
}
_color_graph = "単純無向グラフの隣接リスト。各辺は両端のリストに入れる。重複は無視する。"
for _name in ("chromatic_number", "chromatic_number_from_edges"):
    API_DETAILS_BY_SYMBOL[("graph_enumeration/ChromaticNumber.py", None, _name)] = {
        "description": "隣り合う頂点を異なる色で塗るのに必要な最小色数を求める。",
        "argumentDescriptions": {
            "exact": "True なら常に厳密。False では 9～22 頂点で部分集合 DP に切り替わった場合だけ、二つの法での剰余を使うため、色数を過大評価する可能性がある。",
            **({"graph": _color_graph} if _name == "chromatic_number" else {"n": "孤立点を含む頂点数。", "edges": "無向辺 (u, v) の列。各辺は一度だけでよい。"}),
        },
        "returnFormat": "int",
        "returnDescription": "必要な色数。頂点がなければ 0、頂点があって辺がなければ 1。",
    }
API_DETAILS_BY_SYMBOL[("graph_enumeration/ChromaticNumber.py", None, "minimum_vertex_coloring")] = {
    "description": "最小色数での塗り分けを一つ求める。色数も必要なら len(set(color)) で得られる。",
    "argumentDescriptions": {"graph": _color_graph},
    "returnFormat": "list[int]",
    "returnDescription": "長さ N のリスト。`color[v]` は頂点 v の色番号。彩色数を k とすると 0 から k-1 までをすべて使う。頂点がなければ `[]`。",
}
SEARCH_TERMS_BY_SYMBOL["graph_enumeration/ChromaticNumber.py", "minimum_vertex_coloring"] = ("頂点彩色", "塗り分け", "彩色の復元", "DSATUR")
SEARCH_TERMS_BY_SYMBOL["segment_tree/RangeLinearAddRangeMin.py", "argmin"] = ("最小値の位置", "最左最小値")
_color_cost = "O(M + N² + NS) 回のビット集合演算。N は頂点数、M は辺数、S は探索で試した部分彩色の総数（最悪指数的）"
COMPLEXITY_BY_MODULE["graph_enumeration/ChromaticNumber.py"] = {
    "chromatic_number": _color_cost + "。DP 使用時は別途 O(N 2^N) 回の整数演算",
    "chromatic_number_from_edges": _color_cost + "。DP 使用時は別途 O(N 2^N) 回の整数演算",
    "minimum_vertex_coloring": _color_cost,
}
API_DETAILS_BY_SYMBOL[("graph_enumeration/EnumerateCliques.py", None, "enumerate_cliques")] = {
    "description": "孤立点を含む1頂点の集合から、互いに隣接する頂点の組をすべて列挙する。長さが2以上の各リストから末尾を除くと、直近に列挙した一つ短いリストと一致する。",
    "argumentDescriptions": {
        "graph": "無向グラフの隣接リスト。自己ループは無視し、多重辺は1本として扱う。",
        "callback": "`callback(vertices)` に昇順の頂点リストを一つずつ渡す。リストは保存・変更してよい。戻り値は使わない。",
        "include_empty": "`True` なら最初に空集合 `[]` も列挙する。",
    },
    "returnFormat": "list[list[int]] | int",
    "returnDescription": "`callback` 省略時は各クリークの頂点番号を昇順に並べたリストの一覧。指定時はその呼び出し回数。",
}
COMPLEXITY_BY_MODULE["graph_enumeration/EnumerateCliques.py"] = {
    "enumerate_cliques": "63頂点以下は O(N+M+S)、それ以外は期待 O(N+M+CD)。C は列挙数、S は列挙した頂点数の合計、D は自分より番号の大きい隣接先の最大数。callback の処理時間は別。作業領域 O(N+M)、一覧の保存に O(S+1)",
}
for _name, _description, _format, _returns in (
    ("maximum_independent_set", "互いに隣接しない頂点を最大個数選ぶ。", "list[int]", "選んだ頂点番号を昇順で返す。解が複数なら一つを選ぶ。空グラフでは空list。"),
    ("maximum_independent_set_mask", "最大独立集合の要素数とbit集合を求める。", "tuple[int, int]", "(size, mask)。sizeは最大要素数、maskのbit vが1なら頂点vを選ぶ。"),
    ("maximum_weight_independent_set", "互いに隣接しない頂点を、重みの合計が最大になるよう選ぶ。", "tuple[int, int]", "(value, mask)。valueは選んだ頂点の重みの合計、maskのbit vが1なら頂点vを選ぶ。空集合も可なのでvalueは0以上。"),
):
    API_DETAILS_BY_SYMBOL[("graph_enumeration/MaximumIndependentSet.py", None, _name)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": {"graph": "単純無向グラフの隣接list。", **({"weight": "長さNの頂点重み列。weight[v]が頂点vの整数重み。負数や0も可。"} if _name == "maximum_weight_independent_set" else {})},
    }
COMPLEXITY_BY_MODULE["graph_enumeration/MaximumIndependentSet.py"] = {
    name: "最悪O(N 2^N B)時間。BはN bit整数演算の時間。枝刈りで短くなるが、指数時間の保証は変わらない"
    for name in ("maximum_independent_set", "maximum_independent_set_mask", "maximum_weight_independent_set")
}
CLASS_DETAILS_BY_SYMBOL[("graph_enumeration/GraphProperties.py", "ChordalGraphRecognizer")] = {
    "description": "長さ4以上の誘導閉路を持たないか調べ、判定の証拠も取り出す。",
    "constructorCreates": "無向グラフをコピーした判定器。is_chordalで判定し、成立時はperfect_elimination_order、不成立時はinduced_cycleで証拠を取得できる。",
    "argumentDescriptions": {"graph": "対称な無向隣接list。重複した隣接先と自己辺は取り除く。元のlistは変更しない。"},
}
for _name, _description, _format, _returns in (
    ("mcs_order", "すでに選ばれた隣接頂点が最も多い頂点から順に選ぶ。", "list[int]", "選択順の頂点番号を並べた長さNの順列。同点の選び方は保証しない。返るlistはコピー。"),
    ("is_chordal", "長さ4以上の誘導閉路が存在しないか判定する。", "bool", "chordal graphならTrue。Falseならinduced_cycleで反例の閉路を取得できる。"),
    ("perfect_elimination_order", "各頂点の後ろに残る隣接頂点がクリークになる除去順を返す。", "list[int]", "成立時は長さNの頂点順列。不成立時は空list。返るlistはコピー。"),
    ("induced_cycle", "chordalでない理由となる、対角線のない閉路を一つ返す。", "list[int]", "閉路に沿った相異なる頂点番号のlist。末尾から先頭にも辺があり、先頭を末尾へ重ねない。長さは4以上。chordalなら空list。"),
):
    API_DETAILS_BY_SYMBOL[("graph_enumeration/GraphProperties.py", "ChordalGraphRecognizer", _name)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
    }
COMPLEXITY_BY_MODULE["graph_enumeration/GraphProperties.py"].update({
    "ChordalGraphRecognizer": "期待O(N+M)時間・メモリ。グラフのコピーと重複除去のみで判定は遅延実行",
    "mcs_order": "初回O(N+M)、再呼出しO(N)。返すlistのコピーを含む",
    "is_chordal": "初回O(N+M)、判定済みならO(1)",
    "perfect_elimination_order": "未判定ならO(N+M)、判定済みならO(N)。返すlistのコピーを含む",
    "induced_cycle": "初回O(N+M)、計算済みならO(L)。Lは返す閉路長",
    "bipartite_edge_coloring": "O(V + E√V log(Δ + 1))時間、追加メモリ O(V + E)。Vは左右の頂点数の合計、Eは入力辺数、Δは最大次数",
})
API_DETAILS_BY_SYMBOL[("graph_enumeration/GraphProperties.py", None, "bipartite_edge_coloring")] = {
    "description": "同じ頂点に接する辺が異色になるよう、二部多重グラフの辺を最小色数で塗る。",
    "argumentDescriptions": {"edges": "(left, right)の辺列。多重辺可。左右の頂点番号は別々に数える。"},
    "returnFormat": "tuple[int, list[int]]",
    "returnDescription": "(count, colors)。countは最大次数に等しい最小色数、colors[i]は入力辺iの色番号で0以上count未満。辺がなければ(0, [])。",
}
for _name, _first, _meaning in (
    ("maximum_independent_set_mask", "size", "選んだ頂点の個数。全独立集合の中で最大。"),
    ("maximum_weight_independent_set", "value", "選んだ頂点の重みの合計。全独立集合の中で最大で、空集合も許す。"),
):
    API_DETAILS_BY_SYMBOL[("graph_enumeration/MaximumIndependentSet.py", None, _name)]["returnParts"] = [
        {"name": _first, "format": "int", "description": _meaning},
        {"name": "mask", "format": "int", "description": "選んだ頂点のbit集合。mask >> v & 1が1なら頂点vを選ぶ。"},
    ]
SEARCH_TERMS_BY_MODULE.update({
    "graph_enumeration/CountC4PerEdge.py": ("4-cycle", "四角形", "長さ4の閉路"),
    "graph_spanning/MinimumSteinerTree.py": ("シュタイナー木", "指定頂点を結ぶ"),
    "graph_enumeration/GraphProperties.py": ("弦グラフ", "誘導閉路", "完全除去順序"),
})

MODULE_CAPABILITIES.update({
    "graph_connectivity/TreeDecompositionWidth2.py": ("木幅2以下かを判定し、最大3頂点の集合と、その集合をつなぐ木の親配列を返す。", "非連結グラフや孤立頂点も、一つの木分解にまとめる。"),
    "graph_connectivity/STNumbering.py": ("始点を最初、終点を最後にし、各内部頂点が前後の両方に隣接先を持つ順位を付ける。", "順位の小さい側から辺を向けると、各頂点を含む始点から終点へのパスが存在する。"),
    "graph_spanning/MinimumSpanningTree.py": ("重み付き無向グラフの最小全域木・最小全域森を、元の辺番号付きで求める。", "平面上の点のマンハッタンMSTを、全点対の辺を作らずに求める。", "最小全域木と辺集合が異なる木も復元できる。"),
})
SEARCH_TERMS_BY_MODULE.update({
    "graph_connectivity/TreeDecompositionWidth2.py": ("木分解", "木幅2", "部分2木"),
    "graph_connectivity/STNumbering.py": ("双極向き付け", "bipolar orientation", "st順序"),
})
API_DETAILS_BY_SYMBOL[("graph_connectivity/TreeDecompositionWidth2.py", None, "tree_decomposition_width2")] = {
    "description": "各辺の両端を同じ集合に含め、同じ頂点を含む集合が木の上で連結になる、幅2以下の木分解を作る。",
    "argumentDescriptions": {"n": "非負の頂点数。", "edges": "無向辺(u, v)のiterable。平行辺を一本にまとめ、自己辺は無視する。入力は変更しない。"},
    "returnFormat": "tuple[list[list[int]], list[int]] | None",
    "returnDescription": "成立時は(bags, parent)。両方長さN。不可能ならNone。N=0なら([], [])。",
    "returnParts": [
        {"name": "bags", "format": "list[list[int]]", "description": "bags[i]は分解側の頂点iが持つ、元の頂点番号のlist。各集合の大きさは1〜3。孤立頂点も含む。"},
        {"name": "parent", "format": "list[int]", "description": "parent[i]は分解側の親番号。根N-1は-1、それ以外はiより大きい番号。非連結な入力でも一つの木になる。"},
    ],
}
API_DETAILS_BY_SYMBOL[("graph_connectivity/STNumbering.py", None, "st_numbering")] = {
    "description": "sourceからtargetへの有向パスが各頂点を通るように、無向辺を順位の小さい側から向けるための順位列を求める。",
    "argumentDescriptions": {"graph": "対称な無向隣接list、またはdirected=FalseのCSRGraph。多重辺・自己辺は可。入力は変更しない。", "source": "順位を0にする頂点。", "target": "順位をN-1にする頂点。"},
    "returnFormat": "list[int] | None",
    "returnDescription": "rank[v]が頂点vの順位となる長さNの順列。内部頂点には必ず順位の小さい隣接先と大きい隣接先がある。成立しなければNone。N=1は[0]、N>=2かつsource=targetはNone。",
}
COMPLEXITY_BY_MODULE.update({
    "graph_connectivity/TreeDecompositionWidth2.py": {"tree_decomposition_width2": "期待O(N+M)時間・O(N+M)メモリ。hash処理を期待O(1)とする"},
    "graph_connectivity/STNumbering.py": {"st_numbering": "O(N+M)時間・O(N+M)追加メモリ。CSRGraph入力ではO(N)追加メモリ"},
    "shortest_path/KShortestWalks.py": {"k_shortest_walks": "O((N+M) log(N+M+2) + K log(K+1))時間、O(N+M+N log(M+2)+K)メモリ。整数演算・比較をO(1)とする"},
})
for _name, _description, _format, _returns in (
    ("minimum_spanning_forest", "各連結成分を最小費用でつなぐ辺集合と、連結成分数を求める。", "tuple[number, list[int], int]", "(cost, edge_ids, components)。空グラフは(0, [], 0)。"),
    ("minimum_spanning_tree", "全頂点を最小費用でつなぐ辺集合を求める。", "tuple[number, list[int]] | None", "連結なら(cost, edge_ids)、非連結ならNone。空グラフは(0, [])。"),
    ("kruskal", "最小全域森の辺重みの合計だけを求める。", "number", "各連結成分を最小費用でつないだ辺重みの合計。非連結でも値を返し、空グラフは0。"),
):
    _details = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": {"n": "非負の頂点数。", "edges": "無向辺(u, v, weight)のiterable。並び順が辺番号。負の重み・多重辺は可。自己辺は選ばない。入力は変更しない。"},
    }
    if _name != "kruskal":
        _details["returnParts"] = [
            {"name": "cost", "format": "number", "description": "選択した辺の重みの合計。"},
            {"name": "edge_ids", "format": "list[int]", "description": "選択した元のedgesの添字。順序は保証しない。"},
        ]
        if _name == "minimum_spanning_forest":
            _details["returnParts"].append({"name": "components", "format": "int", "description": "連結成分の個数。選択した辺数はN-components。"})
    API_DETAILS_BY_SYMBOL[("graph_spanning/MinimumSpanningTree.py", None, _name)] = _details
    COMPLEXITY_BY_MODULE["graph_spanning/MinimumSpanningTree.py"][_name] = "O(N+M log(M+1))時間、O(N+M)メモリ"
API_DETAILS_BY_SYMBOL[("graph_spanning/MinimumSpanningTree.py", None, "manhattan_mst")] = {
    "description": "平面上の全点を、マンハッタン距離の合計が最小になるようにつなぐ。",
    "argumentDescriptions": {"points": "(x, y)の座標列。同一座標の点も別頂点として扱う。入力は変更しない。"},
    "returnFormat": "tuple[number, list[tuple[int, int]]]",
    "returnDescription": "(cost, pairs)。N>=1では辺数N-1。N=0または1では(0, [])。",
    "returnParts": [
        {"name": "cost", "format": "number", "description": "選択した辺のマンハッタン距離の合計。"},
        {"name": "pairs", "format": "list[tuple[int, int]]", "description": "選んだ辺(u, v)のlist。uとvはpointsの添字。辺の向き・順序・同点の選び方は保証しない。"},
    ],
}
COMPLEXITY_BY_MODULE["graph_spanning/MinimumSpanningTree.py"].update({
    "manhattan_mst": "O(N log(N+1))時間・O(N)メモリ。hash処理は期待時間、座標の演算・比較をO(1)とする",
    "second_spanning_tree": "O(M log(M+1)+(N+M) log(N+1))時間・O(N log(N+1)+M)メモリ",
})

for _owner, _purpose, _creates in (
    ("CompressedFenwick2D", "登録点への加算と半開長方形内の重み和を求める。", "登録点の値がすべて0の構造。addで一点へ加算し、sumで長方形内の合計を取得する。"),
    ("RectangleAddPointGet", "半開長方形への加算と登録点の現在値の取得を行う。", "登録点の値がすべて0の構造。addで長方形へ加算し、getで一点の現在値を取得する。"),
    ("DynamicPointAddRectangleSum", "点加算と長方形和の操作列を、登録順を保ってまとめて処理する。", "空の操作列。addとqueryを操作順に登録し、solveで問い合わせの答えをまとめて取得する。"),
    ("RectangleAddRectangleSum", "すべての長方形加算を反映した後の長方形和をまとめて求める。", "空の加算・問い合わせ一覧。addとqueryを登録し、solveで全加算後の答えを取得する。登録順は結果へ影響しない。"),
):
    _module = "spatial_structure/" + _owner + ".py"
    MODULE_CAPABILITIES[_module] = (_purpose,)
    CLASS_DETAILS_BY_SYMBOL[(_module, _owner)] = {
        "description": _purpose, "constructorCreates": _creates,
    }
    if _owner in ("CompressedFenwick2D", "RectangleAddPointGet"):
        CLASS_DETAILS_BY_SYMBOL[(_module, _owner)]["argumentDescriptions"] = {
            "points": "今後更新・取得する整数座標(x, y)のiterable。重複は一つにまとめる。未登録の点の更新・取得はKeyError。",
        }
    _costs = COMPLEXITY_BY_MODULE.setdefault(_module, {})
    _costs[_owner] = "O(P+N log(N+1))時間・O(N log(N+1))メモリ。Pは入力点数、Nは異なる登録点数。hash処理は期待時間" if _owner in ("CompressedFenwick2D", "RectangleAddPointGet") else "O(1)"
    if _owner in ("DynamicPointAddRectangleSum", "RectangleAddRectangleSum"):
        _costs.update({"add": "償却O(1)", "query": "償却O(1)"})

COMPLEXITY_BY_MODULE["spatial_structure/RectangleAddPointGet.py"].update({
    "add": "O(log²(N+1))時間", "get": "O(log²(N+1))時間",
    "items": "O(N log²(N+1))時間・O(N)追加メモリ",
    "__str__": "O(N log²(N+1))時間・O(N)追加メモリ",
    "__repr__": "O(N log²(N+1))時間・O(N)追加メモリ",
})
COMPLEXITY_BY_MODULE["spatial_structure/RectangleAddRectangleSum.py"]["solve"] = "O((R+Q) log(R+Q+2))時間・O(R+Q)追加メモリ。Rは加算数、Qは問い合わせ数。整数の演算・比較をO(1)とする"
COMPLEXITY_BY_MODULE["spatial_structure/DynamicPointAddRectangleSum.py"]["solve"] = "O((U+Q) log²(U+2))時間・O(U log(U+2)+Q)追加メモリ。Uは加算数、Qは問い合わせ数"
for _owner in ("CompressedFenwick2D", "RectangleAddPointGet", "DynamicPointAddRectangleSum", "RectangleAddRectangleSum"):
    _module = "spatial_structure/" + _owner + ".py"
    _rectangle_add = _owner in ("RectangleAddPointGet", "RectangleAddRectangleSum")
    API_DETAILS_BY_SYMBOL[(_module, _owner, "add")] = {
        "description": "半開領域[left, right) × [bottom, top)へvalueを加算する。" if _rectangle_add else "点(x, y)の現在値へvalueを加算する。",
        "argumentDescriptions": {"value": "各点へ加える整数。負でもよい。"},
        "returnFormat": "None",
        "returnDescription": "加算を登録する。solveで反映する。" if _owner in ("DynamicPointAddRectangleSum", "RectangleAddRectangleSum") else "対象点の値を変更する。",
    }
    if _rectangle_add:
        API_DETAILS_BY_SYMBOL[(_module, _owner, "add")]["argumentDescriptions"].update({
            "left": "x座標の下限。含む。", "right": "x座標の上限。含まない。",
            "bottom": "y座標の下限。含む。", "top": "y座標の上限。含まない。",
        })
    if _owner in ("DynamicPointAddRectangleSum", "RectangleAddRectangleSum"):
        API_DETAILS_BY_SYMBOL[(_module, _owner, "query")] = {
            "description": "半開領域[left, right) × [bottom, top)の合計の問い合わせを登録する。",
            "returnFormat": "None", "returnDescription": "問い合わせを追加する。答えはsolveのlistに、このqueryの登録順で入る。",
        }
        API_DETAILS_BY_SYMBOL[(_module, _owner, "solve")] = {
            "description": "登録した問い合わせの答えをまとめて計算する。",
            "returnFormat": "list[int]",
            "returnDescription": "result[i]はi番目のqueryの長方形和。" + ("各queryより前のaddだけを反映する。" if _owner == "DynamicPointAddRectangleSum" else "登録順に関係なく全addを反映する。mod指定時は0以上mod未満の剰余。") + "操作列は変更しない。",
        }
API_DETAILS_BY_SYMBOL[("spatial_structure/RectangleAddRectangleSum.py", "RectangleAddRectangleSum", "solve")]["argumentDescriptions"] = {
    "mod": "正の整数ならその法で計算する。Noneなら任意精度整数で正確な合計を返す。",
}
API_DETAILS_BY_SYMBOL[("spatial_structure/RectangleAddPointGet.py", "RectangleAddPointGet", "get")] = {
    "description": "登録点(x, y)の現在値を取得する。",
    "returnFormat": "int", "returnDescription": "その点を含む、これまでのaddのvalueの合計。未登録点はKeyError。",
}
for _method in ("items", "__str__", "__repr__"):
    API_DETAILS_BY_SYMBOL[("spatial_structure/RectangleAddPointGet.py", "RectangleAddPointGet", _method)] = {
        "description": "登録点の座標と現在値を辞書順で取り出す。",
        "returnFormat": "list[tuple[int, int, int]]" if _method == "items" else "str",
        "returnDescription": "(x, y, 現在値)のlist。重複登録した点は一度だけ返す。" if _method == "items" else "itemsと同じ内容の文字列。reprは先頭に型名を付ける。",
    }
API_DETAILS_BY_SYMBOL[("spatial_structure/CompressedFenwick2D.py", "CompressedFenwick2D", "sum")] = {
    "description": "半開領域[left, right) × [bottom, top)に含まれる登録点の重みを合計する。",
    "returnFormat": "int", "returnDescription": "領域内の登録点の現在値の合計。幅または高さが0以下なら0。",
}
API_DETAILS_BY_SYMBOL[("spatial_structure/CompressedFenwick2D.py", "CompressedFenwick2D", "prefix_sum")] = {
    "description": "x座標がx未満、y座標がy未満の登録点の重みを合計する。",
    "returnFormat": "int", "returnDescription": "両方の条件を満たす登録点の現在値の合計。境界上の点は含まない。",
}
SEARCH_TERMS_BY_MODULE["spatial_structure/RectangleAddPointGet.py"] = ("長方形加算", "矩形加算", "一点取得", "二次元双対BIT")
CLASS_DETAILS_BY_SYMBOL[("spatial_structure/RectangleAddPointGet.py", "RectangleAddPointGet")]["argumentDescriptions"] = {
    "points": "値を取得する整数座標(x, y)のiterable。重複は一つにまとめる。未登録点のgetはKeyError。加算長方形の境界は登録不要。",
}
for _owner, _method in (
    ("CompressedFenwick2D", "sum"),
    ("DynamicPointAddRectangleSum", "query"),
    ("RectangleAddRectangleSum", "query"),
):
    API_DETAILS_BY_SYMBOL[("spatial_structure/" + _owner + ".py", _owner, _method)]["argumentDescriptions"] = {
        "left": "x座標の下限。含む。", "right": "x座標の上限。含まない。",
        "bottom": "y座標の下限。含む。", "top": "y座標の上限。含まない。",
    }
for _owner, _method in (("CompressedFenwick2D", "add"), ("DynamicPointAddRectangleSum", "add"), ("RectangleAddPointGet", "get")):
    _arguments = API_DETAILS_BY_SYMBOL[("spatial_structure/" + _owner + ".py", _owner, _method)].setdefault("argumentDescriptions", {})
    _arguments.update({"x": "対象点のx座標。", "y": "対象点のy座標。"})
API_DETAILS_BY_SYMBOL[("spatial_structure/CompressedFenwick2D.py", "CompressedFenwick2D", "prefix_sum")]["argumentDescriptions"] = {
    "x": "x座標の上限。含まない。", "y": "y座標の上限。含まない。",
}

CLASS_DETAILS_BY_SYMBOL[("graph_flow/MaxFlow.py", "MaxFlowGraph")] = {
    "description": "有向辺の容量と現在の流量を保持し、最大流・残余グラフ・最小カットを求める。",
    "constructorCreates": "空の容量付きグラフ。add_edgeで辺を追加し、flowで始点から終点への流量を追加できる。",
    "argumentDescriptions": {"n": "最初の頂点数。"},
}
COMPLEXITY_BY_MODULE["graph_flow/MaxFlow.py"] = {
    "MaxFlowGraph": "O(V)", "add_vertex": "償却O(1)", "add_edge": "償却O(1)",
    "get_edge": "O(1)", "edges": "O(E)", "change_edge": "O(1)",
    "flow": "O(V²E+V)、追加領域 O(V)", "min_cut": "O(V+E)",
    "residual_graph": "O(V+E)", "min_cut_edges": "O(V+E)",
    "flow_value": "O(E)", "flow_paths": "O(E(V+E))、返すpath数はO(E)",
    "feasible_circulation": "O(V²(E+V)+V+E)",
    "max_flow_with_bounds": "O(V²(E+V)+V+E)",
}
API_DETAILS_BY_SYMBOL[("graph_flow/MaxFlow.py", "MaxFlowGraph", "add_edge")] = {
    "description": "指定した容量の有向辺を追加する。平行辺・自己ループも追加できる。",
    "argumentDescriptions": {"target": "辺の終点。", "capacity": "非負の有限容量。"},
    "returnFormat": "int", "returnDescription": "追加順の辺ID。get_edge・change_edgeで使う。",
}
API_DETAILS_BY_SYMBOL[("graph_flow/MaxFlow.py", "MaxFlowGraph", "change_edge")] = {
    "description": "指定辺の容量と流量を直接置き換える。他の辺は変更しない。",
    "argumentDescriptions": {"i": "add_edgeが返した辺ID。", "capacity": "変更後の非負の有限容量。", "flow": "変更後の流量。0以上capacity以下。"},
    "returnFormat": "None", "returnDescription": "指定辺とその逆辺の残余容量を更新する。頂点の流量保存則は利用者が維持する。",
}
API_DETAILS_BY_SYMBOL[("graph_flow/MaxFlow.py", "MaxFlowGraph", "flow")] = {
    "description": "現在の残余グラフで、sourceからsinkへ追加で流せる量を求める。",
    "argumentDescriptions": {"flow_limit": "今回追加する流量の上限。Noneなら最大まで流す。0なら状態を変えない。"},
    "returnFormat": "number", "returnDescription": "今回追加した流量。過去の呼出し分を含む累計ではない。各辺の流量も更新する。",
}
API_DETAILS_BY_SYMBOL[("graph_flow/MaxFlow.py", "MaxFlowGraph", "get_edge")] = {
    "description": "追加順の辺IDから、その辺の現在の容量と流量を取得する。",
    "returnFormat": "tuple[int, int, number, number]",
    "returnDescription": "(始点, 終点, 元の容量, 現在の流量)。",
}
API_DETAILS_BY_SYMBOL[("graph_flow/MaxFlow.py", "MaxFlowGraph", "edges")] = {
    "description": "追加した全有向辺の現在の容量・流量を追加順で取得する。",
    "returnFormat": "list[tuple[int, int, number, number]]",
    "returnDescription": "result[i]はi番目に追加した辺の(始点, 終点, 元の容量, 現在の流量)。逆辺は別要素として返さない。",
}
API_DETAILS_BY_SYMBOL[("graph_flow/MaxFlow.py", "MaxFlowGraph", "min_cut")] = {
    "description": "残余容量が正の辺でsourceから到達できる頂点を求める。",
    "returnFormat": "list[bool]", "returnDescription": "長さV。result[v]はvへ到達できるか。最大まで流した後は最小カットのsource側。流量制限による途中終了時には最小カットとは限らない。",
}
CLASS_DETAILS_BY_SYMBOL[("graph_flow/MinCostBFlow.py", "MinCostBFlow")] = {
    "description": "各頂点の供給・需要と各辺の流量上下限を守り、費用の合計を最小にする。",
    "constructorCreates": "空の費用付きグラフ。add_edgeで辺、add_supply・add_demandで供給・需要を登録し、runで最小費用と各辺の流量を求められる。",
}
MODULE_CAPABILITIES["graph_flow/MinCostBFlow.py"] = (
    "頂点ごとの供給・需要と辺ごとの流量上下限を同時に満たす最小費用流を求める。",
    "負の費用・負の流量下限・自己ループに対応する。",
    "最小費用、追加順の各辺の流量、最適性を確認するポテンシャルを取得する。",
)
COMPLEXITY_BY_MODULE["graph_flow/MinCostBFlow.py"] = {
    "MinCostBFlow": "O(V)", "add_edge": "償却O(1)", "add_supply": "O(1)", "add_demand": "O(1)",
    "run": "O(V²E log(VC+2)+V+E)、Cは費用の絶対値の最大。領域 O(V+E)",
    "get_flow": "O(1)", "get_edge": "O(1)", "edges": "O(E)",
}
API_DETAILS_BY_SYMBOL[("graph_flow/MinCostBFlow.py", "MinCostBFlow", "add_edge")] = {
    "description": "流量の上下限と単位費用を指定して有向辺を追加する。",
    "argumentDescriptions": {"lower": "許す流量の下限。負の整数も可。", "upper": "許す流量の上限。lower以上。", "cost": "流量1あたりの費用。負の整数も可。", "target": "辺の終点。"},
    "returnFormat": "int", "returnDescription": "追加した辺のID。get_flow・get_edgeでこの辺を指定する。",
}
for _method, _sign, _meaning in (("add_supply", "加える", "正なら供給"), ("add_demand", "引く", "正なら需要")):
    API_DETAILS_BY_SYMBOL[("graph_flow/MinCostBFlow.py", "MinCostBFlow", _method)] = {
        "description": "指定頂点で必要な流出量−流入量からamountを引く。" if _method == "add_demand" else "指定頂点で必要な流出量−流入量にamountを加える。",
        "argumentDescriptions": {"amount": "整数。" + _meaning + "。同じ頂点への指定は累積する。"},
        "returnFormat": "None", "returnDescription": "頂点の供給・需要の指定を更新する。runの前に呼ぶ。",
    }
API_DETAILS_BY_SYMBOL[("graph_flow/MinCostBFlow.py", "MinCostBFlow", "run")] = {
    "description": "供給・需要と全辺の上下限を満たす最小費用流を求める。呼べるのは一度だけ。",
    "returnFormat": "tuple[bool, int]", "returnDescription": "(True, 最小費用) なら get_flow(i) で辺 i の流量、dual[v] で頂点 v のポテンシャルを読める。条件を満たす流れがなければ (False, 0)。",
    "returnParts": [{"name": "feasible", "format": "bool", "description": "全制約を満たす流量が存在するか。"}, {"name": "cost", "format": "int", "description": "feasibleがTrueなら最小費用。任意精度整数。"}],
}
API_DETAILS_BY_SYMBOL[("graph_flow/MinCostBFlow.py", "MinCostBFlow", "get_flow")] = {
    "description": "指定辺の最適解での流量を取得する。runが実行可能を返した後に使う。",
    "returnFormat": "int", "returnDescription": "edge_id番目に追加した辺の流量。登録した下限以上・上限以下。",
}
for _method in ("get_edge", "edges"):
    API_DETAILS_BY_SYMBOL[("graph_flow/MinCostBFlow.py", "MinCostBFlow", _method)] = {
        "description": "指定辺の境界・費用・流量を取得する。" if _method == "get_edge" else "全辺の境界・費用・流量を追加順で取得する。",
        "returnFormat": "tuple[int, int, int, int, int, int]" if _method == "get_edge" else "list[tuple[int, int, int, int, int, int]]",
        "returnDescription": "(始点, 終点, 下限, 上限, 単位費用, 流量)" + ("。" if _method == "get_edge" else "のlist。result[i]はi番目に追加した辺。") + "流量はrunが実行可能を返した後に解として使う。",
    }

for _function, _description, _arguments, _complexity in (
    ("dump", "式名、呼び出し位置、値をHaru DeskのDebugパネルへ送る。INFなどの定数名を保つ。",
     {"value": "表示する値。list・tuple・dict・setとtolist()を持つ構造に対応する。最大10000値。"}, "O(N + B)。Bは出力文字列長。"),
    ("dump_flow", "現在の流量・容量・残余辺をHaru DeskのDebugパネルへ送る。フローの状態は変更しない。",
     {"graph": "MaxFlowGraph・PushRelabel・MinCostFlowGraph、または実行可能解を得たMinCostBFlow。", "source": "残余到達性を調べる始点。省略時は到達性を表示しない。", "sink": "終点。始点と異なる頂点。省略時は最小カットを判定しない。"}, "O(V + E + B)。Bは出力文字列長。"),
    ("dump_graph", "辺listからグラフや木をHaru DeskのDebugパネルへ送る。",
     {"n": "頂点数。0以上500以下。", "edges": "(始点, 終点)または(始点, 終点, 重み)の列。辺IDは列挙順。最大3000辺。", "directed": "Trueなら有向辺として矢印を表示する。"}, "O(V + E + B)。Bは出力文字列長。"),
    ("dump_array", "列の現在値をdumpと同じテキスト形式で表示する互換API。",
     {"values": "列、またはtolist()を持つ構造。最大10000値。"}, "O(N + B) + tolist()の時間。Bは出力文字列長。"),
):
    _arguments.update({"name": "表示名。同じprocess・同じ名前の最新状態を置き換える。", "directory": "保存先。省略時はHARU_DUMP_DIR環境変数、なければ作業directoryの.haru-dump。自動表示はworkspace内の.haru-dumpだけ。"})
    if _function not in {"dump", "dump_array"}:
        _arguments.update({"labels": "頂点順の表示名の列。省略時は頂点番号。", "positions": "頂点順の(x, y)座標の列。yは下向き。省略時は自動配置。"})
    API_DETAILS_BY_SYMBOL[("debug/DebugView.py", None, _function)] = {
        "description": _description, "argumentDescriptions": _arguments,
        "returnFormat": "str | None", "returnDescription": "保存したJSONの絶対path。HARU_DUMP_ENABLEDが0・false・off・noなら、保存せずNoneを返す。標準出力には書かない。Haru Deskが保存を検知して表示する。",
    }
    if _function in {"dump", "dump_array"}:
        _complexity = "O(S + G + K log(K+1) + N(K+1) + B)、setの整列に最大O(N log(N+1))回の文字列比較。Sは呼出元source長、Gはscope内の変数数、KはINF定数数、Nは列挙値数、Bは出力文字列長。tolist()・repr()の時間は別途加算。"
    COMPLEXITY_BY_MODULE.setdefault("debug/DebugView.py", {})[_function] = _complexity

MODULE_CAPABILITIES["linear_algebra/Adjugate.py"] = (
    "素数法の正方行列の余因子行列を求める。逆行列が存在しない場合も扱う。",
    "階数N−1の行列では、非零の列から同次方程式の非零解を取り出せる。",
)
MODULE_OVERVIEWS = {
    "combinatorics/BinomialQueries.py": (
        "二項係数の累積和と半開区間の和を、異なる n についてまとめて求める。",
        "一括 O(N√Q + Q log(Q+1) + log mod)、階乗表があれば移動 O(1 + |Δn| + |Δm|)",
    ),
    "geometry/ConvexPolygon.py": ("凸多角形の内外判定・極点・接線・最小幅", "構築・最小幅 O(N)、点の検索 O(log(N+2))"),
    "range_query/StaticThresholdSearch.py": ("固定配列でしきい値を満たす最初・最後の添字を探す。", "構築O(N+1)、検索O(log(N+2))"),
    "algorithm/PermutationGroup.py": (
        "置換群の位数・各点の移り先ごとの代表元",
        "O(K N^2 + N^6)時間の保守的上界、O(N^3)追加領域。N=n、Kは入力の置換数",
    ),
    "fps/IncreasingSequences.py": (
        "上下限を満たす広義単調増加列の個数を求める。",
        "998244353では O((N+W) log²(N+W+2))、それ以外は O(NW)。Nは列の長さ、Wは補正後の値域幅。",
    ),
    "linear_algebra/Adjugate.py": ("素数法の正方行列の余因子行列を、特異な場合も含めて求める。", "O(N³ + N log mod)時間、O(N²)領域"),
    "algebra/SATSolver.py": ("watched literal型の反復SAT solver", "問題依存"),
    "algorithm/OfflineSetIntersection.py": (
        "指定した 2 集合の共通部分の大きさをオフラインで求める",
        COMPLEXITY_BY_MODULE["algorithm/OfflineSetIntersection.py"]["intersection_sizes"],
    ),
    "algorithm/IntegerInput.py": ("空白区切りの整数列を分割して読み込む", "入力 B バイトに対して O(B) 回の整数演算"),
    "algorithm/ParallelBinarySearch.py": (
        "並列二分探索：各条件を満たす最初または最後の更新回数",
        COMPLEXITY_BY_MODULE["algorithm/ParallelBinarySearch.py"]["parallel_binary_search"],
    ),
    "algorithm/BitAlgorithms.py": ("立っているビット・部分集合・上位集合の列挙", "固定幅整数で出力数に線形"),
    "algorithm/Doubling.py": ("ダブリングによる遷移先と経路上の重みの総和", "構築 O(N log(K+2))、クエリ O(log(steps+2))"),
    "algorithm/DynamicProgramming.py": ("0/1 ナップサック・部分和の判定と復元", "ナップサックは O(NC)、部分和の判定は O(N) 回の多倍長整数演算"),
    "algorithm/Fibonacci.py": ("第 n フィボナッチ数とその剰余", "O(log(n+2)) 回の整数演算"),
    "algorithm/IntegerUtilities.py": ("非負整数の n 乗根を小数点以下切り捨てで求める", "次数固定で O(log(B+2)) 回の整数演算（B は入力のビット長）"),
    "algorithm/ModularProgression.py": ("等差数列の剰余を等差部分列に分割する", "O(√N + R)"),
    "algorithm/RangeQueries.py": ("Mo 法による区間クエリの一括処理", "ブロック幅 B で端点の移動は O(QB + N²/B + N) 回"),
    "algorithm/Search.py": ("整数・実数の二分探索と k 番目に小さい値の選択", "整数二分探索は区間幅の対数回の判定、選択は最悪 O(N log N)"),
    "algorithm/SequenceAlgorithms.py": ("LIS の長さ・個数・復元、転倒数・座標圧縮・区間併合", "$O(N\\log N)$"),
    "algorithm/Sorting.py": ("基数ソート・バケットソート・置換の合成と累乗", "基数ソート O((N+2^D)⌈B/D⌉)、バケットソート O(N+K)"),
    "arithmetic_convolution/ArithmeticConvolution.py": ("約数/倍数zeta--Möbius・GCD/LCM畳み込み", "$O(N\\log\\log N)$"),
    "bitwise_convolution/SetFunction.py": ("subset/superset変換・OR/AND/XOR・subset畳み込み/除算・set power series演算", "$O(N\\log N)$ / subset $O(N\\log^2 N)$"),
    "combinatorial_series/LinearRecurrence.py": ("Berlekamp--Massey・Bostan--Mori・線形漸化式第n項", "BM $O(ND)$、第n項 $O(M(D)\\log n)$"),
    "combinatorics/ErdosGinzburgZiv.py": ("Erdős–Ginzburg–Ziv定理の部分列構成", "$O(N^2)$ bit演算"),
    "combinatorics/IntegerPartitions.py": ("整数分割の列挙・項数指定", "出力する項の総数に比例"),
    "combinatorics/Langford.py": ("通常・穴ありLangford列の構築", "$O(N)$"),
    "combinatorics/Skolem.py": ("通常・穴ありSkolem列の構築", "$O(N)$"),
    "convolution/NTT.py": ("動的radix-4 NTT・NTT-friendly/任意mod/符号付き整数畳み込み", "$O(N\\log N)$"),
    "fenwick_tree/BIT.py": ("配列の一点加算・代入と区間和、累積和の境界探索", "構築 $O(N)$、更新・取得・探索 $O(\\log N)$"),
    "fps/FormalPowerSeries.py": ("FPS四則演算・inv/log/exp/pow・Taylor shift・一括積", "主要演算 $O(N\\log N)$"),
    "fps/PolynomialComposition.py": ("高速FPS合成・Brent--Kung fallback・合成逆関数", "$O(N\\log^2N)$（NTT法）"),
    "geometry/ConvexFurthest.py": ("凸多角形の各頂点から最遠の頂点", "O(N)"),
    "graph/CycleDetection.py": ("有向・無向閉路検出（辺ID、多重辺対応、非再帰）", "$O(V+E)$"),
    "graph/EulerianTrail.py": ("有向・無向Euler路・閉路・成分別分解（非再帰）", "$O(V+E)$"),
    "graph_connectivity/AdvancedConnectivity.py": ("三辺連結成分・辺追加offline SCC統合列", "$O(N+M)$ / $O((N+M)\\log M)$"),
    "graph_connectivity/BiconnectedComponents.py": ("二重頂点連結成分・block-cut forest（自己ループ・平行辺対応）", "$O(V+E)$"),
    "graph_connectivity/FunctionalGraph.py": ("行き先が一つのグラフでの移動・最短歩数・合流時刻", "構築 O(N)、距離 O(1)、移動と合流 O(log N)"),
    "graph_connectivity/LowLink.py": ("辺ID付きlowlink・橋・関節点（多重辺対応、非再帰）", "$O(V+E)$"),
    "graph_connectivity/NamoriDecomposition.py": ("重み付き擬森林の周期・付随木分解と距離", "構築 $O(V+E)$、距離 $O(\\log V)$"),
    "graph_connectivity/OfflineDynamicConnectivity.py": ("辺追加削除・連結性・成分和のオフライン処理", "$O((Q+K)\\log Q\\log N)$"),
    "graph_connectivity/OnlineDynamicConnectivity.py": ("splay Euler Tour Tree＋HDT level昇格による完全動的連結性", "amortized polylogarithmic"),
    "graph_connectivity/StronglyConnectedComponents.py": ("反復Kosaraju・縮約DAG", "$O(V+E)$"),
    "graph_connectivity/TwoEdgeConnectedComponents.py": ("二辺連結成分・橋森・辺の成分対応", "$O(V+E)$"),
    "graph_enumeration/GraphCounting.py": ("彩色多項式・有向/無向全域木数・有向Euler閉路数", "subset法 / Matrix--Tree / BEST定理"),
    "graph_enumeration/GraphProperties.py": ("Chordal認識・誘導閉路証拠・二部グラフ最小辺彩色", "MCS $O(V+E)$、彩色は反復matching"),
    "graph_flow/AdvancedFlow.py": ("全頂点対の最小カット木・無向グラフの大域最小カット", "$V-1$回の最大流 / $O(V^3)$"),
    "graph_flow/MaxFlow.py": ("容量付き有向グラフの最大流・最小カット・辺ごとの流量", "最大流 O(V²E)、最小カット O(V+E)"),
    "graph_flow/MinCostBFlow.py": ("頂点の供給・需要と辺の流量上下限を守る最小費用流", "O(V²E log(VC+2)+V+E)"),
    "graph_flow/MinCostFlow.py": ("非負費用のポテンシャル付き最小費用流・slope", "$O(FE\\log V)$"),
    "graph_flow/PushRelabel.py": ("最高ラベル方式の最大流・最小カット", "$O(V^2\\sqrt E)$"),
    "graph_matching/BipartiteMatching.py": ("自動二部彩色・最大マッチング・頂点被覆・独立集合", "$O((V+E)\\sqrt V)$"),
    "graph_spanning/GraphOrdering.py": ("木制約最適順序・st-numbering・全辺replacement shortest path", "$O(N\\log N)$ / $O(N+M)$ / $O((N+M)\\log N)$"),
    "graph_spanning/MergeTree.py": ("先読みunion tree・現在成分の連続葉区間", "構築 $O((N+Q)\\alpha(N))$"),
    "graph_spanning/MinimumSpanningTree.py": ("Kruskal最小全域森・最小全域木（辺ID付き）", "$O(E\\log E)$"),
    "linear_algebra/AdvancedMatrix.py": ("合成数法行列式・Hafnian/Pfaffian・Matrix-Tree", "determinant/Pfaffian $O(N^3)$、Hafnian $O(N^3 2^{N/2})$"),
    "linear_algebra/BlackBoxLinearAlgebra.py": ("dense/sparse/作用素の最小多項式・巨大冪・行列式・線形方程式", "Krylov列生成 $O(NT)$、BM $O(N^2)$"),
    "linear_algebra/F2Matrix.py": ("Python int bit-rowのGF(2)行列・AND-XOR/AND-OR積・逆行列", "掃き出し $O(HW)$ big-int演算"),
    "linear_algebra/Matrix.py": ("動的法の行列演算・rank/det/inverse/連立方程式・特性多項式", "密行列主要演算 $O(N^3)$"),
    "linear_algebra/PolynomialMatrix.py": ("多項式行列式・$\\det(A+xB)$・多項式行列prefix積・多項式Matrix-Tree", "評価補間 / BSGS"),
    "number_theory/ChineseRemainder.py": ("非互いに素な法のCRT・balanced bigint CRT・法付きGarner", "通常 $O(K\\log M)$、Garner $O(K^2)$"),
    "number_theory/ModularArithmetic.py": ("Tonelli--Shanks平方根・拡張BSGS離散対数", "$O(\\log^2 P)$ / $O(\\sqrt M)$"),
    "number_theory/ModularRoot.py": ("素数法k乗根・原始根・整数floor/ceil k乗根", "法k乗根 $O(\\min(P,K)^{1/4})$、整数根 $O(\\log A)$"),
    "optimization/Matroid.py": ("グラフィック・分割・横断マトロイドの共通独立集合を求める", "oracle依存の多項式時間"),
    "optimization/ProjectSelection.py": ("正負コストと禁止条件を蓄積できる0/1・Monge多値Project Selection", "項の追加 O(1)、build O(N+P+H)と1回のmin-cut"),
    "optimization/SlopeTrick.py": ("重み付きSlope Trick・shift/slide/chmin/merge/eval", "更新はheap償却 $O(\\log N)$"),
    "ordered_set/BinaryTrie.py": ("整数多重集合・順位検索・XOR最小/最大・全体XOR", "$O(B)$"),
    "ordered_set/FastSet.py": ("固定範囲の整数集合・指定値以上の最小値と指定値以下の最大値", "$O(\\log_{64}N)$"),
    "polynomial/MultipointEvaluation.py": ("積木による多点評価・多項式補間・連続点補間", "$O(M(N)\\log N)$、連続点は $O(N)$"),
    "prime/Sieve.py": ("素数列挙・最小素因数・Möbius関数・φ関数", "素数列挙 O(N log log N)、整数の表 O(N)"),
    "random/Random.py": ("再現可能なxoshiro256**乱数・配列・bit列・行列・文字列生成", "各出力サイズに線形"),
    "random/RandomGraph.py": ("edge-list container・木・forest・二部・連結・単純graph生成", "主に $O(N+M)$、密グラフは $O(N^2)$"),
    "range_query/DisjointSparseTable.py": ("静的列の半群区間積", "構築 $O(N\\log N)$、クエリ $O(1)$"),
    "range_query/StaticRMQ.py": ("静的range minimum・最左argmin", "構築・メモリ $O(N)$、クエリ $O(1)$"),
    "range_query/WaveletMatrix.py": ("非負整数列のrank・k-th・range frequency", "構築 $O(N\\log \\sigma)$、クエリ $O(\\log \\sigma)$"),
    "segment_tree/PersistentSegmentTree.py": ("汎用演算の永続セグメント木（非再帰）", "更新・区間積 $O(\\log N)$"),
    "segment_tree/SegmentTreeBeats.py": ("range chmin/chmax/add/update・range sum/min/max（非再帰）", "構築 $O(N)$、更新はBeatsの償却計算量"),
    "sequence_structure/ImplicitTreap.py": ("動的列の挿入削除・反転・非可換積・range lazy作用", "期待 $O(\\log N)$"),
    "sequence_structure/PersistentArray.py": ("分岐可能な永続配列（非再帰・フラットプール）", "取得・更新 $O(\\log N)$"),
    "sequence_structure/RadixHeap.py": ("単調非負整数キー用優先度付きキュー", "償却 $O(\\log C)$"),
    "shortest_path/DijkstraRadixHeap.py": ("非負整数重み用Radix Heap Dijkstra・経路復元", "$O((V+E)\\log C)$"),
    "shortest_path/KShortestPaths.py": ("有向/無向k-shortest loopless path（辺ID・平行辺対応）", "Yen法 $O(KN(E+V)\\log V)$"),
    "spatial_structure/LiChaoTree.py": ("固定座標のLi Chao Tree（線分・min/max対応）", "直線追加・取得 $O(\\log X)$、線分追加 $O(\\log^2 X)$"),
    "string/AhoCorasick.py": ("複数の語の出現回数・一致位置", "構築後、合計 O(T+1)、語別 O(T+P+1)、一致の列挙 O(T+Z+1)"),
    "string/CompressedTrie.py": ("辺ラベルを元の語の区間で持つ圧縮Trie", "追加・検索 $O(L)$、ノード数 $O(U)$"),
    "string/DynamicRollingHash.py": ("点更新・反転hash対応segment tree", "更新・取得 $O(\\log N)$"),
    "string/LongestCommonSubsequence.py": ("bit-parallel LCS長・反復Hirschberg復元", "長さ $O(N\\lceil M/w\\rceil)$ word演算"),
    "string/Manacher.py": ("区間の回文判定・最長回文・回文の出現総数", "前計算 O(N+1)、区間判定 O(1)"),
    "string/PalindromicTree.py": ("オンラインEertree（頻度・位置・復元対応）", "dict期待 $O(N)$、固定alphabet $O(N\\sigma)$"),
    "string/PersistentString.py": ("64要素葉の永続AVL rope（split/concat/repeat）", "構築 $O(N)$、編集 $O(\\log N)$"),
    "string/PrefixSubstringLCS.py": ("prefix対substringのオフラインLCS", "$O(NM\\log M+Q\\log M)$"),
    "string/RollingHash.py": ("$2^{61}-1$ 静的hash・連結・反転・LCP", "構築 $O(N)$、取得 $O(1)$"),
    "string/RollingHash2D.py": ("フラット配列による2次元矩形hash", "構築 $O(HW)$、取得 $O(1)$"),
    "string/RunEnumeration.py": ("最小周期付き極大run列挙（反復分割統治）", "$O(N\\log N)$"),
    "string/RunLengthEncoding.py": ("任意iterableの連長圧縮・復元", "$O(N)$"),
    "string/StaticString.py": ("SA共有substring view・複数view連結", "同一baseのLCP $O(1)$、index $O(\\log K)$"),
    "string/StringSearch.py": ("KMP 法による出現位置の列挙・同じ本文の繰り返し検索", "KMP 法は $O(N+M)$"),
    "string/Subsequence.py": ("異なる部分列数・部分列判定", "期待 $O(N)$"),
    "string/SuffixArray.py": ("接尾辞の辞書順・部分文字列の検索と比較", "英小文字の構築は $O(N)$、LCP は前処理後 $O(1)$"),
    "string/SuffixAutomaton.py": ("オンライン構築・出現/辞書順/LCS対応Suffix Automaton", "構築 $O(N)$、検索 $O(L)$"),
    "string/Trie.py": ("dict/固定alphabet対応Trie（重複・prefix件数・ID保持）", "追加・検索 $O(L)$"),
    "string/WildcardPatternMatching.py": ("両側wildcard対応の決定的pattern matching", "$O(KN\\log N)$、$1\\le K\\le3$"),
    "tree/CentroidDecomposition.py": ("木の重心・重心分解・点更新と距離範囲和", "重心の取得はO(N)、距離範囲和は構築 $O(N\\log N)$、更新・取得 $O(\\log^2 N)$"),
    "tree_query/TreeMonoid.py": ("頂点の値の更新・パスと部分木の集計・向きに沿った合成", "構築O(N)、更新・部分木O(log N)、パスO(log² N)"),
    "tree/DSUOnTree.py": ("Euler区間を用いるDSU on Tree", "$O(N\\log N)$ 回のadd/remove"),
    "tree/DynamicDiameter.py": ("Static Top Treeによる固定木の動的重み付き直径", "構築 $O(N\\log N)$、辺更新 $O(\\log N)$"),
    "tree/HeavyLightDecomposition.py": ("木のパスと部分木を配列上の区間に変換する", "構築 $O(N)$、パス分解 $O(\\log N)$、部分木区間 $O(1)$"),
    "tree/LinkCutTree.py": ("Link-Cut Tree（非可換path積・遅延作用・可換群部分木積・部分木加算和）", "各操作 amortized $O(\\log N)$"),
    "tree/PruferCode.py": ("木と Prüfer 列の相互変換・木の全列挙", "$O(N)$"),
    "tree/Rerooting.py": ("非可換monoid・辺/頂点変換対応の全方位木DP", "$O(N)$"),
    "tree/StaticTopTree.py": ("辺/頂点cluster Static Top Tree・動的tree DP・reroot DP", "構築 $O(N\\log N)$、更新 $O(\\log N)$"),
    "tree/TreeDistanceFrequency.py": ("木の全頂点対距離の度数分布", "centroid＋整数NTT $O(N\\log^2N)$"),
    "tree/TreeIsomorphism.py": ("衝突なしAHU分類・128-bit木hash・中心/重心", "構築 $O(N\\log N)$、高次数以外は実質線形"),
    "union_find/PersistentUnionFind.py": ("完全永続Union Find（非再帰）", "取得・併合 $O(\\log^2 N)$"),
    "union_find/RollbackUnionFind.py": ("undo・snapshot・成分和対応Union Find", "unite/find $O(\\log N)$、undo $O(1)$"),
    "union_find/UnionFind.py": ("通常Union-Findの併合・連結判定・成分size", "ほぼ $O(\\alpha(N))$"),
}
SEARCH_TERMS_BY_MODULE["linear_algebra/Adjugate.py"] = (
    "余因子行列", "随伴行列", "cofactor matrix",
)
MODULE_OVERVIEWS["graph_connectivity/OfflineDynamicSum.py"] = (
    "辺の追加削除・頂点加算・成分加算・成分和のオフライン処理",
    "O(N + (K log(T+1) + T) log(N+1))",
)
MODULE_CAPABILITIES["graph_connectivity/OfflineDynamicSum.py"] = (
    "無向グラフの辺追加・削除と値の加算を先読みし、各時点の連結成分の総和を求める。",
    "成分全体への加算後に辺を削除しても、各頂点への加算を保持する。",
)
SEARCH_TERMS_BY_MODULE["graph_connectivity/OfflineDynamicSum.py"] = (
    "動的連結性", "成分和", "部分木加算", "rollback union find",
)
CLASS_DETAILS_BY_SYMBOL[("graph_connectivity/OfflineDynamicSum.py", "OfflineDynamicSum")] = {
    "description": "辺が追加・削除される無向グラフの頂点加算・成分加算・成分和を、操作の先読みにより処理する。",
    "constructorCreates": "valuesをコピーし、辺のないグラフを作る。辺変更と加算、queryを呼び出し順に登録し、solveでqueryの答えをまとめて取得できる。",
    "argumentDescriptions": {"values": "各頂点の初期値を頂点順に並べた整数のiterable。負数も可。"},
}
COMPLEXITY_BY_MODULE["graph_connectivity/OfflineDynamicSum.py"] = {
    "OfflineDynamicSum": "O(N)時間・領域。Nは頂点数。",
    "add_edge": "期待・償却 O(1)",
    "remove_edge": "期待・償却 O(1)",
    "add": "償却 O(1)",
    "add_component": "償却 O(1)",
    "query": "償却 O(1)",
    "solve": "O(N + (K log(T+1) + T) log(N+1))時間、O(N + T + K log(T+1))領域。Tは加算・queryの総数、Kは辺の有効期間数。整数加減算をO(1)として数える。",
}
API_DETAILS_BY_SYMBOL.update({
    ("graph_connectivity/OfflineDynamicSum.py", "OfflineDynamicSum", "add_edge"): {
        "description": "以降の操作でuとvをつなぐ無向辺を追加する。",
        "returnFormat": "None",
        "returnDescription": "値は返さず、辺の存在期間を登録する。同じ辺が既に存在するとValueError。",
    },
    ("graph_connectivity/OfflineDynamicSum.py", "OfflineDynamicSum", "remove_edge"): {
        "description": "無向辺u–vを削除し、以降の操作ではその辺を使わない。",
        "returnFormat": "None",
        "returnDescription": "値は返さず、辺の存在期間を閉じる。存在しない辺ならValueError。",
    },
    ("graph_connectivity/OfflineDynamicSum.py", "OfflineDynamicSum", "add"): {
        "description": "vertexの値にdeltaを加える操作を登録する。",
        "argumentDescriptions": {"delta": "1頂点への加算量。負数も可。"},
        "returnFormat": "None",
        "returnDescription": "値は返さない。以降に登録したqueryの答えに加算が反映される。",
    },
    ("graph_connectivity/OfflineDynamicSum.py", "OfflineDynamicSum", "add_component"): {
        "description": "その時点でvertexとつながっているすべての頂点へdeltaずつ加える。",
        "argumentDescriptions": {"delta": "成分内の各頂点への加算量。成分の総和への加算量ではない。負数も可。"},
        "returnFormat": "None",
        "returnDescription": "値は返さず、成分加算を登録する。後に成分が分裂しても各頂点への加算を保持する。",
    },
    ("graph_connectivity/OfflineDynamicSum.py", "OfflineDynamicSum", "query"): {
        "description": "その時点でvertexとつながっている頂点の値の総和を問い合わせる。",
        "returnFormat": "int",
        "returnDescription": "solveが返すlistの添字。この呼び出しでは和を計算せず、問い合わせを登録する。添字はqueryの呼び出し順に増える。",
    },
    ("graph_connectivity/OfflineDynamicSum.py", "OfflineDynamicSum", "solve"): {
        "description": "登録済みの全操作を処理し、queryの答えをまとめて返す。",
        "returnFormat": "list[int]",
        "returnDescription": "queryの呼び出し順の成分和。queryが返した添字iに対してresult[i]がその時点の答え。queryがなければ[]。登録内容を変更せず、再実行や操作の追加ができる。",
    },
})
SEARCH_TERMS_BY_MODULE["number_theory/DecimalAddition.py"] = ("多倍長整数", "巨大整数", "筆算")
SEARCH_TERMS_BY_MODULE["number_theory/FixedDiscreteLog.py"] = ("固定法の離散対数", "原始根", "Farey近似")
SEARCH_TERMS_BY_MODULE["graph_spanning/IncrementalMinimumSpanningForest.py"] = ("辺追加最小全域森", "動的MST", "incremental MST", "MSF")
SEARCH_TERMS_BY_MODULE["range_query/StaticRangeInversions.py"] = ("区間転倒数", "平方分割", "バブルソートの交換回数")
SEARCH_TERMS_BY_MODULE["range_query/OfflineRangeInversions.py"] = ("区間転倒数", "Mo", "バブルソートの交換回数")
API_DETAILS_BY_SYMBOL[("range_query/OfflineRangeInversions.py", None, "range_inversions")] = {
    "description": "配列と複数の半開区間をまとめて受け取り、各区間の転倒数を計算する。入力の配列や問い合わせ順は変更しない。",
    "argumentDescriptions": {
        "values": "大小比較とhashが可能な要素のiterable。通常は整数列。負数・重複・空配列も可。",
        "queries": "各要素が整数の組(left, right)のiterable。区間は半開の[left, right)で、0≤left≤right≤N。順不同・重複・空区間も可。範囲外はIndexError。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "問い合わせ数と同じ長さのlist。result[k]はqueriesのk番目の半開区間内にある$i<j$かつ$a_i>a_j$の組数。等しい値は数えず、剰余を取らない。入力した問い合わせ順で返し、空区間の答えは0。queriesが空なら[]。",
}
COMPLEXITY_BY_MODULE["range_query/OfflineRangeInversions.py"] = {
    "range_inversions": "期待O((N sqrt(Q+1)+Q) log(N+2) + Q log(Q+2))時間、O(N+Q+1)メモリ。Nは配列長、Qは問い合わせ数。要素の比較・hashをO(1)とする",
}
CLASS_DETAILS_BY_SYMBOL[("range_query/StaticRangeInversions.py", "StaticRangeInversions")] = {
    "description": "更新のない配列を前計算し、任意の半開区間の転倒数を答える。同じ値の組は数えない。",
    "argumentDescriptions": {
        "values": "互いに大小比較できる要素のiterable。入力をコピーし、並び順を保つ。負数・重複・空配列も可。",
        "block_size": "平方分割の幅。正の整数。Noneならisqrt(N)+1で、Nを超える指定はmax(1, N)に縮める。大きくすると表のメモリは減るがqueryが遅くなる。",
    },
    "constructorCreates": "query(left, right)でその区間の転倒数を整数として取得できる。問い合わせの事前登録や並べ替えは不要。tolist()で元の配列のコピーを取り出せる。n・block_size属性は読み取り用。",
}
API_DETAILS_BY_SYMBOL[("range_query/StaticRangeInversions.py", "StaticRangeInversions", "query")] = {
    "description": "半開区間[left, right)にある、左の要素のほうが大きい組を数える。",
    "argumentDescriptions": {
        "left": "対象の半開区間[left, right)の左端。",
        "right": "右端は含まない。0≤left≤right≤N。範囲外はIndexError。",
    },
    "returnFormat": "int",
    "returnDescription": "$\\mathrm{left}\\le i<j<\\mathrm{right}$かつ$a_i>a_j$となる添字の組数。等しい値は数えず、剰余を取らない。長さ0または1なら0。この区間だけを昇順にするのに必要な隣接交換の最小回数でもある。",
}
API_DETAILS_BY_SYMBOL[("range_query/StaticRangeInversions.py", "StaticRangeInversions", "tolist")] = {
    "description": "前計算した元の配列を、元の添字順でコピーする。",
    "returnFormat": "list[object]",
    "returnDescription": "長さNの新しいlist。result[i]は構築時のvalues[i]。listの要素を置き換えても前計算には影響しない。要素自体は浅いコピー。",
}
API_DETAILS_BY_SYMBOL[("range_query/StaticRangeInversions.py", "StaticRangeInversions", "__str__")] = {
    "description": "構築時の配列を、元の添字順で文字列として表示する。",
    "returnFormat": "str",
    "returnDescription": "元の配列のlist表現を表す文字列。内部の順位や頻度表は表示せず、queryの答えも変更しない。",
}
API_DETAILS_BY_SYMBOL[("range_query/StaticRangeInversions.py", "StaticRangeInversions", "__repr__")] = {
    "description": "構築時の配列を型名付きの文字列で表示する。",
    "returnFormat": "str",
    "returnDescription": "型名と元の配列を含むStaticRangeInversions([...])という文字列。queryの答えは変更しない。",
}
COMPLEXITY_BY_MODULE["range_query/StaticRangeInversions.py"] = {
    "StaticRangeInversions": "O(N log(N+1) + NB + N²/B + 1)時間、O(N + N²/B + 1)メモリ。Nは配列長、Bは実際のblock_size。既定値ではO(N sqrt(N)+1)時間・メモリ。要素比較をO(1)とする",
    "query": "O(B)時間、O(1)追加メモリ。Bはblock_size。既定値ではO(sqrt(N)+1)",
    "tolist": "O(N+1)時間・追加メモリ。Nは配列長",
    "__len__": "O(1)",
    "__str__": "O(N+L)時間・追加メモリ。Lは要素の文字列表現の合計長",
    "__repr__": "O(N+L)時間・追加メモリ。Lは要素の文字列表現の合計長",
}
CLASS_DETAILS_BY_SYMBOL[("graph_spanning/IncrementalMinimumSpanningForest.py", "IncrementalMSF")] = {
    "description": "無向グラフへ辺を1本ずつ追加し、現在の最小全域森を維持する。",
    "argumentDescriptions": {"n": "固定する頂点数。0以上。初期状態は辺なし。"},
    "constructorCreates": "add(u, v, weight)で辺を追加できる。weight属性で採用辺の重みの合計、components属性で連結成分数、edges()で採用辺を取得する。これらの属性は読み取り用。保持領域は頂点数に比例し、不採用辺は保存しない。",
}
API_DETAILS_BY_SYMBOL[("graph_spanning/IncrementalMinimumSpanningForest.py", "IncrementalMSF", "add")] = {
    "description": "無向辺を追加し、必要なら閉路上の最大重みの辺と交換して最小全域森を更新する。",
    "argumentDescriptions": {
        "u": "辺の端点。0以上n未満。自己ループ・平行辺も可。",
        "v": "もう一方の端点。0以上n未満。範囲外ならValueErrorで、辺IDは消費しない。",
        "weight": "整数の重み。負数・重複を許す。同じ重みの交換では既存辺を残す。",
    },
    "returnFormat": "int",
    "returnDescription": "今回の追加後に外れた辺のID。IDは正常なaddの呼出し順に0から付く。成分を新たにつなげた場合は−1、今回の辺が不採用なら今回のID、既存辺との交換ならその既存辺のID。weight・components属性も更新する。",
}
API_DETAILS_BY_SYMBOL[("graph_spanning/IncrementalMinimumSpanningForest.py", "IncrementalMSF", "edges")] = {
    "description": "現在の最小全域森に採用されている辺を取得する。",
    "returnFormat": "list[tuple[int, int, int, int]]",
    "returnDescription": "(追加順ID, u, v, 重み)のtupleをIDの昇順に並べた新しいlist。端点の順はaddに渡した順。長さはn−components。listを変更しても森には影響しない。",
}
COMPLEXITY_BY_MODULE["graph_spanning/IncrementalMinimumSpanningForest.py"] = {
    "IncrementalMSF": "O(N)時間・メモリ。Nは頂点数",
    "add": "償却O(log(N+1))時間。構造全体でO(N)メモリ。整数演算をO(1)とする",
    "edges": "O(N + K log(K+1))時間、O(K)追加メモリ。Nは頂点数、Kは採用辺数",
    "__repr__": "O(N + K log(K+1) + B)時間、O(K+B)追加メモリ。Nは頂点数、Kは採用辺数、Bは出力文字数",
    "__str__": "O(N + K log(K+1) + B)時間、O(K+B)追加メモリ。Nは頂点数、Kは採用辺数、Bは出力文字数",
}
CLASS_DETAILS_BY_SYMBOL[("number_theory/FixedDiscreteLog.py", "FixedDiscreteLog")] = {
    "description": "素数primeと原始根rootを固定し、rootの何乗が各剰余になるかを繰り返し求める。",
    "argumentDescriptions": {
        "prime": "2以上10^9以下の素数。合成数や範囲外ならValueError。",
        "root": "1以上prime未満の原始根。原始根でなければValueError。",
    },
    "constructorCreates": "小さい剰余の離散対数表と有理近似の表を保持する。log = FixedDiscreteLog(prime, root)の後、log(value)で離散対数を取得できる。primeとrootは構築後に変更しない。",
}
API_DETAILS_BY_SYMBOL[("number_theory/FixedDiscreteLog.py", "FixedDiscreteLog", "__call__")] = {
    "description": "root**x % prime == value % primeを満たす最小の非負整数xを求める。",
    "argumentDescriptions": {"value": "対数を求める整数。負数やprime以上の値もprimeで正規化する。"},
    "returnFormat": "int",
    "returnDescription": "0以上prime−2以下の指数。valueがprimeの倍数なら解がないので−1。valueの剰余が1なら0。",
}
COMPLEXITY_BY_MODULE["number_theory/FixedDiscreteLog.py"] = {
    "FixedDiscreteLog": "期待O(P^(2/3) + √(P R))時間・構築中の追加メモリ。構築後はO(P^(2/3))メモリ。Pはprime、Rは√P以下の素数の個数。整数演算をO(1)、dict操作を期待O(1)とする",
    "__call__": "O(1)時間・追加メモリ。整数演算をO(1)とする",
    "__repr__": "O(1)時間・追加メモリ。primeは10^9以下",
}
SEARCH_TERMS_BY_MODULE["graph_enumeration/ChromaticPolynomial.py"] = ("彩色多項式", "適正彩色", "塗り分け", "独立集合への分割")
API_DETAILS_BY_SYMBOL[("graph_enumeration/ChromaticPolynomial.py", None, "chromatic_polynomial")] = {
    "description": "無向グラフをk色で、隣接頂点が異なる色になるよう塗る方法の個数を、kの多項式として求める。色は区別する。",
    "argumentDescriptions": {
        "graph": "隣接頂点の整数を並べた隣接リスト。片方向だけの記載でも無向辺として扱う。重複辺は1本と同じで、自己ループがあれば全係数0。入力は変更しない。",
        "mod": "係数の法。2以上の整数で、合成数も可。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "長さN+1の係数列。result[i]はk^iの係数をmodで割った余り。sum(result[i]*k**i) % modがk色での適正彩色数になる。空グラフは[1]。",
}
COMPLEXITY_BY_MODULE["graph_enumeration/ChromaticPolynomial.py"] = {
    "chromatic_polynomial": "O(M + N² + Σ c²2^c)時間、O(N + max(c2^c))追加メモリ。Nは頂点数、Mは入力の隣接要素数、cは各連結成分の頂点数。木・完全グラフの成分はO(c²)時間。整数演算をO(1)とする",
}
SEARCH_TERMS_BY_MODULE["geometry/TrianglePointCounter.py"] = ("三角形内の点数", "三角形の内部", "点数え上げ")
CLASS_DETAILS_BY_SYMBOL[("geometry/TrianglePointCounter.py", "TrianglePointCounter")] = {
    "description": "固定した点集合について、候補点から選んだ3点で作る三角形の内部にある点数を答える。辺上・頂点上の点は含めない。",
    "argumentDescriptions": {
        "vertices": "三角形の頂点候補の(x, y)列。座標は整数。各要素をコピーする。重複可。",
        "points": "数える対象の(x, y)列。座標は整数。同じ座標が複数回現れたら、その個数分数える。",
    },
    "constructorCreates": "頂点候補と点数の前計算表を保持する。count(a, b, c)へ候補点の添字3つを渡すと、三角形の内部にあるpointsの要素数を取得できる。構築後の点の追加・移動には対応しない。",
}
API_DETAILS_BY_SYMBOL[("geometry/TrianglePointCounter.py", "TrianglePointCounter", "count")] = {
    "description": "vertices[a]・vertices[b]・vertices[c]を頂点とする三角形の内部にあるpointsの要素を数える。",
    "argumentDescriptions": {
        "a": "verticesの添字。3頂点の順序は任意で、同じ添字を複数回指定してもよい。",
        "b": "verticesの添字。",
        "c": "verticesの添字。",
    },
    "returnFormat": "int",
    "returnDescription": "三角形の内部にある点の個数。辺上・頂点上の点は除く。同じ座標の対象点は重複回数分数える。3頂点が一直線上なら0。存在しない候補点の添字はIndexError。",
}
COMPLEXITY_BY_MODULE["geometry/TrianglePointCounter.py"] = {
    "TrianglePointCounter": "O((N+1)(N+M) log(N+M+2))時間、O(N²+M)追加メモリ。Nは頂点候補数、Mは対象点数。座標の四則演算・比較をO(1)とする",
    "count": "O(1)時間・追加メモリ。座標の四則演算・比較をO(1)とする",
}
SEARCH_TERMS_BY_MODULE["arithmetic_convolution/MultiplicativeConvolutionModPowerOfTwo.py"] = ("2冪法の乗法畳み込み", "2進付値", "積の剰余ごとの集計")
API_DETAILS_BY_SYMBOL[("arithmetic_convolution/MultiplicativeConvolutionModPowerOfTwo.py", None, "multiplicative_convolution_pow2")] = {
    "description": "添字の積をLで割った余りごとに係数の積を集計する。Lは入力列の長さで2の冪。係数の法は998244353固定。",
    "argumentDescriptions": {
        "first": "長さL=2^Nの整数列。1≤L≤2^25。first[i]は剰余iの重み・出現回数。負数も998244353で正規化する。",
        "second": "firstと同じ長さの整数列。入力2列は変更しない。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "長さLの新しいlist。result[k]は添字i*jの余りがkとなる組についてfirst[i]*second[j]を合計し、998244353で割った余り。各要素は0以上998244353未満。k=0への寄与も含む。",
}
COMPLEXITY_BY_MODULE["arithmetic_convolution/MultiplicativeConvolutionModPowerOfTwo.py"] = {
    "multiplicative_convolution_pow2": "O(L log(L+1))時間、O(L)追加メモリ。Lは入力列の長さ",
}
SEARCH_TERMS_BY_MODULE["number_theory/BigIntegerMultiplication.py"] = ("多倍長整数", "巨大整数", "筆算")
SEARCH_TERMS_BY_MODULE["number_theory/BigIntegerDivision.py"] = ("多倍長整数", "巨大整数", "商と余り", "筆算")
COMPLEXITY_BY_MODULE["number_theory/BigIntegerDivision.py"] = {
    "divide_hex": "O(D(N)+N) 時間、O(N) 追加領域。N は入力の合計桁数、D(N) は O(N) bit の整数除算時間。",
    "divide_decimal": "O((D(N)+M(N)+N) log(N+1)) 時間、O(N) 追加領域。N は入力の合計桁数、D(N) と M(N) は O(N) bit の整数除算時間と整数乗算時間。除数が512桁以内なら O(N) 時間。",
}
for _name, _radix in (("divide_decimal", "10進"), ("divide_hex", "16進")):
    API_DETAILS_BY_SYMBOL[("number_theory/BigIntegerDivision.py", None, _name)] = {
        "description": f"{_radix}の文字列を割り、商と余りを同じ進数の文字列で返す。",
        "argumentDescriptions": {
            "first": f"被除数を表す{_radix}のstr。ASCII数字と先頭の+・-を許す。" + ("a〜f・A〜Fも可。" if _radix == "16進" else "") + "先頭0は許すが、空白・_・0x・全角数字は不可。",
            "second": "0でない除数。firstと同じ型・形式。0ならZeroDivisionError。",
            "trunc": "True なら商を0方向に丸める。False なら Python の divmod と同じ切り下げ。"
        },
        "returnFormat": "tuple[str, str]",
        "returnDescription": f"(商, 余り) の順。どちらも{_radix}の文字列。商は既定で負の無限大方向、trunc=True なら0方向に丸める。余分な先頭0や + は付けず、ゼロは '0'。" + ("英字は大文字。" if _radix == "16進" else ""),
        "returnParts": [
            {"name": "商", "format": "str", "description": "first を second で割り、指定した向きに丸めた整数。"},
            {"name": "余り", "format": "str", "description": "被除数 − 商 × 除数。絶対値は除数の絶対値未満。0以外なら既定では除数と同符号、trunc=True では被除数と同符号。"},
        ],
    }
COMPLEXITY_BY_MODULE["number_theory/BigIntegerMultiplication.py"] = {
    "multiply_decimal": "O(N log(N+1)) 時間、O(N) 追加領域。N は入力の合計桁数。片方が300桁以内なら O(N) 時間。",
    "multiply_hex": "O(N log(N+1)) 時間、O(N) 追加領域。N は入力の合計桁数。片方が240桁以内なら O(N) 時間。",
}
for _name, _base, _digits, _output in (
    ("multiply_decimal", "10進", "0〜9", "10進"),
    ("multiply_hex", "16進", "0〜9・a〜f・A〜F", "大文字の16進"),
):
    API_DETAILS_BY_SYMBOL[("number_theory/BigIntegerMultiplication.py", None, _name)] = {
        "description": f"符号付き{_base}文字列同士を乗算する。大きな入力は桁を分割して整数の畳み込みで処理し、浮動小数点は使わない。",
        "argumentDescriptions": {
            "first": f"整数を表すstr。使用できる数字は{_digits}。先頭の+・-と先頭0を許す。空文字列・空白・桁区切り・0x接頭辞は不可。",
            "second": "firstと同じ形式のstr。入力文字列は変更しない。",
        },
        "returnFormat": "str",
        "returnDescription": f"2整数の積を表す{_output}文字列。先頭0と+は付けず、負の積だけ先頭に-を付ける。積が0なら必ず'0'。入力の形式が不正ならValueError。",
    }
SEARCH_TERMS_BY_MODULE["graph_enumeration/EulerianCircuits.py"] = ("オイラー閉路", "BEST定理")
COMPLEXITY_BY_MODULE["number_theory/DecimalAddition.py"] = {
    "add_decimal": "O(L)時間・追加領域。Lは2入力の総文字数。",
}
COMPLEXITY_BY_MODULE["graph_enumeration/EulerianCircuits.py"] = {
    "count_eulerian_circuits": "O(N + M + K³ + K log mod)時間、O(N + M + K²)追加領域。Kは辺を持つ頂点数、Nは全頂点数、Mは辺数。剰余演算をO(1)として数える。",
}
API_DETAILS_BY_SYMBOL.update({
    ("number_theory/DecimalAddition.py", None, "add_decimal"): {
        "description": "2つの符号付き10進文字列を、整数全体への変換を避けて加算する。",
        "argumentDescriptions": {
            "first": "符号付き10進整数のstr。先頭の+・-とASCII数字を使える。先頭の0も可。",
            "second": "もう一方の符号付き10進整数のstr。firstと同じ形式。",
        },
        "returnFormat": "str",
        "returnDescription": "2入力の和を表す10進文字列。先頭の余分な0や+は付けず、負数だけに-を付ける。ゼロは常に\"0\"。形式が不正ならValueError。",
    },
    ("graph_enumeration/EulerianCircuits.py", None, "count_eulerian_circuits"): {
        "description": "有向グラフの全辺を一度ずつ使う閉路を数える。並行辺は区別し、辺順の巡回シフトは同一視する。",
        "argumentDescriptions": {
            "n": "頂点数。辺のない孤立頂点を含めてよい。",
            "edges": "(出発頂点, 到着頂点)を並べたiterable。並行辺・自己ループも1本ずつ並べる。",
            "mod": "個数を求める法。素数を指定する。素数判定は行わない。",
        },
        "returnFormat": "int",
        "returnDescription": "巡回シフトを同一視したオイラー閉路数をmodで割った余り。1本の辺を先頭に固定した数と等しい。閉路が存在しない場合と辺が1本もない場合は0。孤立頂点は数に影響しない。",
    },
})
COMPLEXITY_BY_MODULE["linear_algebra/Adjugate.py"] = {
    "adjugate": "O(N³ + N log mod)時間、O(N²)領域。Nは行列の行数。整数四則演算をO(1)として数える。",
}
API_DETAILS_BY_SYMBOL[("linear_algebra/Adjugate.py", None, "adjugate")] = {
    "description": "余因子を転置して並べた行列を求める。特異行列にも対応し、入力を変更しない。",
    "argumentDescriptions": {
        "matrix": "N×Nの整数行列を行ごとのlistで渡す。負数やmod以上の要素も可。",
        "mod": "計算の法。素数を指定する。素数判定は行わない。",
    },
    "returnFormat": "list[list[int]]",
    "returnDescription": "N×Nの行列。result[i][j]は入力のj行目とi列目を除いた小行列の行列式に(-1)^(i+j)を掛け、modで剰余を取った値。空行列なら[]、1×1なら[[1]]。階数N−2以下なら零行列。",
}
SEARCH_TERMS_BY_MODULE["combinatorics/StirlingNumberQuery.py"] = ("スターリング数", "集合分割", "下降階乗", "小さい素数")
COMPLEXITY_BY_MODULE["combinatorics/StirlingNumberQuery.py"] = {
    "StirlingNumberQuery": "O(p)時間・領域。pはprime。階乗・逆階乗だけを前計算する。",
    "first_kind": "O(1 + log_p(n+1))時間、O(1)追加領域。ただし第一種の表が必要になった最初の呼び出しではO(p²)時間・領域。pはprime。整数の四則演算をO(1)として数える。",
    "second_kind": "O(1 + log_p(n+1))時間、O(1)追加領域。ただし第二種の表が必要になった最初の呼び出しではO(p²)時間・領域。pはprime。整数の四則演算をO(1)として数える。",
    "__repr__": "O(1)時間・領域。pは65535以下。",
}
CLASS_DETAILS_BY_SYMBOL[("combinatorics/StirlingNumberQuery.py", "StirlingNumberQuery")] = {
    "description": "小さい素数を法に、巨大なn・kのStirling数を繰り返し求める。第一種は符号付き。",
    "constructorCreates": "first_kind(n, k)で符号付き第一種、second_kind(n, k)で第二種の剰余を取得できる。それぞれの表は必要になったときに一度だけ作り、使わない種類の表は保持しない。",
    "argumentDescriptions": {
        "prime": "2以上65535以下の素数。Stirling表の構築はO(prime²)なので数千程度を想定。範囲外・合成数ならValueError。",
    },
}
API_DETAILS_BY_SYMBOL[("combinatorics/StirlingNumberQuery.py", "StirlingNumberQuery", "first_kind")] = {
    "description": "下降階乗x(x−1)…(x−n+1)を展開したときのx^kの係数を求める。符号付き第一種のStirling数。",
    "argumentDescriptions": {
        "n": "下降階乗の次数。非負整数。負数なら0を返す。",
        "k": "係数を読む次数。k<0またはk>nなら0を返す。",
    },
    "returnFormat": "int",
    "returnDescription": "係数をprimeで割った余り。0以上prime未満。負の係数も非負の剰余で返す。n=k=0なら1、n>0かつk=0なら0。",
}
API_DETAILS_BY_SYMBOL[("combinatorics/StirlingNumberQuery.py", "StirlingNumberQuery", "second_kind")] = {
    "description": "n個の区別できる要素をk個の空でないグループへ分ける個数を求める。グループの順序は区別しない。",
    "argumentDescriptions": {
        "n": "分ける要素数。非負整数。負数なら0を返す。",
        "k": "グループ数。k<0またはk>nなら0を返す。",
    },
    "returnFormat": "int",
    "returnDescription": "分け方の個数をprimeで割った余り。0以上prime未満。n=k=0なら1、n>0かつk=0なら0。",
}
API_DETAILS_BY_SYMBOL[("combinatorics/StirlingNumberQuery.py", "StirlingNumberQuery", "__repr__")] = {
    "description": "型名と法を表示する。前計算表は展開しない。",
    "returnFormat": "str",
    "returnDescription": "StirlingNumberQuery(prime=7)の形式の文字列。",
}

COMPLEXITY_BY_MODULE["polynomial/NewtonBasis998.py"] = {
    "to_newton": "O(N log² N)。Nは係数列の長さ。追加メモリ O(N log N)",
    "from_newton": "O(N log² N)。Nは係数列の長さ。追加メモリ O(N log N)",
}
COMPLEXITY_BY_MODULE["tree/TreeDistanceFrequency.py"] = {
    "tree_distance_counts": "O(N log² N)。Nは頂点数。追加メモリ O(N)",
}
API_DETAILS_BY_SYMBOL[("tree/TreeDistanceFrequency.py", None, "tree_distance_counts")] = {
    "description": "重みなし木の頂点対を、順序を区別せず距離ごとに数える。modを取らない正確な整数で返す。",
    "argumentDescriptions": {
        "tree": "無向木の隣接リスト。tree[v]はvに隣接する頂点番号の列。各辺は両側へ入れる。空の木も可。",
        "include_same": "Trueなら自分自身との頂点対も数え、result[0]を頂点数にする。Falseならresult[0]は0。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "result[d]が距離dの頂点対数。非空の木では長さが直径+1で、それ以上の距離の0は省く。空の木なら[]。1頂点なら[0]、include_same=Trueなら[1]。",
}
API_DETAILS_BY_SYMBOL[("polynomial/NewtonBasis998.py", None, "to_newton")] = {
    "description": "通常の昇べき順の多項式を、点列の順で定まるNewton基底へ変換する。法は998244353。",
    "argumentDescriptions": {
        "polynomial": "polynomial[i]がxのi乗の係数。負数や法以上の整数も剰余に直す。",
        "points": "polynomialと同じ長さの点列。基底B_i(x)=∏_{j<i}(x−points[j])を定める。重複可。最後の点は結果に影響しない。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "result[i]がB_iの係数。長さはpolynomialと同じで、末尾の0も保持する。係数は0以上998244353未満。空入力なら[]。",
}
API_DETAILS_BY_SYMBOL[("polynomial/NewtonBasis998.py", None, "from_newton")] = {
    "description": "点列で定まるNewton基底の係数を、通常の昇べき順の多項式係数へ戻す。法は998244353。",
    "argumentDescriptions": {
        "coefficients": "coefficients[i]が基底B_i(x)=∏_{j<i}(x−points[j])に掛かる係数。",
        "points": "coefficientsと同じ長さの点列。重複可。最後の点は結果に影響しない。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "result[i]が通常の多項式のi次の係数。長さはcoefficientsと同じで、末尾の0も保持する。係数は0以上998244353未満。空入力なら[]。",
}

COMPLEXITY_BY_MODULE["graph_spanning/MinimumCostArborescence.py"] = {
    "minimum_cost_arborescence": "O((V + E) log(V + E))。Vは頂点数、Eは辺数。追加メモリ O(V + E)",
}
API_DETAILS_BY_SYMBOL[("graph_spanning/MinimumCostArborescence.py", None, "minimum_cost_arborescence")] = {
    "description": "rootから全頂点へ到達する有向全域木を、辺の費用の合計が最小になるように選ぶ。負辺と多重辺も扱える。",
    "argumentDescriptions": {
        "n": "頂点数。0なら(0, [])を返す。",
        "root": "全頂点への出発点にする頂点。非空のグラフでは0以上n未満。",
        "edges": "(始点, 終点, 費用)のlist。自己ループは選ばない。入力は変更しない。",
    },
    "returnFormat": "tuple[int, list[int]] | None",
    "returnDescription": "(最小費用, 採用した辺番号の昇順list)。辺番号は入力edgesの添字で、非空のグラフではn-1個。rootから到達できない頂点があればNone。",
    "returnParts": [
        {"name": "cost", "format": "int", "description": "採用した辺の費用の合計。"},
        {"name": "edge_ids", "format": "list[int]", "description": "edgesの添字を昇順に並べたもの。親頂点の配列ではない。"},
    ],
}
COMPLEXITY_BY_MODULE.setdefault("prime/Sieve.py", {}).update({
    "prime_sieve": "O(N log log N)。Nはlimit。追加メモリ O(√N + B + K)、Kは素数の個数、B=max(262144, floor(√N))",
    "enumerate_primes": "O(N log log N)。Nはlimit。追加メモリ O(√N + B + K)、Kは返す素数の個数、B=max(262144, floor(√N))",
    "LinearSieve": "O(N)時間・メモリ。Nはlimit",
    "is_prime": "O(1)",
    "factor_count": "O(log value)。素因数の個数だけ除算する",
    "prime_count": "O(N^(3/4) / log N)時間、O(√N)メモリ。Nはnumber。整数演算をO(1)として数える",
    "count_square_free": "O(N^(2/5) log log N)時間、O(N^(2/5))メモリ。Nはnumber。整数演算をO(1)として数える",
    "sum_totient": "O(N^(2/3) log log N)時間、O(N^(2/3))メモリ。Nはlimit。整数演算をO(1)として数える",
})
API_DETAILS_BY_SYMBOL[("prime/Sieve.py", None, "prime_sieve")] = {
    "description": "limit以下の素数をすべて列挙する。最小素因数・Möbius・φの表は作らない。",
    "argumentDescriptions": {"limit": "含める上限。0以上の整数。"},
    "returnFormat": "list[int]",
    "returnDescription": "limit以下の素数を昇順に並べたlist。limitが2未満なら[]。",
}
API_DETAILS_BY_SYMBOL[("prime/Sieve.py", None, "enumerate_primes")] = {
    "description": "上限以下の素数の総数と、素数列を指定間隔で間引いた値を返す。返さない素数のlistは保持しない。",
    "argumentDescriptions": {
        "limit": "含める上限。0以上の整数。",
        "step": "素数の番号の間隔。正の整数。整数値の間隔ではない。",
        "offset": "最初に取り出す素数の番号。0以上step未満。素数列は2, 3, 5, ...。",
    },
    "returnFormat": "tuple[int, list[int]]",
    "returnDescription": "(上限以下の素数の総数, selected)。selected[i]はoffset+step*i番目の素数で、limit以下のものだけ昇順に並ぶ。limitが2未満なら(0, [])。",
    "returnParts": [
        {"name": "count", "format": "int", "description": "間引く前の素数の総数。"},
        {"name": "selected", "format": "list[int]", "description": "offset番目からstep個おきに選んだ、limit以下の素数。"},
    ],
}
CLASS_DETAILS_BY_SYMBOL[("prime/Sieve.py", "LinearSieve")] = {
    "description": "上限以下の整数について、最小素因数・Möbius関数・φ関数を前計算する。",
    "argumentDescriptions": {"limit": "表に含める上限。0以上の整数。"},
    "constructorCreates": "primesに素数の昇順list、least_primeに各整数の最小素因数、mobiusとphiに各関数の値を持つ。factor_countで範囲内の整数を素因数分解できる。各表の長さはlimit+1。",
}
API_DETAILS_BY_SYMBOL[("prime/Sieve.py", "LinearSieve", "is_prime")] = {
    "description": "前計算範囲内でvalueが素数か判定する。",
    "argumentDescriptions": {"value": "調べる整数。2未満またはlimitより大きければFalse。"},
    "returnFormat": "bool",
    "returnDescription": "2以上limit以下の素数ならTrue。それ以外はFalse。",
}
API_DETAILS_BY_SYMBOL[("prime/Sieve.py", "LinearSieve", "factor_count")].update({
    "argumentDescriptions": {"value": "1以上limit以下の整数。範囲外ならValueError。"},
    "returnDescription": "(素因数, 指数)のtupleを、素因数の昇順に並べたlist。value=1なら[]。",
})
API_DETAILS_BY_SYMBOL[("prime/Sieve.py", None, "prime_count")] = {
    "description": "number以下の素数の個数を、全素数を列挙せずに求める。",
    "argumentDescriptions": {"number": "含める上限。2未満なら0を返す。"},
    "returnFormat": "int",
    "returnDescription": "2以上number以下にある素数の個数。剰余は取らない。",
}
API_DETAILS_BY_SYMBOL[("prime/Sieve.py", None, "count_square_free")] = {
    "description": "1以上number以下の、1以外の平方数を因子に持たない整数を数える。",
    "argumentDescriptions": {"number": "含める上限。0以下なら0を返す。"},
    "returnFormat": "int",
    "returnDescription": "平方因子を持たない正の整数の個数。number>=1では1も数える。剰余は取らない。",
}
API_DETAILS_BY_SYMBOL[("prime/Sieve.py", None, "sum_totient")] = {
    "description": "1からlimitまでのφ関数の値を合計する。φ(i)は1以上i以下でiと互いに素な整数の個数。",
    "argumentDescriptions": {
        "limit": "含める上限。0以下なら0を返す。",
        "mod": "正の整数を指定すると、その余りを返す。Noneなら剰余を取らない。合成数でもよい。",
    },
    "returnFormat": "int",
    "returnDescription": "φ(1)+φ(2)+...+φ(limit)。φ(1)=1とする。mod=Noneなら整数の総和、指定時は0以上mod未満の余り。",
}
API_DETAILS_BY_SYMBOL[("number_theory/MultiplicativeFunctions.py", None, "sum_totient_fast")] = dict(
    API_DETAILS_BY_SYMBOL[("prime/Sieve.py", None, "sum_totient")]
)
COMPLEXITY_BY_MODULE.setdefault("number_theory/MultiplicativeFunctions.py", {})["sum_totient_fast"] = (
    COMPLEXITY_BY_MODULE["prime/Sieve.py"]["sum_totient"]
)

COMPLEXITY_BY_MODULE["segment_tree/PersistentRangeAffineRangeSum.py"] = {
    "PersistentRangeAffineRangeSum": "O(N+1)時間・メモリ。Nはvaluesの長さ",
    "apply": "O(log(N+2))時間・追加メモリ。Nは配列長",
    "copy": "O(log(N+2))時間・追加メモリ。Nは配列長",
    "prod": "O(log(N+2))時間・作業メモリ。ノードを追加しない",
    "get": "O(log(N+2))時間・作業メモリ。ノードを追加しない",
    "tolist": "O(N+1)時間・追加メモリ。Nは配列長",
    "__len__": "O(1)",
    "__str__": "O(N+1)時間・追加メモリ。Nは配列長",
    "__repr__": "O(N+1)時間・追加メモリ。Nは配列長",
}
SEARCH_TERMS_BY_MODULE["segment_tree/PersistentRangeAffineRangeSum.py"] = (
    "永続セグ木", "履歴", "区間コピー", "区間代入", "区間加算",
)
CLASS_DETAILS_BY_SYMBOL[("segment_tree/PersistentRangeAffineRangeSum.py", "PersistentRangeAffineRangeSum")] = {
    "description": "過去の版を残しながら、整数配列の区間更新・別の版からの区間コピー・区間和を処理する。",
    "argumentDescriptions": {
        "values": "初期値のiterable。コピーして各値をmodで正規化する。空でもよい。",
        "mod": "正の整数。すべての値と区間和はこの剰余で扱う。合成数でもよい。",
    },
    "constructorCreates": "valuesを版0として保持する。apply・copyで新しい版を作り、prod・get・tolistで任意の版の内容を取得できる。",
}
for _method, _description in (
    ("apply", "指定版の半開区間[left, right)の各値xをmultiplier*x+addendへ変換し、新しい版を作る。元の版は変更しない。"),
    ("copy", "指定版の半開区間[left, right)をsource版の同じ位置の値で置き換え、新しい版を作る。両方の元の版は変更しない。"),
):
    API_DETAILS_BY_SYMBOL[("segment_tree/PersistentRangeAffineRangeSum.py", "PersistentRangeAffineRangeSum", _method)] = {
        "description": _description,
        "argumentDescriptions": {
            "left": "対象の半開区間[left, right)の左端。",
            "right": "対象の半開区間[left, right)の右端。0≤left≤right≤配列長。",
            "version": "更新元の版番号。0が初期状態。省略または-1なら最後に作った版。",
            **({"multiplier": "各要素に掛ける整数。0なら区間代入になる。", "addend": "掛け算のあとに各要素へ足す整数。"}
               if _method == "apply" else {"source": "コピー元の版番号。同じinstanceの版を指定する。"}),
        },
        "returnFormat": "int",
        "returnDescription": "作成した版の番号。prod・get・tolistのversionへ渡せる。空区間や同じ値への更新でも新しい版番号を返す。",
    }
API_DETAILS_BY_SYMBOL[("segment_tree/PersistentRangeAffineRangeSum.py", "PersistentRangeAffineRangeSum", "prod")] = {
    "description": "指定版の半開区間[left, right)の要素を合計する。履歴や値は変更しない。",
    "argumentDescriptions": {
        "left": "対象の半開区間[left, right)の左端。",
        "right": "対象の半開区間[left, right)の右端。0≤left≤right≤配列長。",
        "version": "読む版番号。0が初期状態。省略または-1なら最後に作った版。",
    },
    "returnFormat": "int",
    "returnDescription": "指定版のa[left]+...+a[right-1]をmodで割った余り。空区間なら0。版番号ではない。",
}
API_DETAILS_BY_SYMBOL[("segment_tree/PersistentRangeAffineRangeSum.py", "PersistentRangeAffineRangeSum", "get")] = {
    "description": "指定版のindex番目の値を取得する。",
    "argumentDescriptions": {"version": "読む版番号。省略または-1なら最後に作った版。"},
    "returnFormat": "int",
    "returnDescription": "指定版のa[index]。0以上mod未満。履歴や値は変更しない。",
}
API_DETAILS_BY_SYMBOL[("segment_tree/PersistentRangeAffineRangeSum.py", "PersistentRangeAffineRangeSum", "tolist")] = {
    "description": "指定版の配列を添字順に列挙する。",
    "argumentDescriptions": {"version": "読む版番号。省略または-1なら最後に作った版。"},
    "returnFormat": "list[int]",
    "returnDescription": "長さNの新しいlist。result[i]は指定版のa[i]で、0以上mod未満。返したlistを変更しても木には影響しない。",
}

COMPLEXITY_BY_MODULE["graph_spanning/MinimumDiameterSpanningTree.py"] = {
    "minimum_diameter_spanning_tree": "O(V(V + E) log(V + E))時間、追加メモリ O(V² + E)。Vは頂点数、Eは辺数。整数演算をO(1)として数える",
}
SEARCH_TERMS_BY_MODULE["graph_spanning/MinimumDiameterSpanningTree.py"] = ("最小直径全域木", "絶対中心")
API_DETAILS_BY_SYMBOL[("graph_spanning/MinimumDiameterSpanningTree.py", None, "minimum_diameter_spanning_tree")] = {
    "description": "非負重みの無向グラフから、頂点間距離の最大値が最小になる全域木を選ぶ。辺の重みの合計を最小にする最小全域木とは異なる。",
    "argumentDescriptions": {
        "n": "頂点数。0以上。",
        "edges": "(u, v, weight)の辺リスト。weightは0以上の整数。多重辺可、自己ループは選ばない。入力は変更しない。",
    },
    "returnFormat": "tuple[int, list[int]] | None",
    "returnDescription": "(最小直径, 採用した入力辺番号の昇順list)。辺番号はedgesの添字。非連結ならNone。頂点数0または1なら(0, [])。",
    "returnParts": [
        {"name": "diameter", "format": "int", "description": "選んだ木で最も遠い2頂点の距離。距離は経路上の辺の重みの合計。"},
        {"name": "edge_ids", "format": "list[int]", "description": "採用したedgesの添字を昇順に並べたもの。非空のグラフではn-1個。親頂点の配列ではない。"},
    ],
}

_sortable_module = "sequence_structure/SortableArray.py"
SEARCH_TERMS_BY_MODULE[_sortable_module] = ("区間ソート", "区間合成", "range sort", "sortable segment tree")
CLASS_DETAILS_BY_SYMBOL[(_sortable_module, "SortableArray")] = {
    "description": "相異なる整数キーと値の配列を保持し、区間ソート・1要素の置換・現在の配列順での区間積を処理する。",
    "argumentDescriptions": {
        "op": "結合則を満たすop(left_value, right_value)。現在の配列で左にある値を先に渡す。引数を変更しないこと。交換則は不要。",
        "identity": "opの左右の単位元。空区間の積にも使う。",
        "items": "現在の配列順の(key, value)のiterable。keyは相異なる整数。空でもよい。値は浅くコピーする。",
    },
    "constructorCreates": "itemsの順序を保持する。sortでキー順に並べ替え、setで現在位置の要素を置換し、get・prod・tolistで内容を取得できる。",
}
COMPLEXITY_BY_MODULE[_sortable_module] = {
    "SortableArray": "O(N)時間・O(N)個の要素と集約値。opと値の保持をO(1)とする",
    "get": "期待O(log(N+2))時間",
    "set": "期待O(T log(N+2))時間。Tはopの1回の時間",
    "prod": "期待O(T log(N+2))時間。Tはopの1回の時間",
    "sort": "1回は期待O(T(L log(L+2)+K log(N+2)))。Lは区間長、Kは統合するソート済み区間数。構築後Q操作全体では期待O(T(N+Q) log²(N+2))。Tはopの1回の時間",
    "all_prod": "O(1)時間",
    "tolist": "O(N)時間・追加O(N)個の組",
    "__len__": "O(1)時間",
    "__str__": "O(N+S)時間。Sは各キーと値を文字列化する合計時間",
    "__repr__": "O(N+S)時間。Sは各キーと値を文字列化する合計時間",
}
for _method, _description, _format, _returns in (
    ("get", "現在位置indexのキーと値を取得する。", "tuple[int, object]", "(key, value)。現在のindex番目にある整数キーと対応する値。ソート前の添字ではない。"),
    ("set", "現在位置indexのキーと値を置き換える。他の要素とキーを重複させない。", "None", "値を返さない。index番目だけが(key, value)になる。自動で配列全体をソートしない。"),
    ("sort", "半開区間[left, right)をキーの昇順、reverse=Trueなら降順に並べ替える。値もキーと一緒に移動する。", "None", "値を返さない。指定区間の要素の順序を変更する。区間外は変わらない。"),
    ("prod", "半開区間[left, right)の値を現在の左から右への順序で集約する。", "object", "値だけをopで左から順に畳み込んだ結果。キーは集約しない。空区間ならidentity。"),
    ("all_prod", "現在の配列全体の値を左から右への順序で集約した結果を取得する。", "object", "prod(0, N)と同じ値。空配列ならidentity。"),
    ("tolist", "現在の配列順でキーと値を列挙する。", "list[tuple[int, object]]", "長さNの新しいlist。result[i]は現在位置iの(key, value)。要素の値そのものは複製しない。"),
    ("__len__", "配列の要素数を返す。", "int", "構築時の要素数N。ソートと置換では変わらない。"),
    ("__str__", "現在の配列順でキーと値を文字列にする。", "str", "tolist()と同じ内容のlist表記。内部の木や配列は変更しない。"),
    ("__repr__", "現在の配列順の内容を型名付きで文字列にする。", "str", "SortableArray([...])の形式の文字列。[...]は現在順の(key, value)のlist。"),
):
    API_DETAILS_BY_SYMBOL[(_sortable_module, "SortableArray", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": ({"left": "半開区間[left, right)の左端。", "right": "右端を含まない。0≤left≤right≤N。"}
                                 if _method in ("prod", "sort") else {})
                                | ({"index": "ソート後の現在位置。0≤index<N。"} if _method in ("get", "set") else {})
                                | ({"key": "置換後の整数キー。他の要素と重複するとValueError。", "value": "キーと一緒に保持し、opで集約する値。"} if _method == "set" else {})
                                | ({"reverse": "Falseならキー昇順、Trueなら降順。"} if _method == "sort" else {}),
    }

_convolution64_module = "convolution/Convolution64.py"
SEARCH_TERMS_BY_MODULE[_convolution64_module] = ("64bit畳み込み", "unsigned long long", "mod 2^64", "整数畳み込み")
COMPLEXITY_BY_MODULE[_convolution64_module] = {
    "convolution_u64": "O(L log(L+2))時間・O(L)追加メモリ。L=len(first)+len(second)-1。短い側が32要素以下ならO(len(first)*len(second))時間。空入力はO(1)",
}
API_DETAILS_BY_SYMBOL[(_convolution64_module, None, "convolution_u64")] = {
    "description": "整数係数列2本を通常の積和で畳み込み、各係数の下位64bitを返す。",
    "argumentDescriptions": {
        "first": "昇べき順の整数係数列。負数や64bitを超える整数も2の64乗で正規化する。結果の長さが2の21乗を超えるとValueError。",
        "second": "もう一方の昇べき順の整数係数列。firstと同じ配列を渡す平方にも対応する。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "長さlen(first)+len(second)-1の新しいlist。result[k]はi+j=kとなるfirst[i]*second[j]の総和を2の64乗で割った余り。各要素は0以上2の64乗未満。片方でも空なら空list。末尾の0も残す。",
}

_factorial_queries_module = "combinatorics/FactorialQueries.py"
SEARCH_TERMS_BY_MODULE[_factorial_queries_module] = ("階乗", "大量階乗", "many factorials", "Wilsonの定理")
COMPLEXITY_BY_MODULE[_factorial_queries_module] = {
    "factorials": "O(K log(K+2)+Q log(Q+2)+min(A,Q B))時間・O(K+Q)メモリ。Qは問い合わせ数、AはWilson変換後の最大添字、Bは内部の区切り幅、K=max(B,floor(A/B))。小さいAはO(A+Q log(Q+2))時間・O(Q)メモリ",
}
API_DETAILS_BY_SYMBOL[(_factorial_queries_module, None, "factorials")] = {
    "description": "離れた添字の階乗を、区切りごとの積を共有してまとめて計算する。法は998244353固定。",
    "argumentDescriptions": {"indices": "非負整数のiterable。重複・未ソート・空の入力もよい。負の添字はValueError。法以上の添字には0を返す。"},
    "returnFormat": "list[int]",
    "returnDescription": "入力と同じ長さ・順番の新しいlist。result[i]はindices[i]!を998244353で割った余り。0!は1、法以上の添字は0。重複は残し、入力は変更しない。",
}

_path_sum_module = "tree/TreePathCompositeSum.py"
SEARCH_TERMS_BY_MODULE[_path_sum_module] = ("全方位合成和", "動的全方位DP", "一次関数", "dynamic rerooting")
CLASS_DETAILS_BY_SYMBOL[(_path_sum_module, "TreePathCompositeSum")] = {
    "description": "固定された木で頂点値と辺の一次関数を管理し、指定頂点へ全頂点の値を集めた総和を求める。",
    "argumentDescriptions": {
        "values": "頂点番号順の整数値。長さNは1以上。",
        "edges": "入力順の(u, v, b, c)のiterable。両方向にxをb*x+cへ写す辺。N−1本で連結な木を作る。",
        "mod": "1以上の整数。頂点値・係数・集計結果をこの法で扱う。素数でなくてもよい。",
    },
    "constructorCreates": "頂点値と辺の一次関数を保持する。set・set_edgeで置換し、query(root)で任意のrootへの合成和を取得できる。",
}
COMPLEXITY_BY_MODULE[_path_sum_module] = {
    "TreePathCompositeSum": "O(N log N)時間・O(N)個の整数。法での整数演算をO(1)とする",
    "set": "O(log N)時間",
    "set_edge": "O(log N)時間",
    "query": "O(log N)時間",
    "tolist": "O(N)時間・追加O(N)個の要素",
    "edges": "O(N)時間・追加O(N)個の組への参照",
    "__str__": "O(N+S)時間。Sは値と辺を文字列化する合計時間",
    "__repr__": "O(N+S)時間。Sは値と辺を文字列化する合計時間",
}
for _method, _description, _format, _returns, _arguments in (
    ("set", "1頂点の値を置き換える。", "None", "値を返さない。vertexの値だけをvalueをmodで割った余りへ変更する。", {"vertex": "更新する頂点。", "value": "置換後の整数値。負数も指定できる。"}),
    ("set_edge", "1辺の一次関数を両方向とも置き換える。", "None", "値を返さない。指定辺を通過する値の変換がb*x+cになる。辺の両端は変わらない。", {"edge": "構築時に渡したedgesの添字。", "b": "一次関数の乗算係数。0も指定できる。", "c": "一次関数の加算定数。"}),
    ("query", "各頂点からrootへ向かう通過順に辺の一次関数を適用し、得られた値を全頂点について足す。", "int", "合成後の値の総和をmodで割った余り。root自身の元の頂点値も1回含む。逆向きの辺でも逆関数は使わない。", {"root": "全頂点の値を集める先。問い合わせごとに変更できる。"}),
    ("tolist", "現在の頂点値を一覧にする。", "list[int]", "長さNの新しいlist。result[v]は現在の頂点vの値で、modで割った余り。", {}),
    ("edges", "現在の辺と一次関数を一覧にする。", "list[tuple[int, int, int, int]]", "構築時の辺の順番の新しいlist。各組は(u, v, b, c)。u・vは両端、b・cは現在の一次関数b*x+cの係数。", {}),
    ("__str__", "現在の頂点値と辺を文字列で表示する。", "str", "(values, edges)のtuple表記。頂点値は頂点番号順、辺は入力順。内部の状態は変わらない。", {}),
    ("__repr__", "現在の頂点値・辺・法を型名付きで表示する。", "str", "TreePathCompositeSum(values, edges, mod=...)の形式の文字列。", {}),
):
    API_DETAILS_BY_SYMBOL[(_path_sum_module, "TreePathCompositeSum", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": _arguments,
    }

_extreme_module = "graph_flow/ExtremeVertexSet.py"
SEARCH_TERMS_BY_MODULE[_extreme_module] = ("極集合", "極小カット候補", "extreme set")
COMPLEXITY_BY_MODULE[_extreme_module] = {
    "extreme_vertex_tree": "O(N(N+M) log(N+2))時間・O(N+M)追加メモリ。Nは頂点数、Mは入力辺数。整数演算をO(1)とする",
}
API_DETAILS_BY_SYMBOL[(_extreme_module, None, "extreme_vertex_tree")] = {
    "description": "非空の真部分集合より境界重みが必ず小さい頂点集合を、すべて部分木として含む二分木を作る。返る部分木には、この条件を満たさない集合も含む。",
    "argumentDescriptions": {
        "n": "元グラフの頂点数。1以上。",
        "edges": "(u, v, weight)のiterable。無向辺でweightは非負整数。多重辺は重みを足し、自己ループは無視する。非連結でもよい。入力は変更しない。",
    },
    "returnFormat": "tuple[list[tuple[int, ...]], list[int]]",
    "returnDescription": "(children, boundary)。どちらも長さ2*N-1。葉0..N-1が元頂点で、根は2*N-2。各部分木の葉集合をカットの片側とみなす。",
    "returnParts": [
        {"name": "children", "format": "list[tuple[int, ...]]", "description": "children[v]は子ノードIDのtuple。葉は()、内部ノードは2要素。子IDは親IDより小さい。"},
        {"name": "boundary", "format": "list[int]", "description": "boundary[v]は、vの部分木に属する元頂点と属さない元頂点を結ぶ辺重みの合計。根は0。"},
    ],
}

_star_cut_module = "graph_flow/DynamicStarMinCut.py"
SEARCH_TERMS_BY_MODULE[_star_cut_module] = ("動的全域最小カット", "星型辺更新", "中心の辺更新")
CLASS_DETAILS_BY_SYMBOL[(_star_cut_module, "DynamicStarMinCut")] = {
    "description": "固定された非負重み無向グラフに1個の中心を追加し、中心と各元頂点の辺だけを更新しながら全域最小カットを管理する。",
    "argumentDescriptions": {
        "n": "中心を除く元頂点数。1以上。",
        "edges": "元頂点同士の(u, v, weight)のiterable。無向辺でweightは非負整数。多重辺可、自己ループは無視する。これらの辺は構築後に変更できない。",
        "values": "中心から元頂点iへの辺重みをvalues[i]に入れた長さnの非負整数列。省略時はすべて0。入力をコピーする。",
    },
    "constructorCreates": "中心を含むn+1頂点のグラフのカット候補を保持する。setで中心の辺を置換し、min_cutで最小重み、cutで切り離す元頂点のlistを取得できる。",
}
COMPLEXITY_BY_MODULE[_star_cut_module] = {
    "DynamicStarMinCut": "O(N(N+M) log(N+2))時間・O(N+M)構築時メモリ、構築後はO(N)メモリ。Nは中心を除く頂点数、Mは固定辺数。整数演算をO(1)とする",
    "set": "O(log²(N+2))時間",
    "min_cut": "O(1)時間",
    "cut": "O(N)時間・O(N)追加メモリ",
    "tolist": "O(N)時間・O(N)追加メモリ",
    "__str__": "O(N+S)時間。Sは重みの文字列長の合計",
    "__repr__": "O(N+S)時間。Sは重みの文字列長の合計",
}
for _method, _description, _format, _returns in (
    ("set", "中心とvertexの間の辺をweightへ置換し、全域最小カットの重みを返す。", "int", "更新後の最小カット重み。中心を含まない側は1個以上の元頂点からなり、元頂点すべてを選ぶ場合も含む。"),
    ("min_cut", "現在の全域最小カットの重みを取得する。", "int", "グラフを空でない2集合へ分けるとき、集合間を横切る辺重みの最小合計。"),
    ("cut", "現在の最小カットを実現する、中心を含まない側の元頂点を取得する。", "list[int]", "空でない昇順の頂点番号list。このlistと、その補集合に中心を加えた側との境界重みがmin_cut()に一致する。最適解が複数なら1つを返す。"),
    ("tolist", "中心から元頂点への現在の辺重みを列挙する。", "list[int]", "長さNの新しいlist。result[i]は中心と元頂点iの辺重み。固定辺やカット候補の重みは含まない。"),
    ("__str__", "中心から元頂点への現在の辺重みを表示する。", "str", "tolist()と同じ内容のlist表記。状態は変更しない。"),
    ("__repr__", "中心から元頂点への現在の辺重みを型名付きで表示する。", "str", "DynamicStarMinCut([...])の形式。[...]は元頂点順の中心の辺重み。固定グラフを復元する表記ではない。"),
):
    API_DETAILS_BY_SYMBOL[(_star_cut_module, "DynamicStarMinCut", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": {"vertex": "中心に接続する元頂点。0≤vertex<N。", "weight": "置換後の非負整数重み。差分加算ではない。"} if _method == "set" else {},
    }

_mf_module = "number_theory/MultiplicativeFunctions.py"
CLASS_DETAILS_BY_SYMBOL[(_mf_module, "MultiplicativePrefixSum")] = {
    "description": "素数と素数冪の情報を使い、全整数を列挙せずに乗法的関数の総和を計算する。",
    "argumentDescriptions": {"limit": "総和の上限N。0以上。", "mod": "法を指定するとrunとprime_sum_tableの結果を余りにする。Noneなら整数・Fractionなどの通常の算術で計算する。正の法を使う。"},
    "constructorCreates": "sqrt(N)以下の素数と商集合の添字を保持する。prime_count_table・prime_sum_tableで素数の情報を作り、runで総和を求められる。構築だけでは集計表を計算しない。",
}
COMPLEXITY_BY_MODULE.setdefault(_mf_module, {}).update({
    "DirichletQuotientSeries": "O(sqrt(N))時間・メモリ。N=n",
    "DirichletQuotientSeries.index": "O(1)時間",
    "DirichletQuotientSeries.value": "O(1)時間",
    "DirichletQuotientSeries.__getitem__": "O(1)時間",
    "DirichletQuotientSeries.__setitem__": "O(1)回の算術演算",
    "DirichletQuotientSeries.prefix": "O(sqrt(N))回の算術演算・O(1)追加メモリ。N=n",
    "DirichletQuotientSeries.difference": "O(sqrt(N))回の算術演算・O(1)追加メモリ。N=n",
    "dirichlet_multiply": "O(N^(2/3))回の算術演算・O(sqrt(N))追加メモリ。N=first.n",
    "dirichlet_divide": "O(N^(2/3))回の算術演算と逆元計算1回・O(sqrt(N))追加メモリ。N=divisor.n",
    "mobius_values": "O(N)時間・メモリ。N=limit",
    "divisor_count_values": "O(N)回の算術演算・O(N)個の整数。N=limit",
    "divisor_sum_values": "O(N)回の算術演算・O(N)個の整数。N=limit",
    "totient_values": "O(N)時間・メモリ。N=limit",
    "EnumerateMultiplicativePrefixSum": "O(N^(3/4)(1+Tg)+sqrt(N)Th)時間・O(sqrt(N))メモリ。N=n、Tg・Thはprefix_g・prefix_hの1回の時間。算術演算をO(1)とする",
    "EnumerateMultiplicativePrefixSum.get": "O(1)時間",
    "MultiplicativePrefixSum": "O(sqrt(N) log log(N+3))時間・O(sqrt(N))メモリ。N=limit。整数演算をO(1)とする",
    "MultiplicativePrefixSum.index": "O(1)時間",
    "MultiplicativePrefixSum.prime_count_table": "O(N^(3/4)/log(N+2))時間・O(sqrt(N))追加メモリ。整数演算をO(1)とする",
    "MultiplicativePrefixSum.prime_sum_table": "O(N^(3/4)/log(N+2))回の算術演算・O(sqrt(N))追加メモリ。mod指定時は途中の集計値も法で減らす。mod=Noneでは整数の桁数にも依存する",
    "MultiplicativePrefixSum.run": "O((D+1)(T+1))時間・O(sqrt(N))追加メモリ。Dは2≤x≤Nのうちx×最大素因数(x)≤Nを満たす整数の個数、Tはprime_powerの1回の時間。算術演算をO(1)とする。素数の集計表の作成時間は含まない",
    "MultiplicativePrefixSum.min_25_sieve": "O(N^(3/4)(T+1)/log(N+2))時間・O(sqrt(N))追加メモリ。N=limit、Tはprime_powerの1回の時間。算術演算をO(1)とする",
})
for _method, _description, _returns in (
    ("prime_count_table", "商集合の各値以下にある素数の個数を集計する。", "長さengine.sizeの新しいlist。result[engine.index(x)]はx以下の素数の個数。mod指定時も個数をそのまま返す。0番は未使用、limit=0なら空list。"),
    ("prime_sum_table", "各商以下の素数pについてlinear*p+constantを合計する。引数なしなら素数の和。", "長さengine.sizeの新しいlist。result[engine.index(x)]はx以下の素数pに対するlinear*p+constantの合計。mod指定時はその余り。0番は未使用、limit=0なら空list。"),
):
    API_DETAILS_BY_SYMBOL[(_mf_module, "MultiplicativePrefixSum", _method)] = {
        "description": _description, "returnFormat": "list[int]", "returnDescription": _returns,
    }
API_DETAILS_BY_SYMBOL[(_mf_module, "MultiplicativePrefixSum", "prime_sum_table")]["argumentDescriptions"] = {
    "linear": "素数pに掛ける整数係数。0なら素数の個数にconstantを掛けた表を作る。",
    "constant": "各素数に対して加える整数。法指定時は個数と素数和の篩を共有して集計する。",
}

CLASS_DETAILS_BY_SYMBOL[(_mf_module, "DirichletQuotientSeries")] = {
    "description": "正整数Nを割って得られる異なる商の位置に、数列の累積和を保持する。数列は乗法的でなくてもよい。",
    "argumentDescriptions": {
        "n": "上限となる正整数N。",
        "values": "長さsizeの累積和の列。0番は0、残りは異なる商を昇順に並べた位置までの累積和。Noneなら全要素0。コピーして保持する。",
        "mod": "正の法。Noneなら通常の算術演算。除算を厳密に行うならFractionなどを使う。",
    },
    "constructorCreates": "dataに商ごとの累積和を保持する。value(i)で対応する商、index(x)でその添字を取得する。dirichlet_multiply・dirichlet_divideに渡せる。",
}
API_DETAILS_BY_SYMBOL[(_mf_module, None, "dirichlet_multiply")] = {
    "description": "2数列のDirichlet積について、各商の位置までの累積和を求める。入力は変更しない。",
    "argumentDescriptions": {
        "first": "fの累積和を持つDirichletQuotientSeries。data[0]=0。",
        "second": "gの累積和を持つDirichletQuotientSeries。firstと同じn・modを使い、data[0]=0とする。",
    },
    "returnFormat": "DirichletQuotientSeries",
    "returnDescription": r"新しいseries。`result.data[result.index(x)]`は$\sum_{ab\le x}f(a)g(b)$。0番は0、残りは商の昇順。法指定時はその余り。各整数での積の値ではなく累積和を返す。",
}
API_DETAILS_BY_SYMBOL[(_mf_module, None, "dirichlet_divide")] = {
    "description": "Dirichlet積h=f*gとfの累積和から、gの累積和を復元する。入力は変更しない。",
    "argumentDescriptions": {
        "convolution": "hの累積和を持つDirichletQuotientSeries。data[0]=0。",
        "divisor": "fの累積和を持つDirichletQuotientSeries。同じn・modを使う。f(1)=data[1]は逆数を取れる値。法指定時は法と互いに素である必要がある。",
    },
    "returnFormat": "DirichletQuotientSeries",
    "returnDescription": r"新しいseries。$h(n)=\sum_{ab=n}f(a)g(b)$を満たすgについて、`result.data[result.index(x)]`に$\sum_{i=1}^xg(i)$を持つ。0番は0、残りは商の昇順。法指定時はその余り。",
}

_traversal_module = "segment_tree/SegTreeTraversal.py"
SEARCH_TERMS_BY_MODULE[_traversal_module] = ("Keyboard", "ちょっと重いセグ木", "子孫参照マージ")
CLASS_DETAILS_BY_SYMBOL[(_traversal_module, "SegTreeTraversal")] = {
    "description": "左の部分木へ降りられる結合処理で配列を管理する。葉の配置・構築・更新・区間分割はclassが行い、利用側はmergeを1つ渡す。",
    "argumentDescriptions": {
        "merge": "`merge(data, left_node, right_value)`で左の区間と右の集約値を結合し、新しい集約値を返す。`data[left_node]`は左の集約値。左の子の番号はleft_nodeの2倍、右の子はその次の番号。right_valueはノード番号ではなく、子孫を参照できない値。dataと入力値を変更しない。",
        "identity": "空区間の集約値。余った葉と空区間のprodにも使う。同じobjectを共有するため、変更しない。",
        "values": "葉に置く初期値のiterable、またはidentityで埋める要素数。空でもよい。長さを持たないiterableだけ一度listへ変換する。",
        "storage": "省略するとlist。`storage(capacity, identity)`はidentityで初期化した長さcapacityの保存先を返す。整数添字による読書きとlenをO(1)で行えること。通常は指定不要。圧縮配列などを使いたい場合に指定する。",
    },
    "constructorCreates": "入力順の葉と内部の集約値を持つ。setで一点置換、getで現在値、prodで半開区間の集約、all_prodで全体の集約を取得できる。配列確保・構築・祖先の再計算を利用側で書く必要はない。",
}
COMPLEXITY_BY_MODULE[_traversal_module] = {
    "SegTreeTraversal": "O((N+1)(T+1))時間・O(N+1)個の保存値。Tはmergeの1回の最大時間。高さhでO(h+1)なら構築O(N+1)。保存値自体の大きさは別",
    "set": "O((T+1) log(N+1)+1)時間・O(1)追加領域。Tはmergeの1回の最大時間。高さhでO(h+1)ならO(log²(N+1)+1)。merge内を除く",
    "prod": "O((T+1) log(N+1)+1)時間・O(1)追加領域。Tはmergeの1回の最大時間。高さhでO(h+1)ならO(log²(N+1)+1)。merge内と返り値を除く",
    "get": "O(1)",
    "all_prod": "O(1)",
    "tolist": "O(N+1)時間・追加メモリ",
    "__len__": "O(1)",
    "__str__": "O(N+L)時間・追加メモリ。Lは値を文字列化した長さ",
    "__repr__": "O(N+L)時間・追加メモリ。Lは値を文字列化した長さ",
}
for _name, _description, _format, _returns, _arguments in (
    ("set", "葉を新しい値へ置き換え、祖先の集約値を更新する。", "None", "値は返さない。indexの葉と、それを含む内部ノードの値が変わる。", {"index": "変更する配列添字。0≤index<N。", "value": "その葉へ保存する新しい値。mergeで扱える形式。"}),
    ("get", "1要素の現在値を取得する。", "object", "index番の葉に保存された値。list保存時は深いコピーではない。", {"index": "取得する配列添字。0≤index<N。"}),
    ("prod", "半開区間[left, right)を元の並び順で結合する。", "object", "mergeが定める区間の集約値。区間を覆うノードを右から左へ結合する。空区間ではidentityそのもの。", {"left": "区間の左端を含む。0≤left≤right≤N。", "right": "区間の右端は含まない。"}),
    ("all_prod", "配列全体の集約値を取得する。", "object", "根に保存された全要素の集約値。空の木ではidentity。", {}),
    ("tolist", "現在の葉の値を入力順に一覧にする。", "list[object]", "長さNの新しいlist。result[i]はget(i)と同じ現在値。内部ノードや余った葉は含まない。要素自体は深いコピーではない。", {}),
    ("__len__", "配列の要素数を返す。", "int", "構築時の要素数N。余った葉は数えない。", {}),
    ("__str__", "現在の要素列を表示する。", "str", "tolist()の内容を文字列化したもの。木の状態は変えない。", {}),
    ("__repr__", "型名付きで現在の要素列を表示する。", "str", "SegTreeTraversal([...])の形式の文字列。内部ノードは表示しない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_traversal_module, "SegTreeTraversal", _name)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": _arguments,
    }

_rect_affine_module = "spatial_structure/RectangleAffineSum.py"
SEARCH_TERMS_BY_MODULE[_rect_affine_module] = ("矩形和", "矩形アフィン変換", "点の有効化", "KD tree", "二次元区間更新")
CLASS_DETAILS_BY_SYMBOL[(_rect_affine_module, "RectangleAffineSum")] = {
    "description": "登録済みの二次元点の重みを管理し、矩形への一次変換と矩形和、各点の有効化・無効化・置換を行う。",
    "argumentDescriptions": {
        "points": "入力順の(x, y, weight)のiterable。x・yは整数座標。weightは整数またはNone。Noneの点は無効で、同じ座標の点も別々に扱う。空でもよい。",
        "mod": "1以上の整数。重みと係数と集計結果をこの法で扱う。素数でなくてもよい。",
    },
    "constructorCreates": "全座標を固定して保持する。setで点の重みや有効状態を変え、applyで矩形内へ一次変換、sumで矩形和、getで1点の値を取得できる。",
}
COMPLEXITY_BY_MODULE[_rect_affine_module] = {
    "RectangleAffineSum": "O(N log(N+2))時間・O(N+1)個の整数。法での整数演算をO(1)とする",
    "get": "O(log(N+2))時間",
    "set": "O(log(N+2))時間。末端の定数個の点の更新を含む",
    "apply": "O(V+K)時間。Vは訪問ノード数、Kは境界にかかる末端で調べる点数。最悪O(N)、通常はO(sqrt N)程度が目安",
    "sum": "O(V+K)時間。Vは訪問ノード数、Kは境界にかかる末端で調べる点数。最悪O(N)、通常はO(sqrt N)程度が目安",
    "tolist": "O(N+1)時間・追加O(N+1)メモリ",
    "__str__": "O(N+S)時間。Sは重みを文字列化する合計時間",
    "__repr__": "O(N+S)時間。Sは座標と重みを文字列化する合計時間",
}
for _method, _description, _format, _returns, _arguments in (
    ("set", "入力順の1点の重みと有効状態を置き換える。", "None", "値を返さない。valueが整数ならその余りを持つ有効な点、Noneなら更新・集計の対象外になる。有効化以前の作用は反映しない。", {"index": "構築時に渡したpointsの添字。", "value": "新しい整数重み。Noneなら無効化する。"}),
    ("get", "入力順の1点の現在の重みを取得する。", "int | None", "有効な点ならmodで割った余りの整数。無効な点ならNone。", {"index": "構築時に渡したpointsの添字。"}),
    ("apply", "半開矩形[left, right)×[down, up)内の有効な点の重みをa*w+bへ変更する。", "None", "値を返さない。矩形内の有効な点だけが変化し、無効な点と矩形外の点は変わらない。", {"a": "既存の重みへ掛ける係数。0ならbへの置換になる。", "b": "掛けた後に加える定数。"}),
    ("sum", "半開矩形[left, right)×[down, up)内の有効な点の重みを合計する。", "int", "対象の重みの和をmodで割った余り。対象の点がなければ0。重複座標の点も1点ずつ含める。", {}),
    ("tolist", "現在の重みと有効状態を入力順で一覧にする。", "list[int | None]", "長さNの新しいlist。result[i]は入力順の点iの重みの余り、無効ならNone。座標や矩形和のlistではない。", {}),
    ("__str__", "現在の重みを入力順のlistとして表示する。", "str", "tolist()の内容の文字列。遅延更新を反映した値で、無効な点はNone。", {}),
    ("__repr__", "座標・現在の重み・法を型名付きで表示する。", "str", "RectangleAffineSum([(x, y, weight), ...], mod=...)の形式の文字列。点は入力順。", {}),
):
    API_DETAILS_BY_SYMBOL[(_rect_affine_module, "RectangleAffineSum", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": _arguments | ({
            "left": "x方向の左端を含む。", "right": "x方向の右端は含まない。left≤right。",
            "down": "y方向の下端を含む。", "up": "y方向の上端は含まない。down≤up。",
        } if _method in ("apply", "sum") else {}),
    }

_frobenius_module = "linear_algebra/Frobenius.py"
SEARCH_TERMS_BY_MODULE[_frobenius_module] = ("フロベニウス標準形", "高速行列累乗", "Krylov基底", "有理標準形", "行列等比級数", "累乗和")
CLASS_DETAILS_BY_SYMBOL[(_frobenius_module, "Frobenius")] = {
    "description": "素数modの行列の累乗・累乗和・多項式代入を、行列全体または列ベクトルへの作用として求める。",
    "argumentDescriptions": {
        "matrix": "N行N列の整数列。空行列・特異行列も可。行と列の順に保持し、入力は変更しない。",
        "mod": "素数の法。素数判定はしない。合成数modには非対応。",
        "seed": "基底選択用の乱数seed。整数なら再現可能、Noneなら毎回異なる選択。",
        "trials": "基底選択をやり直す最大回数。正整数。全試行の失敗時はArithmeticError。",
    },
    "constructorCreates": "入力行列Aと分解を保存する。pow(K)でAのK乗、sum(K)で0乗からK-1乗までの和、eval(c)で多項式の代入を求める。各methodの第2引数に列ベクトルを渡せば、その作用だけを取得する。同じ分解を繰り返し使える。",
}
COMPLEXITY_BY_MODULE[_frobenius_module] = {
    "Frobenius": "1試行O(N³)時間・O(N²)空間。T=trialsとして最悪O(TN³)時間。Nより十分大きい素数modでは期待O(N³)。法の算術をO(1)とする",
    "pow": "行列: O(N³+N² log(K+1))時間・O(N²)追加空間。ベクトル: O(N²(1+log(K+1)))時間・O(N)追加空間。K=exponent。K=0,1は行列O(N²)、ベクトルは順にO(N), O(N²)。行列側は基底を戻す行列積を含む",
    "sum": "行列: O(N³+N² log(K+1))時間・O(N²)追加空間。ベクトル: O(N²(1+log(K+1)))時間・O(N)追加空間。K=count。K=0,1は行列O(N²)、ベクトルO(N)",
    "eval": "行列: O(N³+NL)時間・O(N²+L)追加空間。ベクトル: O(N²+NL)時間・O(N+L)追加空間。Lは係数の個数。定数時間の法の算術を仮定",
    "tolist": "O(N²)時間・追加空間",
    "__str__": "O(N²+S)時間・O(S)追加空間。Sは文字数",
    "__repr__": "O(N²+S)時間・O(S)追加空間。Sは文字数",
}
for _name, _description, _format, _returns, _arguments in (
    ("pow", "保存した行列の非負整数冪、またはその列ベクトルへの作用を求める。", "list[list[int]] | list[int]", "vector省略時はN行N列で、result[i][j]はAのexponent乗の第i行・第j列。vector指定時は長さNで、result[i]はAのexponent乗を列ベクトルに掛けた結果の第i成分。exponent=0は単位行列またはvectorの正規化コピー。値はmod未満の非負整数。空行列は[]。", {"exponent": "非負整数の指数。負数はValueError。", "vector": "長さNの整数列を列ベクトルとして渡す。省略時は行列全体を取得。長さ違いはValueError。入力は変更しない。"}),
    ("sum", "0乗からcount-1乗までを足す。列ベクトルを渡せば各時刻の状態の総和を返す。", "list[list[int]] | list[int]", r"vector省略時はN行N列の $S=\sum_{t=0}^{\mathrm{count}-1}A^t$。result[i][j]はSの第i行・第j列。vector指定時は長さNの列 $S\,\mathrm{vector}$ で、result[i]が第i成分。count=0は零行列または零ベクトル、count=1は単位行列またはvectorの正規化コピー。値はmod未満の非負整数。", {"count": "足す項数を非負整数で指定。Aのcount乗は含まない。負数はValueError。", "vector": "長さNの整数列を列ベクトルとして渡す。省略時は行列全体。長さ違いはValueError。入力は変更しない。"}),
    ("eval", "係数列で与えた多項式に行列Aを代入する。列ベクトルへの作用だけも取得できる。", "list[list[int]] | list[int]", r"vector省略時はN行N列の $B=\sum_{i=0}^{L-1}\mathrm{coefficients}[i]A^i$。result[i][j]はBの第i行・第j列。vector指定時は長さNの列 $B\,\mathrm{vector}$ で、result[i]が第i成分。空の係数列は零行列または零ベクトル。値はmod未満の非負整数。", {"coefficients": "定数項から次数の小さい順に並べた整数のiterable。負数・末尾の0・空列も可。入力は変更しない。", "vector": "長さNの整数列を列ベクトルとして渡す。省略時は行列全体。長さ違いはValueError。入力は変更しない。"}),
    ("tolist", "構築時の行列を取り出す。", "list[list[int]]", "入力と同じ行・列順の新しい二次元list。各値はmod未満の非負整数。直前のpowの結果や分解の基底ではない。", {}),
    ("__str__", "構築時の行列を行・列順で表示する。", "str", "tolist()と同じ二次元listの文字列。分解や累乗結果は変更しない。", {}),
    ("__repr__", "構築時の行列と法を型名付きで表示する。", "str", "Frobenius([[...], ...], mod=...)の形式。乱数seedや内部基底は含まない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_frobenius_module, "Frobenius", _name)] = {
        "description": _description, "returnFormat": _format,
        "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

_deque_module = "sequence_structure/PersistentDeque.py"
SEARCH_TERMS_BY_MODULE[_deque_module] = ("永続両端キュー", "版管理", "分割連結", "rope")
CLASS_DETAILS_BY_SYMBOL[(_deque_module, "PersistentDeque")] = {
    "description": "古い列を残し、任意の版から両端操作・一点代入・分割・連結を行う。",
    "argumentDescriptions": {"values": "初期列。要素は浅くコピーして保持する。"},
    "constructorCreates": "初期版0を作る。更新は新しい整数の版番号を返し、元の版は変更しない。同じinstance内の版同士だけを連結できる。",
}
COMPLEXITY_BY_MODULE[_deque_module] = {"PersistentDeque": "O(N)時間・空間。Nは初期要素数", "size": "O(1)時間", "get": "O(log(N+2))時間・O(1)追加空間", "node_count": "O(1)時間", "tolist": "O(N)時間・追加空間", "__str__": "O(N+S)時間・追加空間。Sは文字数", "__repr__": "O(N+S)時間・追加空間。Sは文字数"}
for _name in ("set", "split", "push_front", "push_back", "pop_front", "pop_back"):
    COMPLEXITY_BY_MODULE[_deque_module][_name] = "O(log(N+2))時間・保存領域の増分。Nは指定版の要素数"
COMPLEXITY_BY_MODULE[_deque_module]["concat"] = "O(log(N+M+2))時間・保存領域の増分。N・Mは連結する列の長さ"
for _name, _description, _format, _returns, _arguments in (
    ("size", "指定版の列の長さを取得する。", "int", "その版の要素数。保存した版の個数ではない。", {}),
    ("get", "指定版の1要素を取得する。", "object", "指定位置の要素。nodeや版は作らない。要素自体は深いコピーではない。", {"index": "列内の位置。負数・範囲外はIndexError。"}),
    ("set", "1要素だけを置き換えた新しい版を作る。", "int", "新しい版番号。元の版の値は変わらない。", {"index": "置き換える位置。負数・範囲外はIndexError。", "value": "新しい要素。"}),
    ("split", "指定位置の前で列を二分する。", "tuple[int, int]", "(前半の版番号, 後半の版番号)。前半は半開区間[0, index)、後半は[index, N)。両方を新規保存する。", {"index": "0以上N以下の切れ目。端なら片方は空列。"}),
    ("concat", "2つの版の列を順に連結する。", "int", "firstの全要素の後ろにsecondの全要素を並べた新しい版番号。同じ版同士の連結も可能。", {"first": "同じinstanceにある前半の版番号。", "second": "同じinstanceにある後半の版番号。"}),
    ("push_front", "先頭に1要素を加えた版を作る。", "int", "新しい版番号。元の版は保持する。", {"value": "追加する要素。"}),
    ("push_back", "末尾に1要素を加えた版を作る。", "int", "新しい版番号。元の版は保持する。", {"value": "追加する要素。"}),
    ("pop_front", "先頭の1要素を取り除いた版を作る。", "int", "削除後の版番号。取り除いた値ではない。空列はIndexError。値は元の版のget(0, version)で取得できる。", {}),
    ("pop_back", "末尾の1要素を取り除いた版を作る。", "int", "削除後の版番号。取り除いた値ではない。空列はIndexError。", {}),
    ("tolist", "指定版の列を通常のlistへ展開する。", "list[object]", "列の先頭から末尾の順の新しいlist。巨大な共有列でも全要素を展開するため、その長さのメモリが必要。", {}),
    ("node_count", "確保済みの内部記録数を取得する。", "int", "全版で共有する葉・分岐の累積個数。削除版の領域も保持される。", {}),
    ("__str__", "最新の版の列を表示する。", "str", "tolist()と同じ内容の文字列。版やnodeは追加しない。", {}),
    ("__repr__", "最新の版の列を型名付きで表示する。", "str", "PersistentDeque([...])の形式。版やnodeは追加しない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_deque_module, "PersistentDeque", _name)] = {"description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": dict(_arguments, **({"version": "参照する版番号。省略時は最後に作成した版。"} if _name not in ("concat", "node_count", "__str__", "__repr__") else {}))}

_retro_module = "ordered_set/RetroactivePriorityQueue.py"
SEARCH_TERMS_BY_MODULE[_retro_module] = ("部分遡及", "遡及優先度付きキュー", "過去の操作編集")
CLASS_DETAILS_BY_SYMBOL[(_retro_module, "RetroactivePriorityQueue")] = {"description": "過去のpush・popを上書きし、全操作を実行した後に残る整数と総和を管理する。", "argumentDescriptions": {"n": "時刻スロット数。半開区間[0, n)へ1操作ずつ置く。", "maximum": "Trueなら最大値を取り出す。Falseなら最小値。同値は早いpushが先。"}, "constructorCreates": "全時刻を空操作にする。set_push・set_pop・eraseで操作を編集し、peek・sum・itemsで最後の状態を取得する。途中時刻の状態は保持しない。"}
COMPLEXITY_BY_MODULE[_retro_module] = {"RetroactivePriorityQueue": "O(N+1)時間・空間。Nは時刻数"}
for _name in ("set_push", "set_pop", "erase"):
    COMPLEXITY_BY_MODULE[_retro_module][_name] = "O(log(N+2))時間・一時空間。保存領域は増えない。整数演算をO(1)とする"
for _name in ("peek", "sum", "popped_sum", "contains", "__len__"):
    COMPLEXITY_BY_MODULE[_retro_module][_name] = "O(1)時間。整数演算をO(1)とする"
COMPLEXITY_BY_MODULE[_retro_module].update({"items": "O(N)時間・O(A)追加空間。Aは残存個数", "__str__": "O(N+S)時間・O(A+S)追加空間。Sは文字数", "__repr__": "O(N+S)時間・O(A+S)追加空間。Sは文字数"})
for _name, _description, _format, _returns, _arguments in (
    ("set_push", "指定時刻を整数の挿入に上書きする。", "tuple[list[tuple[int, int]], list[tuple[int, int]]]", "(removed, added)。最終状態から出た要素・入った要素をそれぞれ(time, value)のlistで返す。利用側の集計にはremovedを先に、addedを後に反映する。", {"time": "上書きする時刻。範囲外はIndexError。", "value": "挿入する整数。負数・重複も可。"}),
    ("set_pop", "指定時刻を最優先要素の削除に上書きする。", "tuple[list[tuple[int, int]], list[tuple[int, int]]]", "(removed, added)という最終状態の差分。各要素は(push時刻, 値)。そのpopが取り出す値ではない。空へのpopは何もしない。", {"time": "上書きする時刻。範囲外はIndexError。"}),
    ("erase", "指定時刻を何もしない操作に変更する。", "tuple[list[tuple[int, int]], list[tuple[int, int]]]", "(removed, added)という最終状態の差分。各要素は(push時刻, 値)。元から空操作なら両方空list。", {"time": "削除する操作の時刻。範囲外はIndexError。"}),
    ("peek", "全操作後に残る要素のうち最優先の値を取得する。", "int | None", "最小値、maximum=Trueなら最大値。残存要素がなければNone。削除はしない。", {}),
    ("contains", "指定時刻にpushした要素が最後まで残るかを判定する。", "bool", "その時刻がpushで、既に取り出されていればFalse、最後まで残ればTrue。push以外もFalse。", {"time": "調べるpushの時刻。"}),
    ("sum", "全操作後に残る値の総和を取得する。", "int", "残存整数の総和。空なら0。", {}),
    ("popped_sum", "現在の全操作で取り出される値の総和を取得する。", "int", "現在登録されている全pushの総和から、最後に残る値の総和を引いた整数。空へのpopは0。", {}),
    ("items", "最後に残る要素をpush時刻順に取得する。", "list[tuple[int, int]]", "(push時刻, 値)の新しいlist。値順ではない。同値でも時刻が違えば別要素。", {}),
    ("__len__", "全操作後に残る要素数を取得する。", "int", "最後のキューの長さ。登録操作数ではない。", {}),
    ("__str__", "最後に残る要素を表示する。", "str", "items()と同じ内容。操作履歴や途中時刻のキューは表示しない。", {}),
    ("__repr__", "最後に残る要素を型名付きで表示する。", "str", "RetroactivePriorityQueue([...])の形式。状態は変えない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_retro_module, "RetroactivePriorityQueue", _name)] = {"description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments}

_plct_module = "tree/PersistentLinkCutTree.py"
SEARCH_TERMS_BY_MODULE[_plct_module] = ("永続動的木", "永続LCT", "過去版の森", "経路モノイド")
CLASS_DETAILS_BY_SYMBOL[(_plct_module, "PersistentLinkCutTree")] = {"description": "任意の過去版の森から、辺の追加・削除・頂点値の変更を行い、向き付き経路積を求める。", "argumentDescriptions": {"values": "頂点番号順の初期値。要素は浅く保持し、後から直接変更しない。", "op": "結合則を満たす二項演算。非可換でも可。入力値を変更しないこと。", "identity": "opの両側単位元。", "edges": "初期森の無向辺(u, v)のiterable。閉路・多重辺・自己辺はValueError。"}, "constructorCreates": "初期版0を作る。更新と経路照会は新しい版番号を返す。照会後の版も引き継ぐことでsplayの償却が働く。古い版へ何度も戻る場合は最悪計算量を使う。"}
_plct_cost = "1回最悪O(N log(N+2))時間・保存領域増分。返却版を順に引き継ぐQ操作では合計O((N+Q)log²(N+2))。opはO(1)とする"
COMPLEXITY_BY_MODULE[_plct_module] = {"PersistentLinkCutTree": "O(N+E)時間・空間。Nは頂点数、Eは初期辺数", "get": "O(log(N+2))時間・O(1)追加空間", "tolist": "O(N log(N+2))時間・O(N)追加空間", "node_count": "O(1)時間", "__str__": "O(N log(N+2)+S)時間・O(N+S)追加空間。Sは文字数", "__repr__": "O(N log(N+2)+S)時間・O(N+S)追加空間。Sは文字数"}
for _name in ("set", "link", "cut", "same", "prod", "path_size", "jump"):
    COMPLEXITY_BY_MODULE[_plct_module][_name] = _plct_cost
for _name, _description, _format, _returns, _arguments in (
    ("get", "指定版の頂点値を取得する。", "object", "その頂点の値。新しい版やnodeは作らない。", {}),
    ("set", "指定版から1頂点の値を変更した版を作る。", "int", "変更後の版番号。元の版は変わらない。", {"value": "新しい頂点値。"}),
    ("link", "別成分の2頂点を無向辺で結ぶ。", "tuple[int, bool]", "(新しい版番号, 追加できたか)。既に連結ならFalseで辺は変わらないが、内部探索を反映した版は返す。", {}),
    ("cut", "指定した無向辺を取り除く。", "tuple[int, bool]", "(新しい版番号, 削除できたか)。直接の辺がなければFalse。経路全体を切る操作ではない。", {}),
    ("same", "2頂点が同じ木に属するかを調べる。", "tuple[int, bool]", "(探索後の版番号, 連結しているか)。論理的な辺や値は変わらない。", {}),
    ("prod", "uからvへ向かう経路の頂点値を順にopで畳み込む。", "tuple[int, object]", "(探索後の版番号, 経路積)。両端の頂点値を含む。非可換なら逆向きで結果が変わる。別成分はValueError。", {}),
    ("path_size", "uとvを結ぶ経路の頂点数を取得する。", "tuple[int, int]", "(探索後の版番号, 頂点数)。同一頂点なら1。辺数はこの値から1を引く。別成分はValueError。", {}),
    ("jump", "uからvへ向かう経路のk番目の頂点を選ぶ。", "tuple[int, int]", "(探索後の版番号, 頂点番号)。k=0ならu、経路の範囲外なら-1。別成分はValueError。", {"k": "uから通る辺の本数。"}),
    ("tolist", "指定版の全頂点値を取得する。", "list[object]", "頂点番号順の新しいlist。辺や内部木の順序は含まない。新しい版は作らない。", {}),
    ("node_count", "版管理の保存量を確認する。", "tuple[int, int]", "(永続配列の内部node数, 頂点状態の累積記録数)。確保済みの全版を含む。バイト数ではない。", {}),
    ("__str__", "最新の版の頂点値を表示する。", "str", "tolist()と同じ頂点番号順の値。辺の表示ではない。", {}),
    ("__repr__", "最新の版の頂点値を型名付きで表示する。", "str", "PersistentLinkCutTree([...])の形式。版やnodeを追加しない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_plct_module, "PersistentLinkCutTree", _name)] = {"description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": dict(_arguments, **({"version": "参照する版番号。省略時は最後に返された版。"} if _name not in ("node_count", "__str__", "__repr__") else {}))}

API_DETAILS_BY_SYMBOL[(_deque_module, "PersistentDeque", "split")]["returnParts"] = (
    {"name": "left", "format": "int", "description": "半開区間[0, index)を保持する新しい版番号。"},
    {"name": "right", "format": "int", "description": "半開区間[index, N)を保持する新しい版番号。"},
)
for _name in ("set_push", "set_pop", "erase"):
    API_DETAILS_BY_SYMBOL[(_retro_module, "RetroactivePriorityQueue", _name)]["returnParts"] = (
        {"name": "removed", "format": "list[tuple[int, int]]", "description": "編集によって最終キューから出た要素。(push時刻, 値)のlist。集計から先に取り除く。"},
        {"name": "added", "format": "list[tuple[int, int]]", "description": "編集によって最終キューへ入った要素。(push時刻, 値)のlist。removedの後に集計へ加える。"},
    )
for _name, _result, _format, _description in (
    ("link", "linked", "bool", "辺を追加できたならTrue。既に連結ならFalse。"),
    ("cut", "cut", "bool", "直接の辺を削除できたならTrue。辺がなければFalse。"),
    ("same", "connected", "bool", "2頂点が同じ木に属するならTrue。"),
    ("prod", "product", "object", "uからvへ両端を含む頂点値を順にopで畳み込んだ値。"),
    ("path_size", "size", "int", "経路の頂点数。同一頂点なら1。辺数ではない。"),
    ("jump", "vertex", "int", "uからk辺進んだ頂点番号。経路の範囲外なら-1。"),
):
    API_DETAILS_BY_SYMBOL[(_plct_module, "PersistentLinkCutTree", _name)]["returnParts"] = (
        {"name": "version", "format": "int", "description": "操作後の新しい版番号。次の操作へ引き継ぐと内部探索の調整を再利用できる。"},
        {"name": _result, "format": _format, "description": _description},
    )
API_DETAILS_BY_SYMBOL[(_plct_module, "PersistentLinkCutTree", "node_count")]["returnParts"] = (
    {"name": "array_nodes", "format": "int", "description": "全版を保持する永続配列の内部node数。"},
    {"name": "snapshots", "format": "int", "description": "頂点状態の累積記録数。いずれもバイト数ではない。"},
)

_matrix_module = "polynomial/PolynomialMatrixRecurrence.py"
SEARCH_TERMS_BY_MODULE[_matrix_module] = ("多項式係数漸化式", "holonomic", "遠い項", "平方分割行列積")
COMPLEXITY_BY_MODULE[_matrix_module] = {"linear_matrix_recurrence": "O(d³ M(B)log(B+2)+d² B+dB)時間・O(d²B+B log(B+2))空間。B=ceil(sqrt(steps))、dは次元、M(B)はB項の畳み込み時間。steps<=64はO(d² steps)時間。mod逆元の計算が別途O(log mod)"}
API_DETAILS_BY_SYMBOL[(_matrix_module, None, "linear_matrix_recurrence")] = {"description": "v(t+1)=(constant+t*linear)v(t)/(denominator[0]+t*denominator[1])をsteps回進める。", "returnFormat": "list[int]", "returnDescription": "長さdの状態ベクトルv(steps)。入力と同じ成分順で、各要素はmod未満の非負整数。初期状態も行列も変更しない。", "argumentDescriptions": {"initial": "v(0)の成分を順に並べた空でない列。", "constant": "行列の定数項。d行d列の係数列。", "linear": "行列のtの係数。d行d列。列ベクトルへの左乗算で、遷移の順序は入れ替えない。", "denominator": "(定数項, tの係数)。各stepで同じスカラーにより全成分を割る。途中で逆元が存在しなければValueError。", "steps": "非負の遷移回数。0なら初期値のmodを取ったコピー。", "mod": "素数法。素数判定はしない。"}}
_coefficient_module = "fps/SparseCoefficient.py"
SEARCH_TERMS_BY_MODULE[_coefficient_module] = ("疎FPS単項", "遠い係数", "Bostan Mori", "多項式係数漸化式")
COMPLEXITY_BY_MODULE[_coefficient_module] = {"inv_coeff": "O(M(d)log(K+2))時間・O(d)空間。dは入力の有効次数、K=index、M(d)は畳み込み時間", "log_coeff": "O(M(d)log(K+2))時間・O(d)空間。dは入力の有効次数、K=index"}
for _name in ("exp_coeff", "pow_coeff"):
    COMPLEXITY_BY_MODULE[_coefficient_module][_name] = "圧縮後の有効次数d<=8かつK>2000000ではO(d³ M(B)log(B+2))時間・O(d²B+B log(B+2))空間、B=ceil(sqrt(K))。それ以外はO((K+1)(s+1))時間・O(K+d)空間。sは非零項数、Kはシフト・圧縮後の取得次数。入力走査は別途O(len(series))"
for _name, _description, _constant, _restriction in (
    ("inv_coeff", "多項式の乗法逆元から指定した1係数だけを求める。", "定数項はmodで非零。", "indexは任意の非負整数。"),
    ("log_coeff", "多項式の形式的対数から指定した1係数だけを求める。", "定数項はmodで1。", "0<=index<mod。"),
    ("exp_coeff", "多項式の形式的指数関数から指定した1係数だけを求める。", "定数項はmodで0。空列も可。", "0<=index<mod。"),
    ("pow_coeff", "多項式の非負整数冪から指定した1係数だけを求める。", "定数項0も可。先頭の零係数による次数シフトを先に処理する。", "indexは非負。非自明な計算ではシフト後の次数がmod未満であること。"),
):
    API_DETAILS_BY_SYMBOL[(_coefficient_module, None, _name)] = {"description": _description, "returnFormat": "int", "returnDescription": "展開後のx^indexの係数をmod未満の非負整数で返す。係数listではない。", "argumentDescriptions": {"series": "次数順の係数列。末尾の零係数は除く。" + _constant, "index": _restriction, "mod": "素数法。素数判定はしない。", **({"exponent": "非負整数の指数。0乗は定数1として扱う。"} if _name == "pow_coeff" else {})}}

_priority_module = "spatial_structure/PrioritySearchTree.py"
SEARCH_TERMS_BY_MODULE[_priority_module] = ("優先探索木", "三辺矩形", "点列挙", "動的y座標")
CLASS_DETAILS_BY_SYMBOL[(_priority_module, "PrioritySearchTree")] = {
    "description": "x座標が固定された点のy座標と有効・無効を更新し、横範囲と高さの上限を満たす点を列挙する。",
    "argumentDescriptions": {"xs": "各点の固定x座標。入力順が点IDで、重複も可。座標同士を全順序で比較できること。NaNは不可。", "ys": "同じ長さの初期y座標列。各要素がNoneならその点は無効。引数自体を省略すると全点無効。y同士も全順序で比較できること。NaNは不可。"},
    "constructorCreates": "点IDと固定x座標を保持する。setでy座標を変更、eraseで無効化、reportで条件に合う点IDを列挙し、min_yで横範囲の最も低い点IDを得る。入力列はコピーする。",
}
COMPLEXITY_BY_MODULE[_priority_module] = {
    "PrioritySearchTree": "O(N log(N+2))時間・O(N)空間。Nは固定点数。座標比較をO(1)とする",
    "set": "O(log(N+2))時間・O(1)追加空間",
    "erase": "O(log(N+2))時間・O(1)追加空間",
    "get": "O(1)時間",
    "report": "O(log(N+2)+K)時間・O(log(N+2)+K)追加空間。Kは返す点数",
    "min_y": "O(log(N+2))時間・追加空間",
    "items": "O(N)時間・O(A)追加空間。Aは有効な点数",
    "__len__": "O(1)時間",
    "__str__": "O(N+S)時間・O(A+S)追加空間。Sは文字列の長さ、Aは有効な点数",
    "__repr__": "O(N+S)時間・O(A+S)追加空間。Sは文字列の長さ、Aは有効な点数",
}
for _name, _description, _format, _returns, _arguments in (
    ("set", "指定した点IDのy座標を代入する。無効な点なら有効に戻す。", "None", "値を返さない。y=Noneなら点を無効にする。x座標と点IDは変えない。", {"index": "入力順の点ID。範囲外はIndexError。", "y": "新しいy座標。Noneなら無効化。"}),
    ("erase", "指定した点IDを無効にし、問い合わせの対象から外す。", "bool", "有効だった点を消したらTrue、既に無効ならFalse。setで同じIDを再利用できる。", {"index": "入力順の点ID。範囲外はIndexError。"}),
    ("get", "指定した点IDの現在のy座標を取得する。", "object | None", "その点のy座標。無効ならNone。x座標や点IDではない。", {"index": "入力順の点ID。範囲外はIndexError。"}),
    ("report", "left <= x < rightかつy < upperを満たす有効な点を列挙する。", "list[int]", "条件を満たす点IDを重複なく含む新しいlist。並び順は保証しない。条件を満たす点がなければ空list。同じ座標の別IDは別々に返す。", {"left": "x座標の下限を含む。left≤right。", "right": "x座標の上限は含まない。", "upper": "y座標の上限は含まない。"}),
    ("min_y", "半開区間[left, right)にx座標が入る有効な点から、yが最小の点を選ぶ。", "int | None", "選ばれた点のID。y座標が同値ならIDが最小の点。対象がなければNone。", {"left": "x座標の下限を含む。left≤right。", "right": "x座標の上限は含まない。"}),
    ("items", "現在有効な点のIDと座標を取得する。", "list[tuple[int, object, object]]", "(index, x, y)を点IDの昇順に並べた新しいlist。無効な点は含めない。", {}),
    ("__len__", "有効な点の個数を取得する。", "int", "現在のitems()の長さ。固定した全点の個数ではない。", {}),
    ("__str__", "有効な点のIDと座標を表示する。", "str", "items()と同じ内容の文字列。状態を変えない。", {}),
    ("__repr__", "有効な点を型名とともに表示する。", "str", "PrioritySearchTree([...])の形式の文字列。状態を変えない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_priority_module, "PrioritySearchTree", _name)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

API_DETAILS_BY_SYMBOL.update({
    ("algorithm/Base64Integers.py", None, "encode_integers"): {
        "description": "整数列を共通のビット幅で表し、6ビットずつ文字に変換する。",
        "argumentDescriptions": {
            "values": "整数列。全要素が非負なら符号なし64ビット以内とし、最大値のビット長と6の大きい方を幅とする。",
            "signed_bits": "負数を含むときの幅。6〜64で全要素が符号付きで収まる幅を指定する。上位のビットは切り捨てる。",
        },
        "returnFormat": "str",
        "returnDescription": "先頭1文字にビット幅を記録した文字列。空列なら空文字列。",
    },
    ("algorithm/Base64Integers.py", None, "decode_integers"): {
        "description": "先頭の文字が示すビット幅で整数列を復号する。",
        "argumentDescriptions": {
            "encoded": "`encode_integers` が返した文字列。",
            "signed": "負数を含む列なら `True` で2の補数として読み、全要素が非負なら `False` で符号なしとして読む。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "符号化前と同じ順序の整数列。空文字列なら空列。",
    },
    ("algorithm/Fibonacci.py", None, "fibonacci"): {
        "description": "第0項を0、第1項を1とするフィボナッチ数列の指定した項を求める。",
        "argumentDescriptions": {
            "index": "非負の添字。負なら `ValueError`。",
            "mod": "余りを求めるときは正整数を指定する。",
        },
        "returnFormat": "int",
        "returnDescription": "`mod=None` なら第 `index` 項、それ以外ならその項を `mod` で割った余り。",
    },
    ("algorithm/ModularProgression.py", None, "split_mod_progression"): {
        "description": "`(multiplier * i + addend) % modulus` を添字と値がともに等差となる部分列に分割する。",
        "argumentDescriptions": {
            "multiplier": "剰余を取る前の公差。負でもよい。",
            "addend": "剰余を取る前の初項。負でもよい。",
            "count": "非負の項数。添字は `0 <= i < count`。",
            "modulus": "法とする正整数。",
        },
        "returnFormat": "list[tuple[int, int, int, int, int]]",
        "returnDescription": "各部分列を `(x, y, dx, dy, length)` で表す。`0 <= t < length` で添字 `x + t * dx` の値は `(y + t * dy) % modulus`。各添字はちょうど一度現れる。",
    },
})

_integer_input_module = "algorithm/IntegerInput.py"
MODULE_CAPABILITIES[_integer_input_module] = ("空白区切りの符号付き整数を、入力順のlistまたは固定幅の整数配列へ読み込む。",)
SEARCH_TERMS_BY_MODULE[_integer_input_module] = ("整数入力", "高速入力", "省メモリ入力", "fast io")
COMPLEXITY_BY_MODULE[_integer_input_module] = {"read_ints": "O(B)回の整数演算・O(N+C)空間。Bは入力バイト数、Nは整数の個数、Cはchunk_size。整数が機械語に収まらない場合は桁数に応じたコストが加わる"}
API_DETAILS_BY_SYMBOL[(_integer_input_module, None, "read_ints")] = {
    "description": "binary streamの現在位置からEOFまでを十進整数として読み込み、入力順に格納する。",
    "argumentDescriptions": {
        "stream": "read(size)がbytesを返す入力。標準入力ならsys.stdin.buffer。現在位置からEOFまで消費し、エラーでも巻き戻さない。",
        "count": "残りの整数の総数。Noneなら可変長、非負整数なら領域を先に確保して個数を検査する。この個数で読み取りを止める指定ではない。",
        "typecode": "Noneならlist。整数型コードb/B/h/H/i/I/l/L/q/Qならarray.array。符号・範囲は指定型に従い、範囲外はOverflowError。",
        "chunk_size": "1回のreadで要求する最大バイト数。正の整数。符号や数字が読み取り境界を跨いでもよい。",
    },
    "returnFormat": "list[int] | array.array",
    "returnDescription": "入力順の整数列でresult[i]がi番目の整数。空入力は空列。count指定時の長さはcountで、不一致・不正な表記はValueError。arrayの要素幅はresult.itemsizeで確認できる。",
}

_offline_kth_module = "range_query/OfflineRangeKth.py"
SEARCH_TERMS_BY_MODULE[_offline_kth_module] = ("区間k番目", "オフライン順位", "一括順序統計")
COMPLEXITY_BY_MODULE[_offline_kth_module] = {
    "offline_range_kth": "期待O(N+σ log(σ+1)+(N+Q)log(σ+1))時間・O(N+Q)追加空間。σは異なる値の個数。単調列はO(N+Q)、Q=0ならO(1)。hash・比較をO(1)とする",
}
API_DETAILS_BY_SYMBOL[(_offline_kth_module, None, "offline_range_kth")] = {
    "description": "静的配列の半開区間ごとにk番目に小さい値をまとめて求める。問い合わせを後から追加する構造は保持しない。",
    "argumentDescriptions": {"values": "入力配列。値はhash可能で全順序比較できること。負数・重複も可。NaNは不可。入力は変更しない。", "queries": "(left, right, k)のiterable。半開区間[left, right)は空でなく、kは0以上right-left未満。不正な範囲・順位はValueError。"},
    "returnFormat": "list[object]", "returnDescription": "queriesと同じ長さ・順序の新しいlist。result[i]はi番目の区間を昇順に並べたときのk番目の値で、元の配列の添字ではない。同値の要素も個別に数える。",
}

_implicit_module = "shortest_path/ImplicitDijkstra.py"
SEARCH_TERMS_BY_MODULE[_implicit_module] = ("暗黙グラフ", "状態空間", "遅延辺生成", "多始点最短路")
for _name in ("implicit_dijkstra", "implicit_shortest_path"):
    API_DETAILS_BY_SYMBOL[(_implicit_module, None, _name)] = {
        "description": "到達した状態だけ隣接辺を生成し、複数始点からの最短路を探索する。" if _name == "implicit_dijkstra" else "finishを満たす状態の最短距離が確定した時点で探索を終了する。",
        "argumentDescriptions": {
            "starts": "始点のiterable。各始点の距離は0。単一のtuple状態なら[tuple状態]と渡す。状態はhash可能で、探索中にhashや等値性が変わらないこと。大小比較は不要。",
            "adjacent": "adjacent(state)が(次の状態, 非負の重み)のiterableを返す。探索中は同じグラフを表すこと。",
        } | ({"finish": "finish(state)が真となる状態を終点とする。始点も判定する。全探索または終了までの探索が有限であること。"} if _name == "implicit_shortest_path" else {}),
        "returnFormat": "tuple[dict[object, number], dict[object, object]]" if _name == "implicit_dijkstra" else "tuple[number, list[object]]",
        "returnDescription": "(distance, previous)。distance[state]は最短距離、previous[state]は経路上の直前の状態。始点はpreviousに含めず、到達不能な状態はどちらにも含めない。" if _name == "implicit_dijkstra" else "(distance, path)。距離と始点から終点までの状態listで、両端を含む。到達不能なら(inf, [])。同距離の経路の選択は保証しない。",
        "returnParts": (
            {"name": "distance", "format": "dict[object, number]", "description": "到達状態をkey、最短距離をvalueとするdict。"},
            {"name": "previous", "format": "dict[object, object]", "description": "始点以外の到達状態をkey、直前の状態をvalueとするdict。"},
        ) if _name == "implicit_dijkstra" else (
            {"name": "distance", "format": "number", "description": "最も近い終点への最短距離。到達不能ならinf。"},
            {"name": "path", "format": "list[object]", "description": "始点から終点までの状態列。両端を含み、到達不能なら空list。"},
        ),
    }
COMPLEXITY_BY_MODULE[_implicit_module] = {
    _name: "期待O(S+(V+E)log(V+E+2)+G)時間・O(V+E)空間。Sは始点数、Vは発見状態数、Eは列挙辺数、Gはcallbackの合計時間。hash・比較・距離演算をO(1)とする"
    for _name in ("implicit_dijkstra", "implicit_shortest_path")
}
_ordered_module = "convolution/OrderedConvolution.py"
SEARCH_TERMS_BY_MODULE[_ordered_module] = ("添字制約", "順序付き畳み込み", "上三角畳み込み")
COMPLEXITY_BY_MODULE[_ordered_module] = {"ordered_conv": "O(L log²(L+2))時間・O(L)追加空間。L=max(len(a),len(b))。法は998244353固定"}
API_DETAILS_BY_SYMBOL[(_ordered_module, None, "ordered_conv")] = {
    "description": "i<jを満たす係数対だけを足して畳み込む。i=jは含めない。",
    "argumentDescriptions": {"a": "昇べき順の整数係数列。", "b": "昇べき順の整数係数列。aと長さが違ってもよい。"},
    "returnFormat": "list[int]", "returnDescription": r"長さlen(a)+len(b)-1。$$result[k]=\sum_{i+j=k,\ i<j}a_i b_j\pmod{998244353}$$ 空列を含めば[]、該当する組がない係数は0。",
}
_maxmin_module = "convolution/MaxMinConvolution.py"
SEARCH_TERMS_BY_MODULE[_maxmin_module] = ("ボトルネック畳み込み", "max-min", "min-max")
COMPLEXITY_BY_MODULE[_maxmin_module] = {
    _name: "O(L log(L+2)+L ceil(L/w))時間・O(L)空間。L=len(a)+len(b)、wは多倍長整数の内部桁のbit数。値の比較をO(1)とする"
    for _name in ("max_min_conv", "min_max_conv")
}
for _name, _outside, _inside in (("max_min_conv", "max", "min"), ("min_max_conv", "min", "max")):
    API_DETAILS_BY_SYMBOL[(_maxmin_module, None, _name)] = {
        "description": f"i+jが同じ組の{_inside}(a[i],b[j])から{_outside}を選ぶ。剰余演算は行わない。",
        "argumentDescriptions": {"a": "全要素を相互に比較できる列。負数・重複可。NaNは不可。", "b": "aと同じ比較規則で順序を付けられる列。長さは異なってもよい。"},
        "returnFormat": "list[object]", "returnDescription": rf"長さlen(a)+len(b)-1。$$result[k]=\{_outside}_{{i+j=k}}\{_inside}(a_i,b_j)$$ 空列を含めば[]。各要素は入力のいずれかの値。",
    }
_fixed_module = "optimization/FixedSizeSubsetSum.py"
SEARCH_TERMS_BY_MODULE[_fixed_module] = ("個数指定部分和", "k個の和", "固定サイズ部分集合")
COMPLEXITY_BY_MODULE[_fixed_module] = {"fixed_size_subset_sums": "期待O(M+N log(N+1))で重複除去・整列。C=binom(N,k')≤32768ならO(Ck'+C log(C+1))、等差数列ならO(N+R)、それ以外はO(Nk' ceil((H+1)/w)+H+R)時間・O(k' ceil((H+1)/w)+N+R)空間。Mは入力数、Nは異なる値数、k'=min(k,N-k)、Hは平行移動・gcd圧縮後の大きいk'個の和、Rは出力数、wは多倍長整数の内部桁のbit数。通常の整数算術・hashをO(1)とする"}
API_DETAILS_BY_SYMBOL[(_fixed_module, None, "fixed_size_subset_sums")] = {
    "description": "異なる値をちょうどk個選んで作れる和を、同じ和を1回だけ列挙する。",
    "argumentDescriptions": {"values": "整数のiterable。重複は先に除く。負数も可。同値の別要素を複数選ぶ多重集合の問題ではない。", "k": "選ぶ異なる値の個数。非負整数。"},
    "returnFormat": "list[int]", "returnDescription": "作れる和を重複なく昇順に並べたlist。k=0なら[0]、異なる値数よりkが大きければ[]。個数を法で数えるAPIではない。",
}
_interval_module = "ordered_set/IntervalMap.py"
SEARCH_TERMS_BY_MODULE[_interval_module] = ("区間代入", "区間塗り替え", "区間map", "ランレングス")
CLASS_DETAILS_BY_SYMBOL[(_interval_module, "IntervalMap")] = {
    "description": "整数座標への値の割当てを、同値が連続する半開区間へ圧縮して管理する。",
    "constructorCreates": "空のmapを作る。assignで区間を上書きし、eraseで未登録に戻す。getで1点、itemsで区間列、covered_lengthで登録された整数座標の総数を得る。",
}
COMPLEXITY_BY_MODULE[_interval_module] = {
    "IntervalMap": "O(1)時間・空間",
    "assign": "期待償却O((K+1)log(I+2))時間。Iは操作前の区間数、Kは消す区間数。回収する回は別途O(I+1)時間・追加空間。値の比較はO(1)とする",
    "erase": "期待償却O((K+1)log(I+2))時間。Iは操作前の区間数、Kは消す区間数。回収する回は別途O(I+1)時間・追加空間",
    "get": "期待O(log(I+2))時間",
    "items": "全件ならO(I)、範囲指定なら期待O((K+1)log(I+2))時間・O(K)追加空間。Kは返す区間数",
    "__len__": "O(1)時間",
    "__str__": "O(I+S)時間・空間。Sは文字列化の合計サイズ",
    "__repr__": "O(I+S)時間・空間。Sは文字列化の合計サイズ",
}
for _name, _description, _format, _returns, _arguments in (
    ("assign", "半開区間[left, right)の値を上書きし、隣接する同値区間を結合する。", "None", "値を返さない。区間外は変えない。空区間は何もしない。", {"left": "含む整数の左端。left≤right。", "right": "含まない整数の右端。", "value": "割り当てる値。Noneやhash不能な値も可。等値比較が必要。登録後は値自体を変更しない。"}),
    ("erase", "半開区間[left, right)を未登録に戻す。", "int", "実際に登録を消した整数座標の個数。削除区間数ではない。空区間は0。", {"left": "含む整数の左端。left≤right。", "right": "含まない整数の右端。"}),
    ("get", "1つの整数座標に割り当てた値を取得する。", "object", "登録済みならその値、未登録ならdefault。登録値Noneと未登録を区別したい場合は、defaultに専用のobjectを渡す。値はコピーしない。", {"point": "調べる整数座標。", "default": "未登録の場合の返り値。"}),
    ("items", "登録済み区間を左端順に列挙する。範囲指定時は交差部分だけ返す。", "list[tuple[int, int, object]]", "(left, right, value)を並べた新しいlist。各組は半開区間[left, right)への割当てを表す。隙間は含めず、隣接同値区間は結合済み。値自体はコピーしない。", {"left": "切り出す範囲の左端を含む。Noneなら左側の制限なし。", "right": "切り出す範囲の右端は含まない。Noneなら右側の制限なし。"}),
    ("__len__", "保持する区間の個数を取得する。", "int", "items()の長さ。登録された整数座標数はcovered_lengthで取得する。", {}),
    ("__str__", "現在の区間と値を表示する。", "str", "items()の内容の文字列。状態を変更しない。", {}),
    ("__repr__", "現在の区間と値を型名付きで表示する。", "str", "IntervalMap([...])の形式の文字列。状態を変更しない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_interval_module, "IntervalMap", _name)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

_edit_module = "string_sequence/EditDistance.py"
API_DETAILS_BY_SYMBOL[(_edit_module, None, "edit_distance_bounded")] = {
    "description": "編集距離がlimit以下かを対角帯DPで調べ、範囲内なら正確な距離を返す。",
    "argumentDescriptions": {"first": "変換元の列。", "second": "変換先の列。", "limit": "許す編集回数の非負整数。"},
    "returnFormat": "int", "returnDescription": "距離がlimit以下ならその距離。超える場合はlimit+1で、正確な距離とは限らない。",
}
COMPLEXITY_BY_MODULE["fps/SparseFormalPowerSeries.py"]["sparse_differential"] = "O(N(Ka+Kb+1))時間・O(N)追加空間。N=degree、Ka・Kbは打ち切り後の分子・分母の非零項数"
API_DETAILS_BY_SYMBOL[("fps/SparseFormalPowerSeries.py", None, "sparse_differential")] = {
    "description": "B(x)F'(x)=A(x)F(x)を係数比較で解く。Fが密でも、AとBの非零項が少ないときに適する。",
    "argumentDescriptions": {"numerator": "A(x)の次数順の係数list。", "denominator": "B(x)の次数順の係数list。定数項は法で0でないこと。", "degree": "返す係数の個数。0以上mod以下。", "constant": "F(0)の値。", "mod": "素数の法。素数判定は省略する。"},
    "returnFormat": "list[int]", "returnDescription": "長さdegree。result[i]はF(x)のxのi乗の係数をmodで割った余り。",
}
_mo_update_module = "optimization/MoWithUpdates.py"
SEARCH_TERMS_BY_MODULE[_mo_update_module] = ("更新付きMo", "時間軸Mo", "区間頻度")
CLASS_DETAILS_BY_SYMBOL[(_mo_update_module, "MoWithUpdates")] = {
    "description": "一点代入と半開区間の問い合わせを発生順に登録し、区間内の値の追加・削除だけでまとめて処理する。",
    "argumentDescriptions": {"values": "初期配列。要素自体は後から変更せず、setで代入する。", "block_size": "正のブロック幅。Noneなら配列長・更新数・クエリ数から選ぶ。"},
    "constructorCreates": "初期配列と操作履歴を保持する。setで代入、queryで区間を登録し、runで登録順の答えを得る。",
}
COMPLEXITY_BY_MODULE[_mo_update_module] = {
    "MoWithUpdates": "O(N)時間・空間",
    "set": "償却O(1)時間・1件O(1)空間",
    "query": "償却O(1)時間・1件O(1)空間",
    "run": "O(Q log(Q+1)+N+U+P*C+Q*G)時間・O(N+Q)追加空間。P=O(QB+N^2/B+U*min(Q,(N/B+1)^2)+N)。Bはブロック幅、Qはクエリ数、Uは更新数、Cはadd/remove、Gはgetの1回のコスト",
}
for _method, _description, _format, _returns, _arguments in (
    ("set", "これ以降の問い合わせに反映する一点代入を登録する。", "None", "値を返さない。以前のqueryの意味は変えない。", {"index": "代入先の添字。", "value": "新しい要素。"}),
    ("query", "現在までの代入を反映した半開区間[left, right)の問い合わせを登録する。", "int", "runが返すlistの添字。queryを呼んだ順に割り当てる。", {"left": "区間の左端を含む。", "right": "区間の右端は含まない。空区間も可。"}),
    ("run", "時刻と区間を動かし、各問い合わせの答えをまとめて求める。", "list[object]", "queryの登録順の答え。result[i]はi番目のqueryでget()が返した値。正常終了時はcallbackが管理する対象を空に戻す。", {"add": "add(value): 対象へ1個加える。順序に依存しない集計に限る。", "remove": "remove(value): 対象から1個除く。addの逆操作。", "get": "get(): 現在の答えを返す。可変objectならコピーを返す。最初の集計状態は空にする。"}),
):
    API_DETAILS_BY_SYMBOL[(_mo_update_module, "MoWithUpdates", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }
_dioph_module = "number_theory/LinearDiophantine.py"
SEARCH_TERMS_BY_MODULE[_dioph_module] = ("一次不定方程式", "整数解", "拡張ユークリッド")
CLASS_DETAILS_BY_SYMBOL[(_dioph_module, "LinearDiophantine")] = {
    "description": "ax+by=cを満たす長方形内の整数解を、個数と等差数列で保持する。",
    "argumentDescriptions": {"a": "xの整数係数。0や負数も可。", "b": "yの整数係数。0や負数も可。", "c": "方程式の右辺の整数。", "xl": "xの下限を含む。", "xr": "xの上限は含まない。", "yl": "yの下限を含む。", "yr": "yの上限は含まない。"},
    "constructorCreates": "countが解の個数。kth(k)でx、次にyの昇順のk番目の解を得る。解がない場合もobjectを返し、count=0となる。",
}
COMPLEXITY_BY_MODULE[_dioph_module] = {
    "LinearDiophantine": "O(log(max(abs(a),abs(b))+2))時間・O(1)空間。整数演算をO(1)とする",
    "kth": "O(1)回の整数演算",
    "__repr__": "O(S)時間。Sは出力文字数",
}
API_DETAILS_BY_SYMBOL[(_dioph_module, "LinearDiophantine", "kth")] = {
    "description": "x、次にyの昇順でk番目の解を取得する。",
    "argumentDescriptions": {"k": "0以上count未満の順位。範囲外はIndexError。"},
    "returnFormat": "tuple[int, int]", "returnDescription": "(x, y)。指定した半開長方形に含まれ、ax+by=cを満たす整数の組。",
}
API_DETAILS_BY_SYMBOL[(_dioph_module, "LinearDiophantine", "__repr__")] = {
    "description": "解の個数と最初の解を表示する。", "returnFormat": "str", "returnDescription": "LinearDiophantine(count=..., first=...)。解がなければfirst=None。全解は列挙しない。",
}
_partition_module = "string/PalindromePartition.py"
MODULE_CAPABILITIES[_partition_module] = ("文字列・整数列を最小個数の回文に分割し、その半開区間を復元する。", "末尾へ追加しながら、全prefixの最小分割数を保持する。")
SEARCH_TERMS_BY_MODULE[_partition_module] = ("回文分割", "回文長", "palindromic factorization", "series link")
CLASS_DETAILS_BY_SYMBOL[(_partition_module, "PalindromePartition")] = {
    "description": "各prefixを最小個数の回文へ切り分けるDPを保持する。",
    "argumentDescriptions": {"sequence": "文字列・bytes・hash可能な要素の列。省略すると空列。"},
    "constructorCreates": "addで末尾に追加でき、countで最小分割数、rangesで左からの回文区間、tolistで全prefixの答えを取得できる。",
}
COMPLEXITY_BY_MODULE[_partition_module] = {
    "PalindromePartition": "期待O((N+1) log(N+2))時間・O(N+1)空間。Nは初期列の長さ、hash・比較はO(1)とする",
    "add": "償却で期待O(log(N+2))時間・O(1)追加空間。1回の最悪時間はO(N)。Nは現在の長さ、hash・比較はO(1)とする",
    "count": "O(1)時間・空間",
    "ranges": "O(K+1)時間・追加空間。Kは返す回文の個数",
    "tolist": "O(N+1)時間・追加空間。Nは現在の長さ",
    "__len__": "O(1)",
    "__str__": "O(N+S)時間・O(S)追加空間。Sは出力文字数",
    "__repr__": "O(N+S)時間・O(S)追加空間。Sは出力文字数",
}
for _name, _desc, _format, _returns, _args in (
    ("add", "末尾に1要素を追加して最小回文分割数を更新する。", "int", "追加後の列全体を切り分ける最小個数。追加した要素は保持される。", {"symbol": "hash可能な1要素。文字列なら1文字を渡す。"}),
    ("count", "指定したprefixを回文に分ける最小個数を取得する。", "int", "先頭end要素の最小分割数。空prefixなら0。切断箇所の数ではなく回文の個数。", {"end": "対象prefixの長さ。0以上len(obj)以下。Noneなら現在の全体。範囲外はIndexError。"}),
    ("ranges", "指定したprefixの最小回文分割を復元する。", "list[tuple[int, int]]", "各要素は回文の半開区間[l, r)の両端。左からの順で、先頭end要素を重複・隙間なく覆う。空prefixなら[]。複数解のどれを返すかは未規定。", {"end": "対象prefixの長さ。0以上len(obj)以下。Noneなら現在の全体。範囲外はIndexError。"}),
    ("tolist", "全prefixの最小分割数を取得する。", "list[int]", "長さlen(obj)+1の新しいlist。result[i]は先頭i要素の最小回文分割数で、result[0]=0。返したlistの変更は内部状態に影響しない。", {}),
    ("__len__", "保持している列の長さを取得する。", "int", "追加済みの要素数。回文木のノード数ではない。", {}),
    ("__str__", "全prefixの最小分割数を表示する。", "str", "tolist()と同じ配列の文字列表現。状態は変更しない。", {}),
    ("__repr__", "全prefixの最小分割数を型名付きで表示する。", "str", "PalindromePartition([...])の形式。状態は変更しない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_partition_module, "PalindromePartition", _name)] = {"description": _desc, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _args}

_lcs_module = "string/LongestCommonSubsequence.py"
MODULE_OVERVIEWS.pop(_lcs_module, None)
MODULE_CAPABILITIES[_lcs_module] = ("2列の最長共通部分列の長さと実例を求める。", "sparse=Trueで一致位置が少ない入力向けのHunt–Szymanski法を選べる。")
SEARCH_TERMS_BY_MODULE[_lcs_module] = ("最長共通部分列", "LCS", "Hunt Szymanski", "疎なLCS", "差分")
COMPLEXITY_BY_MODULE[_lcs_module] = {
    "lcs_length": "sparse=True: 期待O(N+M+R log(M+1))時間・O(M+1)空間。通常版: O(N ceil(M/w)) word演算。hash不可ならO(NM)。Nは長い方、Mは短い方の長さ、Rは一致する添字の組数、wは整数の1桁のbit数",
    "restore_lcs": "sparse=True: 期待O(N+M+R log(M+1))時間・O(M+R+1)空間。通常版の上界: O((N ceil(M/w)+N+M) log(N+M+1))。hash不可ならO(NM)。Nは長い方、Mは短い方の長さ、Rは一致する添字の組数、wは整数の1桁のbit数",
}
for _name, _description, _format, _returns in (
    ("lcs_length", "両入力から順序を保って選べる共通部分列の最大長を求める。", "int", "0以上min(len(first), len(second))以下の整数。空入力なら0。"),
    ("restore_lcs", "両入力の最長共通部分列を一つ復元する。", "str | bytes | bytearray | tuple[object, ...] | list[object]", "firstがstr・bytes・bytearray・tupleなら同じ型、それ以外はlistで要素の列を返す。両入力の部分列で長さが最大。空入力なら同じ規則の空列。添字ではなく値を返し、辞書順は保証しない。"),
):
    API_DETAILS_BY_SYMBOL[(_lcs_module, None, _name)] = {"description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": {"first": "順序を保って要素を選ぶ第1の列。変更しない。", "second": "同じ値の列を取り出す第2の列。変更しない。", "sparse": "Trueなら一致位置だけを処理する。要素はhash可能であること。同じ値が大量にある場合は遅くなる。Falseは従来のbitset版。"}}

_bounded_module = "optimization/BoundedKnapsack.py"
MODULE_CAPABILITIES[_bounded_module] = ("品物ごとの個数制限を守り、各総重量での最大価値をO(NW)で求める。",)
SEARCH_TERMS_BY_MODULE[_bounded_module] = ("個数制限付きナップサック", "多重ナップサック", "単調キュー")
COMPLEXITY_BY_MODULE[_bounded_module] = {"knapsack_bounded": "O(N(W+1))時間・O(W+1)空間。Nは品物の種類数、Wはcapacity。整数演算をO(1)とする"}
API_DETAILS_BY_SYMBOL[(_bounded_module, None, "knapsack_bounded")] = {
    "description": "品物iを0個からcounts[i]個まで選び、総重量ごとの最大価値を求める。",
    "argumentDescriptions": {"weights": "各種類1個の非負整数の重さ。", "values": "各種類1個の整数の価値。負でもよい。", "counts": "各種類の使用可能個数。非負整数で、weights・valuesと同じ長さ。", "capacity": "総重量の上限の非負整数。上限を含む。"},
    "returnFormat": "list[int | None]",
    "returnDescription": "長さcapacity+1。result[s]は総重量がちょうどsの最大価値。到達不能ならNone。容量以下の最大値はNone以外の要素の最大値。入力は変更しない。",
}
_mitm_module = "optimization/KnapsackMeetInMiddle.py"
MODULE_CAPABILITIES[_mitm_module] = ("容量が大きい0/1ナップサックを、不要な状態を除いた半分全列挙で解く。",)
SEARCH_TERMS_BY_MODULE[_mitm_module] = ("半分全列挙", "ナップサック", "meet in the middle")
COMPLEXITY_BY_MODULE[_mitm_module] = {"knapsack_mitm": "最悪O(N+2^ceil(N/2))時間・空間。Nは品物数。整数演算をO(1)とする"}
API_DETAILS_BY_SYMBOL[(_mitm_module, None, "knapsack_mitm")] = {
    "description": "各品物を高々1個選び、総重量が容量以下となる最大価値を求める。",
    "argumentDescriptions": {"weights": "各品物の非負整数の重さ。", "values": "各品物の整数の価値。負でもよい。weightsと同じ長さ。", "capacity": "総重量の上限の非負整数。上限を含む。"},
    "returnFormat": "int", "returnDescription": "容量以下で達成できる最大価値。何も選ばない場合を含むため0以上。選んだ品物の添字は返さず、入力は変更しない。",
}

_uf_module = "union_find/UnionFind.py"
MODULE_OVERVIEWS.pop(_uf_module, None)
CLASS_DETAILS_BY_SYMBOL[("union_find/EnumerateUnionFind.py", "EnumerateUnionFind")] = {
    "description": "UnionFind の連結判定や併合に加え、指定した成分の頂点を列挙できる。",
    "argumentDescriptions": {"size": "頂点数 N。0 以上。"},
    "constructorCreates": "最初は各頂点が独立している。merge で辺を追加し、members で同じ成分の頂点を取り出せる。",
}
CLASS_DETAILS_BY_SYMBOL[(_uf_module, "UnionFind")] = {
    "description": "要素のグループを併合し、連結判定・成分サイズ・全成分の列挙を行う。",
    "argumentDescriptions": {"size": "要素数N。0以上の整数。最初は各要素が別の成分に属する。"},
    "constructorCreates": "mergeで成分を併合し、same・sizeで問い合わせる。component_countで現在の成分数、groupsで全成分の要素を取得できる。",
}
COMPLEXITY_BY_MODULE[_uf_module] = {
    "UnionFind": "O(N)時間・空間",
    "find": "償却O(α(N))時間・O(1)追加空間",
    "merge": "償却O(α(N))時間・O(1)追加空間",
    "same": "償却O(α(N))時間・O(1)追加空間",
    "size": "償却O(α(N))時間・O(1)追加空間",
    "groups": "O(N)時間・追加空間",
    "__str__": "O(N+S)時間・追加空間。Sは出力文字数",
    "__repr__": "O(N+S)時間・追加空間。Sは出力文字数",
}
for _method, _description, _format, _returns in (
    ("find", "要素が属する成分の代表元を取得する。", "int", "成分内の要素番号。最小の要素とは限らず、後のmergeで変わることがある。"),
    ("merge", "2 頂点が別の成分にあるとき、併合して component_count を 1 減らす。", "int", "併合後の代表元。大きい成分の代表元を残し、同じ大きさなら first 側を残す。既に同じ成分なら現在の代表元を返す。"),
    ("same", "2要素が同じ成分に属するか調べる。", "bool", "同じ成分ならTrue、異なればFalse。"),
    ("size", "要素が属する成分の要素数を取得する。", "int", "node自身を含む成分の要素数。"),
    ("groups", "全ての成分を、それぞれの要素番号のlistとして列挙する。", "list[list[int]]", "外側は代表元の昇順、内側は要素番号の昇順。空の成分は含まず、N=0なら[]。内側・外側とも新しいlistで、書き換えても内部状態に影響しない。"),
    ("__str__", "全成分の要素listを表示する。", "str", "groups()と同じ内容の文字列表現。連結状態は変更しない。"),
    ("__repr__", "全成分の要素listを型名付きで表示する。", "str", "UnionFind([[...], ...])の形式。連結状態は変更しない。"),
):
    API_DETAILS_BY_SYMBOL[(_uf_module, "UnionFind", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": {
            "find": {"node": "代表元を調べる頂点。"},
            "merge": {"first": "同じ大きさのときに代表元を残す側の頂点。", "second": "もう一方の頂点。"},
            "same": {"first": "連結判定する頂点。", "second": "もう一方の頂点。"},
            "size": {"node": "成分の大きさを調べる頂点。"},
        }.get(_method, {}),
    }

_treap_module = "ordered_set/TreapSet.py"
MODULE_OVERVIEWS[_treap_module] = ("重複しない値を昇順に管理し、追加・削除、k番目、指定値の前後を検索する集合。", "更新・検索は期待O(log(N+2))、列挙O(N)")
CLASS_DETAILS_BY_SYMBOL[(_treap_module, "TreapSet")] = {
    "description": "比較可能な値を重複なしで保持し、順位と前後の値を問い合わせる。",
    "argumentDescriptions": {"values": "初期要素のiterable。未整列でもよく、同じ値は1個にまとめる。整数sizeではない。要素同士の==・<・<=が一貫した全順序を定めること。"},
    "constructorCreates": "add・discardで集合を変更し、kthで昇順の要素、ge・gt・le・ltで指定値の前後を取得する。bisect_left・bisect_rightは値ではなく個数を返す。",
}
for _method, _description, _format, _returns, _arguments in (
    ("add", "未登録の値を集合へ追加する。", "bool", "新たに追加したらTrue。既に同じ値があれば何も変えずFalse。", {}),
    ("discard", "指定した値を集合から削除する。", "bool", "削除したらTrue。存在しなければ何も変えずFalse。", {}),
    ("compact", "大量削除後に残った空き枠を取り除き、内部配列を現在の要素数に詰め直す。", "None", "値は返さない。要素・順位・木の形は変わらない。空きがなければ何もしない。列挙中は呼ばない。", {}),
    ("bisect_left", "keyより小さい要素の個数を数える。", "int", "昇順でkey以上の値が初めて現れる位置。全要素がkey未満ならlen(self)、空なら0。値そのものではない。", {}),
    ("bisect_right", "key以下の要素の個数を数える。", "int", "昇順でkeyより大きい値が初めて現れる位置。全要素がkey以下ならlen(self)、空なら0。値そのものではない。", {}),
    ("kth", "昇順でindex番目にある値を取得する。", "object", "登録されている値そのもの。indexが範囲外ならIndexError。", {"index": "0 <= index < len(self)。負の添字は使えない。"}),
    ("ge", "key以上の値のうち最小のものを取得する。", "object", "条件を満たす登録値。なければdefaultをそのまま返す。", {"default": "該当する値がないときの返り値。省略するとNone。"}),
    ("gt", "keyより大きい値のうち最小のものを取得する。", "object", "条件を満たす登録値。keyと等しい値は含めない。なければdefaultをそのまま返す。", {"default": "該当する値がないときの返り値。省略するとNone。"}),
    ("le", "key以下の値のうち最大のものを取得する。", "object", "条件を満たす登録値。なければdefaultをそのまま返す。", {"default": "該当する値がないときの返り値。省略するとNone。"}),
    ("lt", "keyより小さい値のうち最大のものを取得する。", "object", "条件を満たす登録値。keyと等しい値は含めない。なければdefaultをそのまま返す。", {"default": "該当する値がないときの返り値。省略するとNone。"}),
    ("min", "集合の最小値を取得する。", "object", "最小の登録値。空の集合ではIndexError。", {}),
    ("max", "集合の最大値を取得する。", "object", "最大の登録値。空の集合ではIndexError。", {}),
    ("__contains__", "keyが登録されているかをkey in selfで調べる。", "bool", "存在すればTrue、なければFalse。", {}),
    ("__len__", "現在の要素数を取得する。", "int", "重複を数えない登録値の個数。空なら0。", {}),
    ("__iter__", "登録値を昇順に一つずつ列挙する。", "iterator[object]", "各登録値を1回ずつyieldする。空なら何もyieldしない。列挙中は集合を更新しない。", {}),
    ("tolist", "登録値を昇順listにまとめる。", "list[object]", "長さlen(self)の新しいlist。result[i]はkth(i)と同じ値。list自体を変更しても集合は変わらないが、要素はコピーしない。", {}),
    ("__str__", "昇順の登録値listを文字列にする。", "str", "tolist()と同じ内容の文字列表現。集合は変更しない。", {}),
    ("__repr__", "昇順の登録値listを型名付きで表示する。", "str", "TreapSet([...])の形式。集合は変更しない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_treap_module, "TreapSet", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

CLASS_DETAILS_BY_SYMBOL[("algorithm/RangeQueries.py", "Mo")] = {
    "description": "半開区間の問い合わせを、左右の端での要素の追加・削除でまとめて処理する。",
    "argumentDescriptions": {
        "n": "列の長さ。",
        "query_count": "ブロック幅の計算に使う問い合わせ数の見積もり。登録数の上限ではない。",
        "block_size": "左端を分けるブロック幅。正の整数。None なら max(1, int(n / max(1, query_count) ** 0.5))。",
    },
    "constructorCreates": "add_query で区間を登録し、order で処理順、run で各区間の答えを得る。",
}
API_DETAILS_BY_SYMBOL[("algorithm/RangeQueries.py", "Mo", "order")] = {
    "description": "左端のブロック番号の昇順に並べ、偶数ブロックでは右端の昇順、奇数ブロックでは降順に並べる。",
    "returnFormat": "list[tuple[int, int, int]]",
    "returnDescription": "処理順の (left, right, query_id) の列。[left, right) は登録した区間、query_id は add_query の返り値。",
}
_lex_sort_module = "algorithm/SequenceOrdering.py"
CLASS_DETAILS_BY_SYMBOL[(_lex_sort_module, "PointUpdateLexSort")] = {
    "description": "初期列と各代入後の列を辞書順に順位付けする。同じ列は同順位とする。",
    "argumentDescriptions": {"values": "空でない初期列。代入する値を含めて大小比較できること。"},
    "constructorCreates": "初期列を保持する。mutate で代入を登録し、proc で各時点の順位をまとめて求める。",
}
API_DETAILS_BY_SYMBOL[(_lex_sort_module, "PointUpdateLexSort", "mutate")] = {
    "description": "直前の列の 1 要素を置き換える。順位の参照には再度 proc() が必要。",
    "argumentDescriptions": {"position": "代入先の添字。負の添字や列の範囲外は IndexError。", "value": "代入する値。"},
    "returnFormat": "_VersionIterator",
    "returnDescription": "代入直後の列への参照。proc() の後に .rank でその列の順位を得る。",
}
API_DETAILS_BY_SYMBOL[(_lex_sort_module, "PointUpdateLexSort", "count")] = {
    "description": "初期列と各代入後の列を重複も含めて数える。",
    "returnFormat": "int",
    "returnDescription": "mutate の呼び出し回数に 1 を加えた値。",
}
API_DETAILS_BY_SYMBOL[(_lex_sort_module, "PointUpdateLexSort", "last")] = {
    "description": "現在の列を参照する。代入前なら初期列を指す。",
    "returnFormat": "_VersionIterator",
    "returnDescription": "この時点の列への参照。後から代入を追加しても、proc() 後の .rank はこの列の順位を表す。",
}
API_DETAILS_BY_SYMBOL[(_lex_sort_module, "PointUpdateLexSort", "max_sorted_pos")] = {
    "description": "proc() で求めた辞書順の最大順位を返す。",
    "returnFormat": "int",
    "returnDescription": "異なる列の個数から 1 を引いた値。未計算なら RuntimeError。",
}
API_DETAILS_BY_SYMBOL[(_lex_sort_module, "PointUpdateLexSort", "proc")] = {
    "description": "異なる列に辞書順で 0 から連番を付ける。",
    "returnFormat": "list[int]",
    "returnDescription": "長さ count() の列。result[0] は初期列の順位、result[t] は先頭 t 回の代入後の順位。同じ列は同順位。",
}

_floor_module = "number_theory/FloorSum.py"
MODULE_OVERVIEWS[_floor_module] = ("一次式の床和・余りが指定区間に入る整数の個数", "O(log(modulus+1))")
MODULE_CAPABILITIES[_floor_module] = (
    "一次式を正の整数で割り、各項の商を足す。",
    "整数の範囲と余りの範囲を指定し、両方の条件に合う整数を数える。",
)
_floor_args = {
    "modulus": "正の整数 m。一次式を割る数。",
    "multiplier": "一次式 ax+b の係数 a。負でもよい。",
    "addend": "定数項 b。負でもよい。",
}
SEARCH_TERMS_BY_SYMBOL[_floor_module, "floor_sum"] = ("床関数の和", "切り捨て和")
SEARCH_TERMS_BY_SYMBOL[_floor_module, "mod_affine_range_count"] = ("剰余の区間計数", "mod 不等式")
API_DETAILS_BY_SYMBOL[_floor_module, None, "floor_sum"] = {
    "description": "i を 0 から n−1 まで動かし、ai+b を m で割った商を足す。負の商も下に丸める。",
    "argumentDescriptions": {**_floor_args, "n": "足し合わせる項数。0 以上。"},
    "returnFormat": "int",
    "returnDescription": r"$$\sum_{i=0}^{n-1}\left\lfloor (ai+b)/m\right\rfloor$$。n が 0 なら 0。",
}
API_DETAILS_BY_SYMBOL[_floor_module, None, "mod_affine_range_count"] = {
    "description": r"整数 x の範囲と、$$(ax+b)\bmod m$$ の範囲を半開区間で指定する。",
    "argumentDescriptions": {
        **_floor_args,
        "x_start": "整数 x の下限（含む）。負でもよい。",
        "x_limit": "整数 x の上限（含まない）。x_start 以上。",
        "y_start": "余りの下限（含む）。0 以上。",
        "y_limit": "余りの上限（含まない）。y_start 以上 m 以下。",
    },
    "returnFormat": "int",
    "returnDescription": "半開区間 [x_start, x_limit) の整数で、余りが [y_start, y_limit) に入るものの個数。余りが同じでも x が違えば別々に数える。空区間なら 0。",
}

_topo_module = "graph/TopologicalSort.py"
_csr_module = "graph/CSRGraph.py"
_topo_time = "通常 O(V+E)、辞書順最小 O(E+V log(V+1))"
MODULE_OVERVIEWS[_topo_module] = ("トポロジカル順序・辞書順最小・一意性判定", _topo_time)
MODULE_OVERVIEWS[_csr_module] = ("辺を連続配列で持つグラフ・最短路・連結性・トポロジカルソート", "構築 O(V+E)")
MODULE_CAPABILITIES[_topo_module] = (
    "有向辺の始点が終点より前に来るように全頂点を並べる。辞書順最小の順序も選べる。",
    "順序が存在しない場合、1 通りの場合、複数ある場合を区別する。",
)
for _module, _name, _graph in (
    (_topo_module, "topological_sort", "有向グラフの隣接リスト。各辺は行き先の番号、または行き先を先頭とする組。"),
    (_csr_module, "topological_sort_csr", "有向の CSRGraph または隣接リスト。重みは使わない。"),
):
    SEARCH_TERMS_BY_SYMBOL[_module, _name] = ("トポロジカルソート", "DAG", "辞書順最小", "一意性判定", "Kahn")
    COMPLEXITY_BY_MODULE.setdefault(_module, {})[_name] = _topo_time
    API_DETAILS_BY_SYMBOL[_module, None, _name] = {
        "description": "すべての辺の始点が終点より先に来るように頂点を並べる。",
        "argumentDescriptions": {
            "graph": _graph,
            "lexicographical": "True なら辞書順最小。False なら入次数が 0 になった順に選ぶ。",
            "check_unique": "True なら並べ方がちょうど 1 通りかどうかも返す。",
            "in_deg": "各頂点の入次数の列。多重辺もすべて数える。渡した列は変更せず、辺との一致は検査しない。None なら辺から計算。",
        },
        "returnFormat": "list[int] | None | tuple[list[int] | None, bool]",
        "returnDescription": "通常は頂点の順序。閉路があれば None。check_unique=True なら (order, unique) で、閉路は (None, False)、空グラフは ([], True)。",
        "returnParts": (
            {"name": "order", "format": "list[int] | None", "description": "全頂点を 1 回ずつ並べた列。閉路があれば None。"},
            {"name": "unique", "format": "bool", "description": "順序が 1 通りなら True。辞書順最小を選んでも、ほかの順序があれば False。"},
        ),
    }

CLASS_DETAILS_BY_SYMBOL[_csr_module, "CSRGraph"] = {
    "description": "各頂点から出る辺を、行き先・重み・元の辺番号の配列にまとめる。",
    "argumentDescriptions": {
        "n": "頂点数。",
        "edges": "(始点, 終点) または (始点, 終点, 重み) の列。重みのない辺は 1 とする。",
        "directed": "False なら各辺を両方向に登録する。辺列には無向辺を 1 回ずつ書く。",
    },
    "constructorCreates": "頂点 u の出辺は半開区間 [start[u], start[u+1]) に並ぶ。neighbors(u) で列挙できる。",
}
CLASS_DETAILS_BY_SYMBOL[_csr_module, "CSRSCC"] = {
    "description": "有向グラフの互いに行き来できる頂点を強連結成分にまとめる。",
    "argumentDescriptions": {"build_dag": "False なら縮約グラフを作らず、dag は None。"},
    "constructorCreates": "component[v] は頂点 v の成分番号、groups[i] は成分 i の頂点を昇順に並べた列。dag[i] は成分 i から直接移れる別の成分の一覧。",
}
CLASS_DETAILS_BY_SYMBOL[_csr_module, "CSRLowLink"] = {
    "description": "無向グラフの関節点と橋を求める。",
    "argumentDescriptions": {
        "graph": "頂点数、無向の CSRGraph、または両方向の辺を持つ隣接リスト。",
        "edges": "頂点数を渡す場合だけ指定する無向辺の列。1 本につき (u, v) を 1 回書く。",
    },
    "constructorCreates": "articulation は関節点の列、bridge_ids は橋の辺番号の列、bridges は対応する端点の組の列。",
}

for _name, _description, _missing, _args in (
    ("dijkstra_csr", "重みがすべて非負のグラフで、始点からの最短距離と直前の頂点を求める。", "inf",
     {"check_nonnegative": "True なら探索前に全辺を調べ、負の辺があれば ValueError。False は全辺が非負と分かっている場合に限る。"}),
    ("bfs_csr", "辺の重みを無視し、始点からの最小辺数を求める。", "-1", {}),
    ("zero_one_bfs_csr", "重みが 0 か 1 のグラフで、始点からの最短距離を求める。", "inf",
     {"check_weights": "False なら重みの検査を省く。重みは 0 または 1 に限る。"}),
):
    _dist_type = "list[int]" if _name == "bfs_csr" else "list[number]"
    if _name != "zero_one_bfs_csr":
        _args["goal"] = "距離を確定したら打ち切る頂点。ほかの頂点の答えは保証しない。None なら全頂点を調べる。"
    _distance = "distance[v] は v までの距離。未発見なら " + _missing + "。"
    _previous = "previous[v] は経路上で v の直前の頂点。始点と未発見の頂点では -1。"
    API_DETAILS_BY_SYMBOL[_csr_module, None, _name] = {
        "description": _description, "argumentDescriptions": _args,
        "returnFormat": f"tuple[{_dist_type}, list[int]]",
        "returnDescription": _distance + _previous,
        "returnParts": (
            {"name": "distance", "format": _dist_type, "description": _distance},
            {"name": "previous", "format": "list[int]", "description": _previous},
        ),
    }

API_DETAILS_BY_SYMBOL[_csr_module, "CSRGraph", "from_adjacency"]["argumentDescriptions"] = {
    "adjacency": "各頂点から出る辺を行き先または (行き先, 重み) で列挙する。",
    "directed": "False なら同じ重みの逆辺を同数ずつ書く。自己辺は 2 件で 1 本。不一致は ValueError。",
}
for _owner, _name, _desc, _fmt, _ret in (
    ("CSRGraph", "transpose", "各辺の向きを反転する。", "CSRGraph", "有向なら重み・辺番号を保つ新しいグラフ。無向なら自身。"),
    ("CSRGraph", "__len__", "グラフの頂点数を返す。", "int", "頂点数 n。"),
    ("CSRSCC", "same", "2 頂点が互いに到達できるか調べる。", "bool", "同じ強連結成分に属するとき True。"),
    (None, "bipartite_coloring_csr", "無向グラフを隣接頂点が異なる色になるように塗る。", "list[int] | None", "各頂点の色 0 または 1 を頂点番号順に並べた列。奇閉路があれば None。"),
):
    API_DETAILS_BY_SYMBOL[_csr_module, _owner, _name] = {
        "description": _desc, "returnFormat": _fmt, "returnDescription": _ret,
    }
API_DETAILS_BY_SYMBOL[_csr_module, "CSRSCC", "same"]["argumentDescriptions"] = {
    "first": "一方の頂点。", "second": "もう一方の頂点。",
}
API_DETAILS_BY_SYMBOL[_csr_module, "CSRLowLink", "get_edge"] = {
    "description": "辺番号から無向辺の両端を取り出す。",
    "returnFormat": "tuple[int, int]",
    "returnDescription": "頂点数と辺列で構築した場合は入力の順。グラフで構築した場合は小さい頂点が先。",
    "returnParts": (
        {"name": "u", "format": "int", "description": "最初の端点。"},
        {"name": "v", "format": "int", "description": "もう一方の端点。"},
    ),
}
for _name, _kind, _order in (
    ("scc_csr", "強連結成分", "成分間の辺は番号の小さい成分から大きい成分に向かう。"),
    ("connected_components_csr", "連結成分", "各成分の最小頂点が小さい順に番号を付ける。"),
):
    API_DETAILS_BY_SYMBOL[_csr_module, None, _name] = {
        "description": ("有向" if _name == "scc_csr" else "無向") + "グラフを" + _kind + "に分ける。",
        "returnFormat": "tuple[list[int], list[list[int]]]",
        "returnDescription": "(component, groups)。component[v] は頂点 v の成分番号、groups[i] は成分 i の頂点列。" + _order,
        "returnParts": (
            {"name": "component", "format": "list[int]", "description": "頂点番号順の成分番号。"},
            {"name": "groups", "format": "list[list[int]]", "description": "各成分に属する頂点列を成分番号順に並べた列。"},
        ),
    }
API_DETAILS_BY_SYMBOL[_csr_module, None, "scc_ids_csr"] = {
    "description": "有向グラフの強連結成分にトポロジカル順で番号を付ける。",
    "returnFormat": "tuple[int, list[int]]",
    "returnDescription": "(強連結成分の個数, 頂点番号順の成分番号)。成分をまたぐ辺では始点の番号の方が小さい。",
    "returnParts": (
        {"name": "count", "format": "int", "description": "強連結成分の個数。"},
        {"name": "component", "format": "list[int]", "description": "component[v] は頂点 v の成分番号。"},
    ),
}


_lis_module = "algorithm/SequenceAlgorithms.py"
_weighted_lis_module = "optimization/WeightedLIS.py"
API_DETAILS_BY_SYMBOL[(_lis_module, None, "inversion_count")] = {
    "argumentDescriptions": {"values": "順序を比較でき、辞書のキーにできる値の列。"},
    "returnFormat": "int", "returnDescription": "左の値が右の値より大きい添字の組数。同じ値の組は含めない。",
}
API_DETAILS_BY_SYMBOL[(_lis_module, None, "coordinate_compress")] = {
    "argumentDescriptions": {"values": "順序を比較でき、辞書のキーにできる値の列。"},
    "returnFormat": "tuple[list[object], dict[object, int]]",
    "returnDescription": "重複を除いた昇順の列と、元の値をキーとしてその列の添字を引く辞書。",
    "returnParts": (
        {"name": "keys", "format": "list[object]", "description": "異なる値を昇順に並べた列。"},
        {"name": "rank", "format": "dict[object, int]", "description": "rank[x] は keys の中での x の位置。"},
    ),
}
SEARCH_TERMS_BY_SYMBOL[(_lis_module, "lis_lengths")] = ("山型部分列", "各位置のLIS", "最長増加部分列")
SEARCH_TERMS_BY_SYMBOL[(_lis_module, "lis_count")] = ("LISの個数", "最長増加部分列の数え上げ", "最長非減少部分列")
API_DETAILS_BY_SYMBOL[(_lis_module, None, "lis_count")] = {
    "description": "最長増加部分列が何通りあるかを数える。選んだ位置が違えば、値の並びが同じでも別に数える。",
    "argumentDescriptions": {
        "values": "順序を比較できる値の列。",
        "strict": "False なら同じ値を続けて選べる。",
        "mod": "個数を割る正の整数。None なら正確な個数を返す。",
    },
    "returnFormat": "tuple[int, int]",
    "returnDescription": "(長さ, 個数)。空列では空の選び方を 1 通りと数える。mod を指定すると個数だけを余りにする。",
    "returnParts": (
        {"name": "length", "format": "int", "description": "選べる最大の長さ。空列なら 0。"},
        {"name": "count", "format": "int", "description": "最大長を達成する添字列の個数。mod を指定したときはその余り。"},
    ),
}
SEARCH_TERMS_BY_MODULE[_weighted_lis_module] = ("重み付きLIS", "最大和増加部分列", "重み付き最長増加部分列", "Flowers")
MODULE_CAPABILITIES[_weighted_lis_module] = (
    "値の増加条件を満たす部分列で重みの合計を最大化し、選んだ位置を復元する。",
    "各要素を必ず末尾に選ぶ場合の最大重みをまとめて求める。",
)
COMPLEXITY_BY_MODULE[_weighted_lis_module] = {
    "weighted_lis": "期待 O(N log(U+2))、追加空間 O(U+1)、復元時 O(N+1)。U は正の重みを持つ値の種類数",
    "weighted_lis_values": "期待 O(N log(U+2))、追加空間 O(N+1)。U は値の種類数",
}
for _module, _name, _score, _values, _args in (
    (_lis_module, "lis", "最大の長さ", "順序を比較できる値の列。", {}),
    (_weighted_lis_module, "weighted_lis", "重みの合計の最大値", "増加条件を判定する整数列。", {
        "weights": "values と同じ長さの整数列。weights[i] は位置 i を選ぶときの得点。負でもよい。",
        "allow_empty": "True なら何も選ばずに 0 点にできる。False なら1つ以上選ぶ必要があり、空入力は ValueError。",
    }),
):
    API_DETAILS_BY_SYMBOL[(_module, None, _name)] = {
        "description": "元の順序で値が増加するように選び、" + _score + "を求める。",
        "argumentDescriptions": {
            "values": _values, **_args,
            "strict": "True なら狭義増加。False なら同じ値を続けて選べる。",
            "restore": "True なら最適な添字列と値列も1組復元する。",
        },
        "returnFormat": "int | tuple[int, list[int], list[" + ("object" if _name == "lis" else "int") + "]]",
        "returnDescription": _score + "。restore=True なら (" + _score + ", 元の添字列, 選んだ値の列) を返す。",
        "returnParts": (
            {"name": "length" if _name == "lis" else "score", "format": "int", "description": _score + "。"},
            {"name": "indices", "format": "list[int]", "description": "選んだ元の添字を小さい順に並べた列。"},
            {"name": "seq", "format": "list[object]" if _name == "lis" else "list[int]", "description": "選んだ値の列。seq[j] は values[indices[j]]。"},
        ),
    }
    API_DETAILS_BY_SYMBOL[(_module, None, "lis_lengths" if _name == "lis" else "weighted_lis_values")] = {
        "description": "各位置を必ず末尾に使う増加部分列について、" + _score + "を求める。",
        "argumentDescriptions": {"values": _values, "strict": "False なら等しい値も続けて選べる。",
                                 **({"weights": _args["weights"]} if _args else {})},
        "returnFormat": "list[int]",
        "returnDescription": "入力と同じ長さの列。答えの i 番目は位置 i で終わる部分列の" + _score
                             + ("。そこまでの区間全体の最大値とは限らない。" if _name == "lis" else "。末尾の重みが負なら答えも負になり得る。"),
    }

for _method, _description, _returns in (
    ("count_less", "作れる値のうち value 未満のものを数える。", "重複を除いた個数。value 自身は含めない。"),
    ("lower_bound", "作れる値のうち value 以上の最小値を探す。", "該当する値。value と一致する値も含む。見つからなければ -1。"),
    ("predecessor", "作れる値のうち value 未満の最大値を探す。", "該当する値。value 自身は含めず、見つからなければ -1。"),
):
    API_DETAILS_BY_SYMBOL[("linear_algebra/XorBasis.py", "XorBasis", _method)] = {
        "description": _description, "returnFormat": "int", "returnDescription": _returns,
        "argumentDescriptions": {"value": "探索の境界。負の値も指定できる。", "xor": "各値とこの非負整数の XOR を取った後に比較する。"},
    }
SEARCH_TERMS_BY_SYMBOL[("linear_algebra/XorBasis.py", "lower_bound")] = ("後続値", "XOR境界探索")
SEARCH_TERMS_BY_SYMBOL[("linear_algebra/XorBasis.py", "predecessor")] = ("直前の値", "前駆値")

_polya_module = "combinatorics/Polya.py"
SEARCH_TERMS_BY_MODULE[_polya_module] = ("バーンサイドの補題", "ポリアの数え上げ", "首飾り", "数珠", "ブレスレット", "巡回指標", "Burnside")
MODULE_CAPABILITIES[_polya_module] = (
    "輪の玉を塗るとき、回転や反転で一致する塗り方をまとめて数える。",
    "指定した置換群で一致する彩色の数や、重みの合計を求める。",
)
CLASS_DETAILS_BY_SYMBOL[(_polya_module, "Polya")] = {
    "description": "同じ対称性のもとで、色数や重みを変えて彩色を数える。",
    "constructorCreates": "置換をサイクルの長さと個数で分類する。count で彩色数、cycle_index で巡回指標の値を求められる。",
    "argumentDescriptions": {"group": "同じ長さの置換の列。p[i] は位置 i の移動先。恒等置換を含む群の全要素を重複なく渡す。生成元だけでは不可。"},
}
COMPLEXITY_BY_MODULE[_polya_module] = {
    "Polya": "期待 O(G(N+1))。G は置換数、N は位置数",
    "count": "O(D log(N+2))。D は異なるサイクル総数の種類数、N は位置数。多倍長演算のコストは別",
    "cycle_index": "O(1+K log(N+2))。K は各巡回型に含まれる長さの種類数の総和、N は位置数。多倍長演算のコストは別",
    "items": "O(T)。T は巡回型の種類数",
    "__str__": "O(T+出力文字数)。T は巡回型の種類数",
    "__repr__": "O(T+出力文字数)。T は巡回型の種類数",
    "necklace": "O(√n + D log(n+1))、追加空間 O(D)。D は n の約数の個数。多倍長演算のコストは別",
}
_color_args = {"colors": "使える色数。0 以上の整数。全色を使わなくてもよい。",
               "mod": "None なら正確な個数。正整数ならその余り。合成数でもよい。"}
API_DETAILS_BY_SYMBOL[(_polya_module, None, "necklace")] = {
    "description": "輪に並べた玉の塗り方を、回転で一致するものを同じとみなして数える。",
    "argumentDescriptions": {"n": "玉の個数。1 以上。", **_color_args, "flip": "True なら裏返して一致する塗り方も同じとみなす。"},
    "returnFormat": "int", "returnDescription": "区別できる塗り方の個数。mod を指定したときはその余り。",
}
for _method, _description, _fmt, _returns, _args in (
    ("count", "群のいずれかの置換で一致する塗り方を1通りとして数える。", "int", "異なる塗り方の個数。mod を指定したときはその余り。", _color_args),
    ("cycle_index", "各置換のサイクルの重みを掛け合わせ、その積を群全体で平均する。", "int | Fraction", "平均が整数なら int、それ以外なら既約分数。全要素を同じ色数にすると count と一致する。", {"weights": "位置数と同じ長さの整数または Fraction の列。長さ i のサイクル1個には weights[i-1] を使う。"}),
    ("items", "置換を巡回型でまとめ、出現数とともに取り出す。", "list[tuple[tuple[tuple[int, int], ...], int]]", "各要素は (巡回型, 出現数)。巡回型は (サイクル長, 個数) を長さの昇順に並べた組。巡回型の初出順の新しいリスト。", {}),
    ("__str__", "巡回型の内訳を表示する。", "str", "items() と同じ内容の文字列。", {}),
    ("__repr__", "巡回型の内訳を型名付きで表示する。", "str", "Polya([...]) の形式の文字列。", {}),
):
    API_DETAILS_BY_SYMBOL[(_polya_module, "Polya", _method)] = {
        "description": _description, "returnFormat": _fmt, "returnDescription": _returns, "argumentDescriptions": _args,
    }

_subtree = "tree_query/SubtreeIndex.py"
_lca = "tree/LCA.py"
_euler = "tree/EulerTour.py"
_range_graph = "graph/RangeEdgeGraph.py"

SEARCH_TERMS_BY_MODULE[_subtree] = ("親配列", "部分木区間", "行きがけ順", "祖先判定")
SEARCH_TERMS_BY_MODULE[_euler] = ("オイラーツアー", "往復列", "木の経路和")
SEARCH_TERMS_BY_MODULE[_range_graph] = ("区間辺", "区間グラフ", "区間から区間", "セグ木グラフ")
SEARCH_TERMS_BY_SYMBOL[(_lca, "is_ancestor")] = ("祖先判定",)
SEARCH_TERMS_BY_SYMBOL[(_lca, "subtree")] = ("部分木区間", "行きがけ順")
SEARCH_TERMS_BY_SYMBOL[(_range_graph, "original_path")] = ("経路復元", "補助頂点の除去")

MODULE_OVERVIEWS[_subtree] = ("親配列から各部分木を半開区間に変換し、祖先関係を判定する。", "構築 O(N)、区間取得・祖先判定 O(1)")
MODULE_OVERVIEWS[_lca] = ("木や森で最小共通祖先、距離、部分木の区間、経路の共通部分を求める。", "構築 O(N)、各問い合わせ O(1)")
MODULE_OVERVIEWS[_euler] = ("木を往復する順に頂点を記録し、経路和や部分木和に使う区間を求める。", "構築 O(N)、各問い合わせ O(1)")
MODULE_OVERVIEWS[_range_graph] = ("区間内の頂点どうしを同じ費用で結ぶ有向辺をまとめて追加する。", "構築 O(N)、点どうしの辺は O(1)、区間を含む辺は O(log N)")
MODULE_CAPABILITIES[_subtree] = (
    "親配列から隣接リストを作らずに、森の頂点を深さ優先順に並べる。",
    "部分木に含まれる頂点や辺の区間を取得し、祖先関係を調べる。",
)
MODULE_CAPABILITIES[_euler] = (
    "往復列上で、経路和を計算するための2区間と部分木を表す1区間を求める。",
    "最小共通祖先と頂点間の辺数を求める。",
)
MODULE_CAPABILITIES[_range_graph] = (
    "点と区間、区間と区間を結ぶ有向辺を重み付き隣接リストに追加する。",
    "補助頂点を含む経路から、実際に通った元の頂点だけを取り出す。",
)
CLASS_DETAILS_BY_SYMBOL[(_subtree, "SubtreeIndex")] = {
    "description": "親配列だけで部分木の頂点や辺を一区間に並べる。",
    "constructorCreates": "order に訪問順の頂点番号が並ぶ。頂点 v の位置は tin[v]、部分木の直後は tout[v]。根と兄弟はそれぞれ番号順に訪れる。",
    "argumentDescriptions": {"parents": "parents[v] は v の親。各根は -1。範囲外の親や閉路があると ValueError。"},
}
COMPLEXITY_BY_MODULE[_subtree] = {
    "SubtreeIndex": "O(N) 時間・空間", "subtree": "O(1)", "is_ancestor": "O(1)",
    "__len__": "O(1)", "tolist": "O(N)", "__str__": "O(N+出力文字数)", "__repr__": "O(N+出力文字数)",
}
for _path, _cls in ((_subtree, "SubtreeIndex"), (_lca, "LCA")):
    API_DETAILS_BY_SYMBOL[(_path, _cls, "subtree")] = {
        "description": "深さ優先で初めて訪れた順に頂点を一度ずつ並べ、v の部分木の範囲を求める。",
        "argumentDescriptions": {"v": "部分木の根。", "edge": "True のとき、辺の値を子の位置に置くため先頭の v を除く。"},
        "returnFormat": "tuple[int, int]",
        "returnDescription": "半開区間 [l, r) の両端。r - l は部分木の頂点数。edge=True なら部分木内の辺数で、葉では l == r。",
    }
    API_DETAILS_BY_SYMBOL[(_path, _cls, "is_ancestor")] = {
        "description": "u が v の祖先か調べる。",
        "argumentDescriptions": {"u": "祖先の候補。", "v": "子孫の候補。"},
        "returnFormat": "bool", "returnDescription": "u の部分木に v があれば True。自分自身も含み、別の木なら False。",
    }
API_DETAILS_BY_SYMBOL[(_subtree, "SubtreeIndex", "tolist")] = {
    "description": "深さ優先順の頂点番号を取り出す。", "returnFormat": "list[int]",
    "returnDescription": "order のコピー。位置 i の要素が i 番目に訪れた頂点。書き換えても元の順序は変わらない。",
}

CLASS_DETAILS_BY_SYMBOL[(_euler, "EulerTour")] = {
    "description": "行きと帰りの両方を記録し、木の経路和を区間和で計算できるようにする。",
    "argumentDescriptions": {"tree": "木や森の隣接リスト。辺に重みがあっても距離は辺数で数える。", "root": "最初に訪れる木の根。他の成分は最小番号の頂点を根にする。"},
    "constructorCreates": "tour に往復列、down[v] に頂点 v に入る位置、up[v] に親へ戻る位置を持つ。根の up はその成分の末尾の次を指す。",
}
for _method in ("idx", "subtree_interval"):
    API_DETAILS_BY_SYMBOL[(_euler, "EulerTour", _method)] = {
        "description": "往復列で node の部分木を訪れている区間を求める。",
        "argumentDescriptions": {"node": "部分木の根。"},
        "returnFormat": "tuple[int, int]",
        "returnDescription": "半開区間 [down[node], up[node]) の両端。同じ頂点が複数回現れるため、部分木和は初回訪問の位置だけに値を置く。",
    }
for _method, _description, _format, _returns in (
    ("lca", "2頂点の最小共通祖先を求める。", "int", "共通の祖先のうち最も深い頂点の番号。別の木なら -1。"),
    ("distance", "2頂点を結ぶ経路の辺数を求める。", "int", "同じ頂点なら 0、別の木なら -1。それ以外では通る辺の本数。"),
    ("node_intervals", "両端を含む経路上の頂点の和を取る区間を求める。", "list[tuple[int, int]]", "半開区間 [l, r) の両端を2組。別の木なら空リスト。各頂点への進入で足し、親への帰りで引く配列を用意し、2区間の和を足す。最小共通祖先は1回だけ数える。"),
    ("edge_intervals", "経路上の辺の和を取る区間を求める。", "list[tuple[int, int]]", "半開区間 [l, r) の両端を2組。別の木なら空リスト。辺の重みを子への進入で足し、帰りで引く配列を使う。最小共通祖先と親を結ぶ辺は除く。"),
):
    API_DETAILS_BY_SYMBOL[(_euler, "EulerTour", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": {"first": "経路の一端。", "second": "経路の他端。"},
    }

CLASS_DETAILS_BY_SYMBOL[(_range_graph, "RangeEdgeGraph")] = {
    "description": "区間内の頂点をまとめて始点や終点にできる重み付き有向グラフ。",
    "argumentDescriptions": {"n": "元の頂点数。", "zero": "補助辺の重み。費用を加算しない値を指定する。"},
    "constructorCreates": "graph に補助頂点を含む重み付き隣接リストを持つ。graph[u] の各要素は (行き先, 費用)。元の頂点の番号はそのまま使える。",
}
for _method, _description, _arguments in (
    ("add_point_to_point", "source から target への有向辺を1本追加する。", {"source": "始点。", "target": "終点。"}),
    ("add_edge", "source から target への有向辺を1本追加する。", {"source": "始点。", "target": "終点。"}),
    ("add_point_to_range", "source から [left, right) の各頂点へ移動できるようにする。", {"source": "始点。", "left": "終点の範囲の左端。", "right": "終点の範囲の右端。含まない。"}),
    ("add_range_to_point", "[left, right) の各頂点から target へ移動できるようにする。", {"left": "始点の範囲の左端。", "right": "始点の範囲の右端。含まない。", "target": "終点。"}),
    ("add_range_to_range", "[from_left, from_right) のどの頂点からでも [to_left, to_right) の好きな頂点へ移動できるようにする。", {"from_left": "始点の範囲の左端。", "from_right": "始点の範囲の右端。含まない。", "to_left": "終点の範囲の左端。", "to_right": "終点の範囲の右端。含まない。"}),
):
    API_DETAILS_BY_SYMBOL[(_range_graph, "RangeEdgeGraph", _method)] = {
        "description": _description, "returnFormat": "None",
        "returnDescription": "graph を更新する。逆方向の辺は追加しない。",
        "argumentDescriptions": {**_arguments, "cost": "1回の移動にかかる費用。"},
    }
API_DETAILS_BY_SYMBOL[(_range_graph, "RangeEdgeGraph", "original_path")] = {
    "description": "復元した経路から補助頂点を取り除く。",
    "argumentDescriptions": {"path": "graph 上の頂点番号を通過順に並べた列。"},
    "returnFormat": "list[int]",
    "returnDescription": "元の頂点だけを順序と重複を保って並べた新しいリスト。空の経路なら空リスト。範囲外の頂点番号には IndexError。",
}

for _path, _cls, _length in (
    (_euler, "EulerTour", "往復列の長さ。頂点数 N、木の本数 C に対して 2N - C。"),
    (_subtree, "SubtreeIndex", "全頂点の数。森のときはすべての成分の合計。"),
    (_range_graph, "RangeEdgeGraph", "補助頂点を含む現在の頂点数。元の頂点数は g.n。"),
):
    API_DETAILS_BY_SYMBOL[(_path, _cls, "__len__")] = {
        "description": "len で長さを取得する。", "returnFormat": "int", "returnDescription": _length,
    }
for _method, _returns in (
    ("__str__", "order と同じ順に頂点番号を並べた文字列。"),
    ("__repr__", "SubtreeIndex(order=...) の形式で訪問順を示す文字列。"),
):
    API_DETAILS_BY_SYMBOL[(_subtree, "SubtreeIndex", _method)] = {
        "description": "深さ優先順に頂点番号を表示する。", "returnFormat": "str", "returnDescription": _returns,
    }

_diff_module = "shortest_path/DifferenceConstraints.py"
SEARCH_TERMS_BY_MODULE[_diff_module] = ("差分制約", "牛ゲー", "不等式", "実行可能解")
CLASS_DETAILS_BY_SYMBOL[(_diff_module, "DifferenceConstraints")] = {
    "description": "変数間の差の制約と固定値を登録し、整数解と取り得る差の上下限を求める。",
    "argumentDescriptions": {"n": "整数変数の個数。"},
    "constructorCreates": "add・fixで制約を登録し、solveで解、boundsで各変数の差の範囲を取得する。",
}
COMPLEXITY_BY_MODULE[_diff_module] = {
    "DifferenceConstraints": "O(1)時間・空間",
    "add": "償却O(1)時間・最大2辺の追加空間。計算済みのO(N+M)領域を解放する場合はその解放コストを含む",
    "fix": "償却O(1)時間・2辺の追加空間。計算済みのO(N+M)領域を解放する場合はその解放コストを含む",
    "solve": "初回・制約追加後は最悪O(N+NM)時間・O(N+M)空間。全辺非負ならO(N+M)。計算済みならO(N)時間で解のコピーを返す",
    "bounds": "計算済みならO(N+M log(N+M+2))時間・O(N+M)追加空間。未計算ならsolveのコストが別途必要",
    "items": "O(M)時間・追加空間",
    "__str__": "O(M+S)時間。Sは出力文字数",
    "__repr__": "O(M+S)時間。Sは出力文字数",
}
for _method, _description, _format, _returns, _arguments in (
    ("add", "lower <= x[v]-x[u] <= upperを制約へ追加する。", "None", "値を返さない。計算済みの解を無効にする。上下限が矛盾していても登録でき、solveで解なしとなる。", {"u": "引く側の変数。Noneは定数0。", "v": "引かれる側の変数。Noneは定数0。", "upper": "差の上限の整数。上限を含む。Noneなら上限なし。", "lower": "差の下限の整数。下限を含む。Noneなら下限なし。"}),
    ("fix", "1変数を指定した整数へ固定する制約を加える。", "None", "値を返さない。等式の両側を2辺として追加し、計算済みの解を無効にする。", {"vertex": "固定する変数。", "value": "固定値の整数。"}),
    ("solve", "全ての制約を同時に満たす整数値を復元する。", "list[int] | None", "解があれば長さNの新しいlistでresult[v]が変数vの値。全変数の最大化ではない。矛盾すればNone。", {}),
    ("bounds", "各変数とsourceとの差が取り得る最小値・最大値を求める。", "list[tuple[int | None, int | None]]", "長さN。result[v]=(lower, upper)がx[v]-x[source]の範囲で、有限な端点は含む。Noneの側は非有界。矛盾した系ではValueError。", {"source": "差の基準にする変数。Noneなら定数0、すなわち各変数自体の上下限。"}),
    ("items", "登録された上限制約の辺を取得する。", "list[tuple[int | None, int | None, int]]", "(u, v, upper)を登録順で並べた新しいlist。各辺はx[v]-x[u] <= upper。None頂点は定数0。", {}),
    ("__str__", "上限制約の辺listを文字列にする。", "str", "items()の内容の文字列。解の計算や状態変更はしない。", {}),
    ("__repr__", "変数数と制約辺を型名付きで表示する。", "str", "DifferenceConstraints(n=..., constraints=[...])の形式。", {}),
):
    API_DETAILS_BY_SYMBOL[(_diff_module, "DifferenceConstraints", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

_map_module = "ordered_set/OrderedMap.py"
MODULE_OVERVIEWS[_map_module] = ("keyと値を対応付け、key順の列挙・順位・k番目の組を取得する辞書。", "更新・順位検索は期待O(log(N+2))、登録済みの値取得は期待O(1)、列挙O(N)")
CLASS_DETAILS_BY_SYMBOL[(_map_module, "OrderedMap")] = {
    "description": "keyを昇順に管理する辞書。obj[key]では未登録keyの初期値を生成し、get・findでは登録せずに問い合わせる。",
    "argumentDescriptions": {
        "items": "(key, value)の組のiterable。同じkeyは最後の値を保持する。dictならitems()を渡す。keyはhash可能で大小比較できること。",
        "default_factory": "未登録keyへのobj[key]で引数なしで呼ぶ関数。返った値を登録する。既定ではNoneを返す。生成中に同じmapを変更しない。",
    },
    "constructorCreates": "obj[key]への代入で値を更新し、lower_bound・upper_boundでkeyの順位、kth_elementで順位に対応する(key, value)、itemsで昇順の全組を取得できる。",
}
COMPLEXITY_BY_MODULE[_map_module] = {
    "OrderedMap": "期待O(M log(N+2))時間・O(N)空間。Mは入力の組数、Nは異なるkeyの個数",
    "__setitem__": "期待O(log(N+2))",
    "__getitem__": "登録済みは期待O(1)、未登録は期待O(log(N+2))+T。Tはdefault_factoryの実行時間",
    "get": "期待O(1)", "find": "期待O(1)", "erase": "期待O(log(N+2))",
    "lower_bound": "期待O(log(N+2))", "upper_bound": "期待O(log(N+2))",
    "kth_element": "期待O(log(N+2))", "count": "期待O(1)",
    "__contains__": "期待O(1)", "__len__": "O(1)",
    "__iter__": "iterator作成O(1)、全列挙O(N)時間・O(H)追加空間。Hは木の高さ",
    "items": "iterator作成O(1)、全列挙は期待O(N)時間・O(H)追加空間。Hは木の高さ",
    "__str__": "期待O(N+S)時間・O(N+S)追加空間。Sはkey・valueの文字列化の総コストと出力長",
    "__repr__": "期待O(N+S)時間・O(N+S)追加空間。Sはkey・valueの文字列化の総コストと出力長",
}
for _method, _description, _format, _returns, _arguments in (
    ("__setitem__", "obj[key] = valueで値を登録・上書きする。", "None", "値を返さない。同じkeyの古い値は置き換わり、個数は増えない。", {}),
    ("__getitem__", "keyに対応する値を返し、未登録なら初期値を生成して登録する。", "object", "登録済みの値、または新しく登録したdefault_factory()の結果。初期値生成が例外になれば、この読み取りによる追加は行わない。", {}),
    ("get", "mapを変更せず、keyに対応する値を取得する。", "object", "登録済みならその値、未登録ならdefaultをそのまま返す。default_factoryは呼ばない。", {"default": "未登録keyへの返り値。"}),
    ("find", "mapを変更せず、keyと値の組を取得する。", "tuple[object, object] | None", "登録済みなら(key, value)、未登録ならNone。値がNoneでも登録済みなら(key, None)を返す。", {}),
    ("erase", "keyと対応する値を削除する。", "bool", "削除したらTrue、未登録なら何も変えずFalse。", {}),
    ("lower_bound", "指定keyより小さいkeyの個数を返す。", "int", "昇順で指定key以上のkeyが初めて現れる順位。なければlen(self)、空なら0。key自体は返さない。", {}),
    ("upper_bound", "指定key以下のkeyの個数を返す。", "int", "昇順で指定keyより大きいkeyが初めて現れる順位。なければlen(self)、空なら0。key自体は返さない。", {}),
    ("kth_element", "keyの昇順でindex番目の組を取得する。", "tuple[object, object]", "(key, value)の組。範囲外ならIndexError。key・value自体はコピーしない。", {"index": "0 <= index < len(self)。負の添字は使えない。"}),
    ("count", "keyが登録されているかを0か1で返す。", "int", "登録済みなら1、未登録なら0。同じkeyへの代入回数ではない。", {}),
    ("__contains__", "key in selfで登録の有無を調べる。", "bool", "keyが登録済みならTrue。valueがNoneでもTrueになる。", {}),
    ("__len__", "異なるkeyの個数を取得する。", "int", "現在登録されているkeyの個数。空なら0。", {}),
    ("__iter__", "keyを昇順に一つずつ列挙する。", "iterator[object]", "各keyを1回ずつyieldする。valueは返さない。列挙中は追加・削除しない。", {}),
    ("items", "keyと値の組をkeyの昇順に列挙する。", "iterator[tuple[object, object]]", "各要素は(key, value)。空なら何もyieldしない。valueはコピーせず、listが必要ならlist(self.items())とする。", {}),
    ("__str__", "key順に並べた辞書の内容を表示する。", "str", "{key: value, ...}の形式。登録内容や順序は変更しない。", {}),
    ("__repr__", "辞書の内容を型名付きで表示する。", "str", "OrderedMap({key: value, ...})の形式。keyは昇順。", {}),
):
    API_DETAILS_BY_SYMBOL[(_map_module, "OrderedMap", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }
for _method in ("find", "kth_element"):
    API_DETAILS_BY_SYMBOL[(_map_module, "OrderedMap", _method)]["returnParts"] = (
        {"name": "key", "format": "object", "description": "取得したkey。"},
        {"name": "value", "format": "object", "description": "そのkeyに対応する値。Noneも格納できる。"},
    )

_knapsack_arguments = {
    "weights": "各品物の重さを並べた長さ N の非負整数列。重さ 0 も可。",
    "values": "weights と同じ順に各品物の価値を並べた長さ N の列。負の価値も可。",
    "capacity": "重さの総和の上限 C。非負整数。",
}
API_DETAILS_BY_SYMBOL.update({
    ("algorithm/BitAlgorithms.py", None, "bit_indices"): {
        "description": "1 であるビットの位置を昇順に列挙する。",
        "argumentDescriptions": {"mask": "非負整数。"},
        "returnFormat": "iterator[int]",
        "returnDescription": "最下位ビットを第 0 ビットとした位置を 1 つずつ返す。mask が 0 なら空列。",
    },
    ("algorithm/BitAlgorithms.py", None, "submasks"): {
        "description": "mask の表す集合の部分集合を列挙する。",
        "argumentDescriptions": {
            "mask": "非負整数。1 であるビットの位置を集合の要素とする。",
            "include_zero": "False なら空集合を除く。",
        },
        "returnFormat": "iterator[int]",
        "returnDescription": "`x & mask == x` を満たす非負整数 x を降順に返す。include_zero が True なら最後に 0 を返す。",
    },
    ("algorithm/BitAlgorithms.py", None, "supermasks"): {
        "description": "指定したビット幅で、mask の表す集合を含む集合を列挙する。",
        "argumentDescriptions": {
            "mask": "0 以上 `2 ** bit_count` 未満の整数。",
            "bit_count": "全体集合の要素数。0 以上の整数。",
        },
        "returnFormat": "iterator[int]",
        "returnDescription": "`x & mask == mask` を満たす bit_count ビットの非負整数 x を mask から昇順に返す。",
    },
    ("algorithm/BitAlgorithms.py", None, "popcount"): {
        "description": "2 進表記で 1 の個数を数える。",
        "argumentDescriptions": {"value": "非負整数。負なら ValueError。"},
        "returnFormat": "int",
        "returnDescription": "1 であるビットの個数。value が 0 なら 0。",
    },
    ("algorithm/DynamicProgramming.py", None, "knapsack_01"): {
        "description": "各品物を高々 1 回選び、重さの総和ごとに価値の総和の最大値を求める。",
        "argumentDescriptions": _knapsack_arguments.copy(),
        "returnFormat": "list[number | None]",
        "returnDescription": "長さ C+1 の列。result[t] は重さの総和がちょうど t のときの最大値。重さ t を作れなければ None。",
    },
    ("algorithm/DynamicProgramming.py", None, "knapsack_01_max"): {
        "description": "各品物を高々 1 回選び、重さの総和が C 以下となる範囲で価値の総和を最大化する。",
        "argumentDescriptions": _knapsack_arguments.copy(),
        "returnFormat": "number",
        "returnDescription": "価値の総和の最大値。何も選ばない場合も含むため 0 以上。",
    },
    ("algorithm/DynamicProgramming.py", None, "subset_sum_possible"): {
        "description": "各要素を高々 1 回使って作れる部分和を求める。",
        "argumentDescriptions": {
            "values": "非負整数列。同じ値も添字が違えば別々に選べる。",
            "limit": "返す部分和の上限。非負整数で、上限を含む。None なら全ての部分和を扱う。",
        },
        "returnFormat": "int",
        "returnDescription": "作れる和 t に対応する第 t ビットが 1 の整数。空集合の和 0 に対応する最下位ビットは常に 1。",
    },
    ("algorithm/DynamicProgramming.py", None, "subset_sum_restore"): {
        "description": "和が target になるように非負整数列の要素を選ぶ。",
        "argumentDescriptions": {
            "values": "非負整数列。各要素を高々 1 回使える。",
            "target": "求める和 T。非負整数。",
        },
        "returnFormat": "list[int] | None",
        "returnDescription": "選んだ要素の元の添字を昇順に並べた列を 1 つ返す。選び方がなければ None、target が 0 なら空列。",
    },
    ("algorithm/Sorting.py", None, "radix_sort_nonnegative"): {
        "description": "非負整数列を基数ソートで昇順に並べる。",
        "argumentDescriptions": {
            "values": "非負整数列。",
            "bits": "全要素が収まるビット幅。指定幅を超える値があっても例外にならない。",
            "digit_bits": "1 回の整列で扱うビット数。正整数。`2 ** digit_bits` 個のバケットを使う。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "下位ビットから digit_bits ビットずつ安定ソートした新しい列。重複は残る。",
    },
    ("algorithm/Sorting.py", None, "ensure_permutation"): {
        "description": "整数列が置換か判定する。",
        "argumentDescriptions": {"permutation": "長さ N の整数列。"},
        "returnFormat": "bool",
        "returnDescription": "0 以上 N 未満の各整数がちょうど 1 回ずつ現れるなら True。空列も True。",
    },
    ("algorithm/Sorting.py", None, "permute"): {
        "description": "置換に従って列を並べ替える。",
        "argumentDescriptions": {
            "values": "長さ N の列。",
            "permutation": "0 以上 N 未満の添字を並べた長さ N の置換。",
        },
        "returnFormat": "list[object]",
        "returnDescription": "result[i] が values[permutation[i]] である新しい列。元の列は変更しない。",
    },
    ("algorithm/Sorting.py", None, "permute_in_place"): {
        "description": "置換に従って元の列を直接並べ替える。",
        "argumentDescriptions": {
            "values": "要素を書き換えられる長さ N の列。",
            "permutation": "0 以上 N 未満の添字を並べた長さ N の置換。",
        },
        "returnFormat": "list[object]",
        "returnDescription": "並べ替え後の values 自身。第 i 項は並べ替え前の values[permutation[i]]。",
    },
    ("algorithm/Sorting.py", None, "bucket_sort_permutation"): {
        "description": "非負整数キーで安定ソートしたときの元の添字順を求める。",
        "argumentDescriptions": {
            "keys": "長さ N の非負整数列。",
            "maximum": "キーの上限。上限を含む。None なら keys の最大値を使う。",
        },
        "returnFormat": "list[int]",
        "returnDescription": "添字 i を (keys[i], i) の辞書順に並べた長さ N の置換。",
    },
    ("algorithm/Sorting.py", None, "bucket_sort"): {
        "description": "非負整数キーで列を安定ソートする。",
        "argumentDescriptions": {
            "values": "並べ替える要素の列。",
            "key": "key(x) が要素 x の非負整数キーを返す関数。省略時は x 自身を使う。",
            "maximum": "キーの上限。上限を含む。None ならキーの最大値を使う。",
        },
        "returnFormat": "list[object]",
        "returnDescription": "キーの昇順に並べた新しい列。等しいキーを持つ要素は元の順序を保つ。",
    },
})

_fg_module = "graph_connectivity/FunctionalGraph.py"
CLASS_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph"] = {
    "description": "各頂点から出る辺が 1 本の有向グラフを、閉路とそこへ流れ込む木に分解する。",
    "argumentDescriptions": {
        "to": "長さ N の整数列。頂点 v の行き先を to[v] に入れる。各要素は 0 以上 N 未満。自己ループや複数の閉路も可。",
    },
    "constructorCreates": "移動先、最短歩数、2 点から同時に進んだときの合流時刻を調べられる。depth[v] は頂点 v から閉路までの歩数。",
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "move"] = {
    "description": "v から辺を k 回たどる。",
    "argumentDescriptions": {"v": "出発点。", "k": "移動回数。0 以上の整数で、構築時に上限を決める必要はない。"},
    "returnFormat": "int",
    "returnDescription": "k 歩後の頂点番号。0 歩なら v 自身。閉路に入ると何周でも進める。",
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "dist"] = {
    "description": "辺の向きに従って u から v へ行く最小歩数を求める。",
    "argumentDescriptions": {"u": "出発点。", "v": "目的地。"},
    "returnFormat": "int",
    "returnDescription": "到達できなければ -1、同じ頂点なら 0。それ以外は初めて v に着くまでの歩数。",
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "root"] = {
    "description": "v から進んで初めて閉路に入る位置を調べる。",
    "returnFormat": "int",
    "returnDescription": "最初に到達する閉路上の頂点番号。v が閉路上なら v 自身。",
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "in_cycle"] = {
    "description": "v 自身が閉路上にあるか判定する。",
    "returnFormat": "bool",
    "returnDescription": "1 歩以上進んで v に戻れるなら True。自己ループも含む。",
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "cycle_size"] = {
    "description": "v から到達する閉路の長さを求める。",
    "returnFormat": "int",
    "returnDescription": "閉路上の頂点数。閉路に着くまでの道は数えない。自己ループなら 1。",
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "reachable_size"] = {
    "description": "v からたどり着ける異なる頂点を数える。",
    "returnFormat": "int",
    "returnDescription": "出発点を含み、再訪を数えない頂点数。depth[v] + cycle_size(v) に等しい。",
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "get_cycle"] = {
    "description": "v から到達する閉路を辺の向きに沿って取り出す。",
    "returnFormat": "list[int]",
    "returnDescription": "最小の頂点番号から始まる 1 周分のリスト。先頭は末尾に繰り返さない。内部のリストを返すので編集する場合はコピーする。",
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "lca"] = {
    "description": "閉路の辺を除いた木で、u と v の最も近い共通祖先を求める。",
    "returnFormat": "int",
    "returnDescription": "両方から到達できる最初の共通頂点。到着時刻は問わない。root(u) と root(v) が異なれば -1。",
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "subtree"] = {
    "description": "閉路の辺を使わずに v に着ける頂点を、木の行きがけ順で連続した区間として返す。",
    "returnFormat": "tuple[int, int]",
    "returnDescription": "v 自身を含む半開区間 [left, right)。頂点数は right - left。兄弟間の順序は未規定。",
    "returnParts": (
        {"name": "left", "format": "int", "description": "v の位置。vertex_at(left) は v。"},
        {"name": "right", "format": "int", "description": "部分木の最後の頂点の次の位置。区間には含まない。"},
    ),
}
API_DETAILS_BY_SYMBOL[_fg_module, "FunctionalGraph", "vertex_at"] = {
    "description": "部分木の区間内の位置を元の頂点番号に戻す。",
    "argumentDescriptions": {"i": "木の行きがけ順での位置。0 以上 N 未満。"},
    "returnFormat": "int",
    "returnDescription": "位置 i の頂点番号。subtree(v) の各位置に使うと v とその子孫を列挙できる。",
}

_doubling_module = "algorithm/Doubling.py"
CLASS_DETAILS_BY_SYMBOL[(_doubling_module, "Doubling")] = {
    "description": "各頂点から次に移る頂点を前計算し、指定回数後の移動先と出発ごとの値の合計を求める。",
    "argumentDescriptions": {
        "successor": "長さ N の整数列。successor[v] は頂点 v の次の行き先。0 以上 N 未満でなければ IndexError。終点には自己ループを張る。",
        "max_steps": "1 回の問い合わせで移動できる回数の上限 K。負の整数なら ValueError。",
        "values": "頂点 v を出発するたびに values[v] を加える。長さが N でなければ ValueError。省略時は移動先だけを前計算する。",
    },
    "constructorCreates": "jumpで移動先を取得できる。valuesを渡した場合はjump_with_sumで(移動先, 合計)も取得できる。行き先や値の変更には再構築が必要。",
}
API_DETAILS_BY_SYMBOL[(_doubling_module, "Doubling", "jump")] = {
    "description": "vertexからsuccessorをsteps回たどった移動先を返す。",
    "argumentDescriptions": {
        "vertex": "出発点。0 以上 N 未満でなければ IndexError。",
        "steps": "移動回数。0 <= steps <= max_steps の範囲外なら ValueError。",
    },
    "returnFormat": "int",
    "returnDescription": "移動後の頂点番号。steps=0ならvertex自身。呼び出しで開始位置や表の状態は変わらない。",
}
API_DETAILS_BY_SYMBOL[(_doubling_module, "Doubling", "jump_with_sum")] = {
    "description": "移動先と、各移動の出発頂点にある値の合計を返す。",
    "argumentDescriptions": API_DETAILS_BY_SYMBOL[(_doubling_module, "Doubling", "jump")]["argumentDescriptions"].copy(),
    "returnFormat": "tuple[int, number]",
    "returnDescription": "(vertex_after, total)の組。最後の到着時点では値を加えない。同じ頂点を再訪したら出発するたびに加える。steps=0なら(vertex, 0)。valuesを省略して構築した場合は0回でもValueError。",
    "returnParts": (
        {"name": "vertex_after", "format": "int", "description": "jump(vertex, steps)と同じ移動先の頂点番号。"},
        {"name": "total", "format": "number", "description": "steps回の移動で出発した頂点の値を、再訪分も含めて加えた合計。自動でmodは取らない。"},
    ),
}

_erasable_module = "sequence_structure/ErasableHeap.py"
MODULE_OVERVIEWS[_erasable_module] = ("最小値や最大値の取り出し・指定した値の削除", "構築O(N)、先頭の参照O(1)、追加・削除は償却O(log(N+2))")
CLASS_DETAILS_BY_SYMBOL[(_erasable_module, "ErasableHeap")] = {
    "description": "数値を重複込みで保持し、最小値または最大値の取得と、指定した値1個の削除を行う。",
    "argumentDescriptions": {
        "values": "初期値のiterable。整数sizeではない。同じ値は複数個保持できる。比較と符号反転ができる数値を使い、NaNは渡さない。",
        "maximize": "Falseなら最小値、Trueなら最大値をtop・popで取得する。tolistはどちらでも昇順。",
    },
    "constructorCreates": "pushで追加し、eraseで指定した既存値を1個削除できる。topは先頭の値を残して返し、popは取り除いて返す。lenは削除済みを除いた個数。",
}
for _method, _description, _format, _returns, _arguments in (
    ("push", "valueを1個追加する。", "None", "値は返さない。同じ値が既にあっても追加し、個数を1増やす。", {"value": "保持する数値。"}),
    ("erase", "指定した既存値を1個削除する。", "None", "値は返さない。重複している場合は1個だけ減らす。先頭以外の値は内部に削除予約として残る場合がある。", {"value": "現在存在する値。存在確認は行わないため、既に全個数を削除した値や未登録の値を渡さない。"}),
    ("top", "先頭の値を削除せず取得する。", "number", "maximize=Falseなら最小値、Trueなら最大値。空ならIndexError。", {}),
    ("pop", "先頭の値を1個取り除いて返す。", "number", "削除した最小値、maximize=Trueなら最大値。空ならIndexError。", {}),
    ("__len__", "現在残っている値の個数を返す。", "int", "重複を数え、削除予約済みの値は数えない個数。内部配列の長さではない。", {}),
    ("tolist", "削除済みの値を除き、昇順で列挙する。", "list[number]", "長さlen(self)の新しいlist。重複を残した昇順で、maximize=Trueでも昇順。状態を変更しない。値のhashが計算できる必要がある。", {}),
    ("__str__", "現在の値を昇順のlist形式で表示する。", "str", "tolist()と同じ値の列。削除予約は表示しない。", {}),
    ("__repr__", "現在の値を型名付きで表示する。", "str", "ErasableHeap([...])の形式。値は昇順で、maximizeの設定はこの表記には含まない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_erasable_module, "ErasableHeap", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

_swag_deque_module = "sequence_structure/SWAGDeque.py"
CLASS_DETAILS_BY_SYMBOL[(_swag_deque_module, "SWAGDeque")] = {
    "description": "両端から追加・削除できる列の全体を、左から右の順序で集約する。",
    "argumentDescriptions": {
        "op": "op(left, right)で左側の列の集約値と右側の列の集約値を結合する。結合則を満たし、引数を書き換えないこと。交換則や逆演算は不要。",
        "identity": "op(identity, x)=op(x, identity)=xとなる単位元。空のfoldがそのまま返す値。",
    },
    "constructorCreates": "空の列を作る。appendleft・appendで左端・右端へ追加し、popleft・popで左端・右端を削除する。foldで現在の全要素の集約値を取得できる。",
}
for _method, _description, _format, _returns, _arguments in (
    ("appendleft", "列の左端へvalueを1個追加する。", "None", "値は返さない。追加した要素が新しい先頭になり、長さを1増やす。", {"value": "opで集約できる要素。追加後は内容を書き換えない。"}),
    ("append", "列の右端へvalueを1個追加する。", "None", "値は返さない。追加した要素が新しい末尾になり、長さを1増やす。", {"value": "opで集約できる要素。追加後は内容を書き換えない。"}),
    ("popleft", "列の左端の1要素を取り除く。", "object", "取り除いた要素そのもの。全体の集約値ではない。空ならIndexError。", {}),
    ("pop", "列の右端の1要素を取り除く。", "object", "取り除いた要素そのもの。全体の集約値ではない。空ならIndexError。", {}),
    ("fold", "現在の全要素を左端から右端の順に集約する。", "object", "現在の列をaとするとop(...op(a[0], a[1]), ..., a[-1])に等しい値。空ならidentity、1要素ならその要素。列を削除・変更しない。", {}),
    ("__len__", "現在の列の要素数を返す。", "int", "追加済みで、まだ取り除いていない要素の個数。", {}),
    ("tolist", "現在の要素を左端から右端の順に取り出す。", "list[object]", "長さlen(self)の新しいlist。result[0]が次のpopleft、result[-1]が次のpopで取り除く要素。listは浅いコピーで、要素自体は共有する。", {}),
    ("__str__", "現在の列を文字列で表示する。", "str", "tolist()と同じ要素列の文字列表現。集約値や内部stackは表示しない。", {}),
    ("__repr__", "現在の列を型名付きで表示する。", "str", "SWAGDeque([...])の形式。表示後も両端の追加・削除・集約を続けられる。", {}),
):
    API_DETAILS_BY_SYMBOL[(_swag_deque_module, "SWAGDeque", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

_swag_module = "sequence_structure/SWAGQueue.py"
CLASS_DETAILS_BY_SYMBOL[(_swag_module, "SWAGQueue")] = {
    "description": "末尾へ追加・先頭から削除する列の全体を、順序を保って集約する。",
    "argumentDescriptions": {
        "op": "op(left, right)で左側の列の集約値と右側の列の集約値を結合する。結合則を満たし、引数を書き換えないこと。交換則や逆演算は不要。",
        "identity": "op(identity, x)=op(x, identity)=xとなる単位元。空のfoldがそのまま返す値。",
    },
    "constructorCreates": "空のキューを作る。appendで末尾に追加、popleftで先頭を削除し、foldで現在の全要素を集約できる。固定長の窓なら、追加後に長さを超えた分を先頭から取り除く。",
}
for _method, _description, _format, _returns, _arguments in (
    ("append", "列の末尾へvalueを1個追加する。", "None", "値は返さない。既存の要素の順序は変えず、長さを1増やす。", {"value": "opで集約できる要素。追加後は内容を書き換えない。"}),
    ("popleft", "列の先頭の1要素を取り除く。", "object", "取り除いた要素そのもの。全体の集約値ではない。空ならIndexError。", {}),
    ("fold", "現在の全要素を先頭から末尾の順に集約する。", "object", "現在の列をaとするとop(...op(a[0], a[1]), ..., a[-1])に等しい値。空ならidentity、1要素ならその要素。列を削除・変更しない。", {}),
    ("__len__", "現在の列の要素数を返す。", "int", "追加済みで、まだ取り除いていない要素の個数。", {}),
    ("tolist", "現在の要素を先頭から末尾の順に取り出す。", "list[object]", "長さlen(self)の新しいlist。result[0]が次のpopleftで取り除く要素。listは浅いコピーで、要素自体は共有する。", {}),
    ("__str__", "現在の列を文字列で表示する。", "str", "tolist()と同じ要素列の文字列表現。集約値や内部stackは表示しない。", {}),
    ("__repr__", "現在の列を型名付きで表示する。", "str", "SWAGQueue([...])の形式。表示後も追加・削除・集約を続けられる。", {}),
):
    API_DETAILS_BY_SYMBOL[(_swag_module, "SWAGQueue", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

_fast_set = "ordered_set/FastSet.py"
SEARCH_TERMS_BY_MODULE[_fast_set] = ("predecessor set", "後継要素", "先行要素", "64分木", "ビット列から構築")
MODULE_CAPABILITIES[_fast_set] = (
    "使える番号を追加・削除し、指定値以上で最初に使える番号と、指定値以下で最後に使える番号を探せる。",
    "整数列・全番号・0/1列から作れる。同じ番号は一度だけ数える。",
)
CLASS_DETAILS_BY_SYMBOL[(_fast_set, "FastSet")] = {
    "description": "範囲が決まった整数を重複なしで管理し、前後の登録済みの値を検索する。",
    "argumentDescriptions": {
        "size": "整数の範囲の上限。0以上で、size自体は含まない。",
        "values": "最初に登録する0以上size未満の整数列。重複はまとめる。全登録はrange(size)、0/1列は別のfrom_bitsを使う。",
    },
    "constructorCreates": "valuesだけが登録された集合を作る。addとdiscardで登録を変更し、nextとprevで指定値の前後を探せる。",
}
COMPLEXITY_BY_MODULE[_fast_set] = {
    "FastSet": "O(1+N/64+M)時間・O(1+N/64)領域。Nはsize、Mは初期値の個数。range(size)ならO(1+N/64)時間",
    "from_bits": "O(N+1)時間・O(1+N/64)領域。Nは0/1列の長さ",
}
API_DETAILS_BY_SYMBOL[(_fast_set, "FastSet", "from_bits")] = {
    "description": "0/1列で1になっている位置をまとめて登録する。",
    "argumentDescriptions": {"bits": "左端が0番のstrまたはbytes。空でもよい。0と1以外の文字や改行があるとValueError。"},
    "returnFormat": "FastSet",
    "returnDescription": "bitsの長さを上限とする新しい集合。例えば'1010'なら0と2が登録され、追加・削除と前後の検索ができる。",
}
for _method, _description, _format, _returns, _arg, _cost in (
    ("add", "整数を1個登録する。", "bool", "新しく登録したらTrue、登録済みならFalse。範囲外はIndexError。", "0以上size未満の整数。", "O(log_64(N+2))"),
    ("discard", "指定した整数を集合から取り除く。", "bool", "取り除いたらTrue。未登録または範囲外ならFalse。", "削除する整数。", "O(log_64(N+2))"),
    ("next", "value以上で最小の登録済みの整数を探す。", "int", "valueが登録済みならvalue自身。条件を満たす値がなければ-1。", "下限。value自身を含める。", "O(log_64(N+2))"),
    ("prev", "value以下で最大の登録済みの整数を探す。", "int", "valueが登録済みならvalue自身。条件を満たす値がなければ-1。", "上限。value自身を含める。", "O(log_64(N+2))"),
    ("min", "登録済みの最小値を返す。", "int", "集合の最小値。空ならValueError。", "", "O(log_64(N+2))"),
    ("max", "登録済みの最大値を返す。", "int", "集合の最大値。空ならValueError。", "", "O(log_64(N+2))"),
    ("__contains__", "valueが登録済みかを調べる。", "bool", "登録済みならTrue、未登録または範囲外ならFalse。", "調べる整数。", "O(1)"),
    ("__len__", "登録済みの個数を数える。", "int", "重複を除いた整数の個数。", "", "O(1)"),
    ("tolist", "集合を昇順に列挙する。", "list[int]", "登録済みの整数を小さい順に並べた新しいリスト。", "", "O((K+1) log_64(N+2))。Kは登録数"),
    ("__str__", "登録済みの整数を昇順に表示する。", "str", "昇順リストの文字列表現。", "", "O((K+1) log_64(N+2))。Kは登録数"),
    ("__repr__", "型名を付けて集合を表示する。", "str", "FastSet([...])の形式で、中身は昇順。", "", "O((K+1) log_64(N+2))。Kは登録数"),
):
    API_DETAILS_BY_SYMBOL[(_fast_set, "FastSet", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns,
        "argumentDescriptions": {"value": _arg} if _arg else {},
    }
    COMPLEXITY_BY_MODULE[_fast_set][_method] = _cost

_grid = "shortest_path/GridBFS.py"
MODULE_OVERVIEWS[_grid] = ("迷路の最短距離・複数始点・経路復元", "上下左右の探索 O(HW+S)、経路復元 O(L+1)")
MODULE_CAPABILITIES[_grid] = (
    "各マスまでの距離を、始点が複数なら最も近い始点から求める。",
    "ゴールまでの距離と最短経路を求める。距離表があれば再探索せずに経路を取り出せる。",
)
SEARCH_TERMS_BY_MODULE[_grid] = ("迷路", "グリッド", "多始点BFS", "複数始点", "経路復元", "multi-source BFS")
_grid_args = {
    "grid": "高さ H、幅 W の長方形。文字列のリストや数値の二次元配列。",
    "start": "1 マスの (行, 列) またはその列。壁と重複は無視する。空でもよい。",
    "moves": "1 歩で移動できる (行の差, 列の差) の列。既定は上下左右。移動先だけを判定する。",
    "blocked": "壁を表す値。",
}
_grid_goal = "ゴールの (行, 列)。"
_grid_cost = "O(HW+S)（上下左右）。移動方向 K 個なら O(HW(1+K)+S)。S は始点数"
COMPLEXITY_BY_MODULE[_grid] = {
    "grid_bfs": _grid_cost, "grid_shortest_path": _grid_cost,
    "grid_path": "O((L+1)(K+1))。L は移動回数、K は移動方向数。上下左右なら O(L+1)",
}
API_DETAILS_BY_SYMBOL[_grid, None, "grid_bfs"] = {
    "description": "壁を避け、各マスへ最も少ない歩数で行ける始点からの距離を求める。",
    "argumentDescriptions": _grid_args,
    "returnFormat": "list[list[int]]",
    "returnDescription": "盤面と同じ形の距離表。dist[r][c] は (r, c) までの最短移動回数。始点は 0、壁と到達不能なマスは -1。",
}
API_DETAILS_BY_SYMBOL[_grid, None, "grid_shortest_path"] = {
    "description": "最寄りの始点からゴールまでの移動回数を求める。必要なら最短経路も返す。",
    "argumentDescriptions": {**_grid_args, "goal": _grid_goal, "restore": "True なら経路も返す。"},
    "returnFormat": "int | tuple[int, list[tuple[int, int]]]",
    "returnDescription": "通常は距離 d。restore=True なら (d, path)。到達できないときは -1 または (-1, [])。",
    "returnParts": (
        {"name": "d", "format": "int", "description": "ゴールまでの最短移動回数。到達できなければ -1。"},
        {"name": "path", "format": "list[tuple[int, int]]", "description": "始点からゴールまでの (行, 列) を両端を含めて並べたもの。到達できなければ空。"},
    ),
}
API_DETAILS_BY_SYMBOL[_grid, None, "grid_path"] = {
    "description": "距離表をゴールから逆にたどり、最短経路を 1 本復元する。",
    "argumentDescriptions": {"distance": "grid_bfs が返した距離表。", "goal": _grid_goal,
                             "moves": "距離表を作ったときと同じ移動規則。逆向きに直す必要はない。"},
    "returnFormat": "list[tuple[int, int]]",
    "returnDescription": "始点からゴールまで順に並べた (行, 列) のリスト。始点がゴールなら 1 マス、到達不能なら空。",
}

_z_module = "string/ZAlgorithm.py"
MODULE_OVERVIEWS[_z_module] = ("各位置から先頭と一致する長さを求める", "O(N)")
MODULE_CAPABILITIES[_z_module] = (
    "各位置から読み始めたとき、先頭と何要素連続で一致するかを求める。",
)
SEARCH_TERMS_BY_MODULE[_z_module] = ("Z 配列", "Z 関数")
_pf_module = "string/PrefixFunction.py"
MODULE_OVERVIEWS[_pf_module] = ("周期・先頭と末尾の一致長・接頭辞ごとの出現回数", "O(N)、別の本文を指定すると O(N+M)")
MODULE_CAPABILITIES[_pf_module] = (
    "列全体の周期を列挙する。末尾までちょうど繰り返せる周期だけにも絞れる。",
    "先頭と末尾が一致する長さをすべて求める。",
    "各接頭辞が元の列や別の本文に何回現れるかを、重なりも含めて数える。",
)
SEARCH_TERMS_BY_MODULE[_pf_module] = ("繰り返し単位", "最小周期", "原始根", "反復文字列")
SEARCH_TERMS_BY_SYMBOL[_pf_module, "borders"] = ("共通接頭辞接尾辞", "ボーダー")
SEARCH_TERMS_BY_SYMBOL[_pf_module, "prefix_counts"] = ("prefix occurrences", "接頭辞の頻度", "KMP")
_z_args = {"sequence": "長さ N の文字列、バイト列、または要素の等値比較ができる配列。"}
_period_args = {**_z_args, "exact": "True なら列全体を同じ長さのブロックに余りなく分けられる周期に限る。"}
COMPLEXITY_BY_MODULE[_z_module] = {}
COMPLEXITY_BY_MODULE[_pf_module] = {
    "prefix_function": "O(N) 時間・空間",
    "prefix_counts": "O(N+M) 時間、返り値を含め O(N+1) 空間",
}
API_DETAILS_BY_SYMBOL[_pf_module, None, "prefix_counts"] = {
    "description": "先頭から取った各長さの部分列が本文に連続して現れる回数を、重なりも含めて数える。",
    "argumentDescriptions": {
        "sequence": "接頭辞を取り出す長さ N の文字列、バイト列、または配列。",
        "text": "出現を数える長さ M の本文。省略すると sequence 自身を使う。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "長さ N+1。counts[k] は sequence[:k] が本文に現れる回数。空列は両端を含む M+1 箇所。本文より長い接頭辞の回数は 0。",
}
for _name, _desc, _args, _fmt, _ret in (
    ("z_algorithm", "各位置から先頭と何要素続けて一致するかを求める。", _z_args, "list[int]",
     "長さ N の配列。z[i] は sequence と sequence[i:] の最長共通接頭辞の長さ。空列なら []、それ以外は z[0] = N。"),
    ("periods", "列を右にずらしたとき、重なる部分がすべて一致するずらし幅を列挙する。", _period_args, "list[int]",
     "1 以上 N 以下の周期を昇順に並べたリスト。空列では []、それ以外では最後は必ず N。"),
    ("min_period", "先頭の何要素を繰り返せば列を作れるか、その最小の長さを求める。", _period_args, "int",
     "条件を満たす最小の正の周期。空列では 0。exact=True で短い単位に分けられなければ N。"),
    ("borders", "先頭と末尾から同じ長さを取ったときに一致する長さを列挙する。", _z_args, "list[int]",
     "sequence[:k] と sequence[-k:] が等しい 0 < k < N を昇順に並べたリスト。重なりも許し、該当しなければ []。"),
):
    _module = _z_module if _name == "z_algorithm" else _pf_module
    COMPLEXITY_BY_MODULE[_module][_name] = "O(N) 時間・空間"
    API_DETAILS_BY_SYMBOL[_module, None, _name] = {
        "description": _desc, "argumentDescriptions": _args, "returnFormat": _fmt, "returnDescription": _ret,
    }

_bit_set = "ordered_set/BitSet.py"
MODULE_OVERVIEWS[_bit_set] = ("ビット列の区間更新・1 の個数・前後の探索", "区間カウントは前計算後 O(1)、通常 O(1+N/W)")
MODULE_CAPABILITIES[_bit_set] = (
    "ビット列の一部を 0 や 1 で埋めるか、まとめて反転する。",
    "指定区間にある 1 の個数と、指定位置の前後で 1 が立つ位置を調べる。",
)
SEARCH_TERMS_BY_MODULE[_bit_set] = ("ビット集合", "区間反転", "ビットベクトル", "popcount", "集合演算")
SEARCH_TERMS_BY_SYMBOL[_bit_set, "count"] = ("区間ビット数", "range popcount")
CLASS_DETAILS_BY_SYMBOL[_bit_set, "BitSet"] = {
    "description": "長さ N のビット列を整数で持つ。位置 0 は最下位ビット。",
    "argumentDescriptions": {"size": "ビット数 N。0 以上。", "value": "初期値の下位 N ビットを使う。"},
    "constructorCreates": "一点・区間を更新できる固定長のビット列。count で 1 の個数、tolist で 1 が立つ位置を取得できる。",
}
_bs_time = "O(1+N/W)"
_bs_point = {"index": "位置 i。0 ≤ i < N。"}
_bs_range = {"left": "区間の左端。含む。", "right": "区間の右端。含まない。"}
_bs_value = {"value": "True で 1、False で 0。"}
_bs_other = {"other": "もう一方の BitSet。短い方の上位を 0 で埋める。"}
_bs_shift = {"shift": "移動するビット数。0 以上。"}
_bs_both = "長い方と同じ幅の新しいビット列。"
COMPLEXITY_BY_MODULE[_bit_set] = {"BitSet": "O(1+N/W) 時間・空間。W は整数を一度に処理するビット数"}
for _name, _time, _description, _format, _returns, _args in (
    ("set", _bs_time, "一つのビットを書き換える。", "None", "指定位置だけが value になる。", {**_bs_point, **_bs_value}),
    ("reset", _bs_time, "指定したビットを 0 にする。", "None", "引数なしなら全体を 0 にする。", {"index": "消す位置。None なら全体。"}),
    ("flip", _bs_time, "0 と 1 を入れ替える。", "None", "指定位置、または列全体を反転する。", {"index": "反転する位置。None なら全体。"}),
    ("set_range", _bs_time, "半開区間 [left, right) を同じ値で埋める。", "None", "区間内がすべて value になる。", {**_bs_range, **_bs_value}),
    ("flip_range", _bs_time, "半開区間 [left, right) のビットを反転する。", "None", "区間内の 0 は 1 に、1 は 0 になる。", _bs_range),
    ("get", _bs_time, "指定位置のビットを読む。", "int", "その位置の値 0 または 1。", _bs_point),
    ("build_rank", "O(1+N/32) 時間・空間", "今の列に対して、32 ビットごとに 1 の累積個数を求める。", "None", "次の更新まで count が定数時間になる。ビット列は変わらない。", {}),
    ("count", "前計算後 O(1)、未構築・更新後 O(1+N/W)", "半開区間 [left, right) に含まれる 1 を数える。", "int", "区間内で 1 が立つ位置の個数。空区間なら 0。", {"left": "含む左端。", "right": "含まない右端。None なら N。"}),
    ("any", "O(1)", "1 が一つでもあるか調べる。", "bool", "1 があれば True。長さ 0 なら False。", {}),
    ("all", _bs_time, "すべての位置が 1 か調べる。", "bool", "0 がなければ True。長さ 0 でも True。", {}),
    ("find_next", _bs_time, "指定位置を含めて大きい番号へ 1 を探す。", "int", "index 以上で 1 が立つ最小の位置。なければ -1。", {"index": "探索を始める下限。負なら 0 から探す。"}),
    ("find_prev", _bs_time, "指定位置を含めて小さい番号へ 1 を探す。", "int", "index 以下で 1 が立つ最大の位置。なければ -1。", {"index": "探索を始める上限。N 以上なら末尾から探す。"}),
    ("__getitem__", _bs_time, "s[i] で位置 i のビットを読む。", "int", "位置 i の値 0 または 1。", _bs_point),
    ("__len__", "O(1)", "ビット列の幅を返す。", "int", "0 の位置も含む長さ N。", {}),
    ("__int__", "O(1)", "ビット列を非負整数として読む。", "int", "位置 i のビットの重みを 2 の i 乗とした値。", {}),
    ("__and__", _bs_time, "両方で 1 が立つ位置を残す。", "BitSet", _bs_both, _bs_other),
    ("__or__", _bs_time, "少なくとも片方で 1 が立つ位置を残す。", "BitSet", _bs_both, _bs_other),
    ("__xor__", _bs_time, "片方だけで 1 が立つ位置を残す。", "BitSet", _bs_both, _bs_other),
    ("__invert__", _bs_time, "すべてのビットを反転した列を作る。", "BitSet", "元の列を変更せず、幅 N の反転結果を返す。", {}),
    ("__lshift__", _bs_time, "各ビットを大きい番号へずらす。", "BitSet", "幅 N の新しい列。上位のはみ出た分を捨て、下位は 0 で埋める。", _bs_shift),
    ("__rshift__", _bs_time, "各ビットを小さい番号へずらす。", "BitSet", "幅 N の新しい列。下位のはみ出た分を捨て、上位は 0 で埋める。", _bs_shift),
    ("tolist", "O(1+N/8+K)", "1 が立つ位置を列挙する。", "list[int]", "位置を昇順に並べた長さ K のリスト。K は 1 の個数。", {}),
    ("__str__", "O(1+N/8+L)", "1 が立つ位置を昇順に表示する。", "str", "tolist() の文字列表現。L は出力の文字数。", {}),
    ("__repr__", "O(1+N/8+L)", "1 が立つ位置を型名付きで表示する。", "str", "BitSet([...]) の形式。L は出力の文字数。", {}),
):
    COMPLEXITY_BY_MODULE[_bit_set]["BitSet." + _name] = _time
    API_DETAILS_BY_SYMBOL[_bit_set, "BitSet", _name] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _args,
    }

_td = "tree/TreeDiameter.py"
MODULE_OVERVIEWS[_td] = ("木の直径と経路・各頂点からの最遠点・木の中心", "各操作 O(N)")
MODULE_CAPABILITIES[_td] = (
    "最も遠い 2 頂点を結ぶ経路とその長さを求める。",
    "すべての頂点について、最も遠い頂点の番号とそこまでの距離を求める。",
    "木の中心を頂点に限って求めるか、辺の途中にも置けるものとして求める。",
)
SEARCH_TERMS_BY_MODULE[_td] = ("木の直径", "最遠点", "離心度", "木の中心", "eccentricity")
COMPLEXITY_BY_MODULE[_td] = dict.fromkeys(
    ("tree_diameter", "diameter", "tree_farthest", "tree_center", "tree_metric_center"), "O(N) 時間・空間"
)
_td_tree = {"tree": "無向木の隣接リスト。各辺を両端に、行き先または (行き先, 非負の重み) で入れる。"}
API_DETAILS_BY_SYMBOL[_td, None, "tree_diameter"] = {
    "description": "木の直径を求め、両端を結ぶ経路を一つ復元する。",
    "argumentDescriptions": _td_tree,
    "returnFormat": "tuple[number, list[int]]",
    "returnDescription": "(length, path)。空の木では (0, [])。",
    "returnParts": (
        {"name": "length", "format": "number", "description": "経路上の辺の重みの合計。重みを省略した辺は 1 と数える。"},
        {"name": "path", "format": "list[int]", "description": "一方の端からもう一方の端まで、両端を含む頂点列。"},
    ),
}
API_DETAILS_BY_SYMBOL[_td, None, "diameter"] = {
    "description": "木の直径の長さだけを求める。",
    "argumentDescriptions": _td_tree,
    "returnFormat": "number", "returnDescription": "2 頂点間の距離の最大値。空の木では 0。",
}
API_DETAILS_BY_SYMBOL[_td, None, "tree_farthest"] = {
    "description": "各頂点を出発点として、辺の重みの合計が最大になる単純パスの長さと終点を求める。",
    "argumentDescriptions": {"tree": "無向木の隣接リスト。各辺を両端に、行き先または (行き先, 重み) で入れる。負の重みも可。"},
    "returnFormat": "tuple[list[number], list[int]]",
    "returnDescription": "(dist, to)。どちらも頂点数と同じ長さ。空の木では ([], [])。",
    "returnParts": (
        {"name": "dist", "format": "list[number]", "description": "dist[v] は頂点 v からの最大経路和。移動しない場合の 0 も候補に含める。"},
        {"name": "to", "format": "list[int]", "description": "to[v] は dist[v] を達成する終点のうち、番号が最小の頂点。"},
    ),
}
API_DETAILS_BY_SYMBOL[_td, None, "tree_center"] = {
    "description": "最も遠い頂点までの辺数が最小になる頂点をすべて求める。",
    "argumentDescriptions": {"tree": "無向木の隣接リスト。重み付きでもすべての辺を長さ 1 として扱う。"},
    "returnFormat": "list[int]",
    "returnDescription": "中心が一つならその頂点、二つなら両方の頂点を番号の昇順に並べたリスト。空の木では []。",
}
API_DETAILS_BY_SYMBOL[_td, None, "tree_metric_center"] = {
    "description": "辺の途中にも中心を置けるとき、最も遠い頂点までの距離を最小にする位置を求める。",
    "argumentDescriptions": _td_tree,
    "returnFormat": "tuple[number, tuple[int, int, number]]",
    "returnDescription": "(radius, location)。空の木では (0, (-1, -1, 0))。",
    "returnParts": (
        {"name": "radius", "format": "number", "description": "中心から最遠点までの距離。直径の半分。"},
        {"name": "location", "format": "tuple[int, int, number]", "description": "(u, v, offset) は u から v へ向かって offset 進んだ位置。頂点 u が中心なら (u, u, 0)。"},
    ),
}

_perm_module = "combinatorics/Permutations.py"
MODULE_OVERVIEWS[_perm_module] = ("辞書順で前後の順列に移動・重複を除いて列挙", "前後に 1 回移動 O(N)")
MODULE_CAPABILITIES[_perm_module] = (
    "今の並びを辞書順で一つ後または一つ前の並びに書き換える。",
    "同じ値を含む列から、長さを指定して異なる並びを一度ずつ取り出す。",
)
SEARCH_TERMS_BY_MODULE[_perm_module] = ("次の順列", "前の順列", "部分順列", "多重集合の順列", "重複なし")
COMPLEXITY_BY_MODULE[_perm_module] = {
    "next_permutation": "最悪 O(N) 時間、追加領域 O(1)",
    "prev_permutation": "最悪 O(N) 時間、追加領域 O(1)",
    "distinct_permutations": "準備 O(N log N)、1 件あたり償却 O(r+1)、追加領域 O(N)",
}
for _name, _direction, _end, _reset in (
    ("next_permutation", "次", "最後", "昇順"),
    ("prev_permutation", "前", "先頭", "降順"),
):
    API_DETAILS_BY_SYMBOL[_perm_module, None, _name] = {
        "description": f"リスト a を辞書順で一つ{_direction}の並びに書き換える。",
        "argumentDescriptions": {"a": "大小を比較できる N 要素のリスト。同じ値が複数あってもよい。"},
        "returnFormat": "bool",
        "returnDescription": f"{_direction}の並びに移れたら True。すでに{_end}なら a を{_reset}に戻して False。空や 1 要素でも False。",
    }
API_DETAILS_BY_SYMBOL[_perm_module, None, "distinct_permutations"] = {
    "description": "入力から r 個を取り出して並べる方法を、同じ並びを除いて辞書順に列挙する。",
    "argumentDescriptions": {
        "values": "大小を比較できる N 要素の列。各値は入力に含まれる回数まで使える。",
        "r": "並べる個数。省略時は全要素を使う。負の整数なら ValueError。",
    },
    "returnFormat": "Iterator[tuple[T, ...]]",
    "returnDescription": "長さ r のタプルを辞書順の小さい方から一つずつ返す。r = 0 なら空タプル 1 個、r > N なら 0 個。",
}

_assignment = "graph_matching/Hungarian.py"
MODULE_CAPABILITIES[_assignment] = (
    "各行から一つずつ、同じ列を二度使わずに選ぶ。合計を最小にも最大にもできる。",
    "列のほうが多い行列にも使える。各行でどの列を選んだかが分かる。",
)
SEARCH_TERMS_BY_MODULE[_assignment] = ("割当問題", "割り当て問題", "ハンガリアン法", "assignment problem",
                                       "重み付き二部マッチング", "Jonker-Volgenant")
for _name, _goal in (("hungarian", "最小"), ("hungarian_max", "最大")):
    API_DETAILS_BY_SYMBOL[_assignment, None, _name] = {
        "description": "各行に異なる列を割り当て、選んだ要素の合計を" + _goal + "にする。",
        "argumentDescriptions": {
            "cost": "R 行 C 列の数値行列。cost[i][j] は行 i で列 j を選ぶときの値。負数も可。R > C または行の長さが不揃いなら ValueError。",
        },
        "returnFormat": "tuple[int | float, list[int]]",
        "returnDescription": "合計と、各行で選んだ列番号を行順に並べたリスト。最適解が複数あればその一つ。空の行列なら (0, [])。",
        "returnParts": (
            {"name": "value", "format": "int | float", "description": "選んだ R 個の要素の合計の" + _goal + "値。"},
            {"name": "assignment", "format": "list[int]", "description": "長さ R のリスト。assignment[i] は行 i で選んだ列番号。各列は高々一度だけ現れる。"},
        ),
    }

_concat_module = "string_sequence/ConcatenationOrder.py"
MODULE_CAPABILITIES[_concat_module] = (
    "文字列をすべて一度ずつ使い、辞書順で最小または最大の文字列を作る。",
    "連結する順番だけを元の添字で取得する。整数列にも使える。",
)
SEARCH_TERMS_BY_MODULE[_concat_module] = ("連結順", "結合順", "最大数", "largest number", "ω-order")
COMPLEXITY_BY_MODULE[_concat_module] = {
    name: "O(N + L log(N+1)) 時間、O(N + L) 領域。N は列の個数、L は長さの合計"
    for name in ("concat_order", "min_concat", "max_concat")
}
API_DETAILS_BY_SYMBOL[_concat_module, None, "concat_order"] = {
    "description": "すべての列を連結した結果が辞書順最小になるように元の添字を並べる。",
    "argumentDescriptions": {
        "parts": "連結する列の集まり。各列は str、bytes、整数のリスト、整数のタプルのいずれかに統一する。",
        "reverse": "True なら辞書順最大にする。空の列の位置と同順位の順序は変えない。",
    },
    "returnFormat": "list[int]",
    "returnDescription": "長さ N の順列 p。i 番目に使う列は parts[p[i]]。空の列は入力順で先頭に置き、入れ替えても連結結果が同じ列は入力順を保つ。入力が空なら []。",
}
for _name, _extreme in (("min_concat", "最小"), ("max_concat", "最大")):
    API_DETAILS_BY_SYMBOL[_concat_module, None, _name] = {
        "description": "文字列を並べ替えて連結し、辞書順" + _extreme + "の文字列を作る。",
        "argumentDescriptions": {"parts": "連結する文字列（str）の集まり。重複や空文字列も使える。"},
        "returnFormat": "str",
        "returnDescription": "各文字列を一度ずつ使った長さ L の文字列。入力が空なら空文字列。先頭の 0 も残す。",
    }

_pc_module = "combinatorics/PermutationConstruction.py"
MODULE_OVERVIEWS[_pc_module] = ("LIS・LDS の長さや転倒数を指定して順列を構築", "構築 O(n)")
MODULE_CAPABILITIES[_pc_module] = (
    "最長増加部分列と最長減少部分列が指定した長さになる順列を作る。",
    "転倒数がちょうど k になる順列を作る。どちらも条件を満たす中で辞書順最小のものを返す。",
)
SEARCH_TERMS_BY_MODULE[_pc_module] = ("順列構築", "LISDL", "ARC091 E")
SEARCH_TERMS_BY_SYMBOL[_pc_module, "inversion_permutation"] = ("反転数", "転倒数指定")
COMPLEXITY_BY_MODULE[_pc_module] = {
    name: "構築 O(n) 時間、返り値を除く追加領域 O(1)。空列・解なしは O(1) 時間"
    for name in ("lis_lds_permutation", "inversion_permutation")
}
API_DETAILS_BY_SYMBOL[_pc_module, None, "lis_lds_permutation"] = {
    "description": "最長増加部分列の長さが lis、最長減少部分列の長さが lds の順列のうち、辞書順最小のものを作る。",
    "argumentDescriptions": {
        "n": "順列の長さ。",
        "lis": "狭義単調増加する部分列の最大長。",
        "lds": "狭義単調減少する部分列の最大長。",
    },
    "returnFormat": "list[int] | None",
    "returnDescription": "0 から n−1 を一度ずつ並べたリスト。全引数が 0 なら `[]`。それ以外は全引数が正で `lis + lds - 1 <= n <= lis * lds` を満たさなければ `None`。",
}
API_DETAILS_BY_SYMBOL[_pc_module, None, "inversion_permutation"] = {
    "description": "転倒数がちょうど k の順列のうち、辞書順最小のものを作る。",
    "argumentDescriptions": {
        "n": "順列の長さ。",
        "k": "前の値のほうが大きい添字の組、つまり `i < j` かつ `p[i] > p[j]` となる組の個数。",
    },
    "returnFormat": "list[int] | None",
    "returnDescription": "0 から n−1 を一度ずつ並べたリスト。n と k がともに 0 なら `[]`。負の引数や、k が n(n−1)/2 を超える場合は `None`。",
}

_ip_module = "combinatorics/IntegerPartitions.py"
MODULE_CAPABILITIES[_ip_module] = (
    "正整数の和で表す方法を、項の並べ替えを区別せず一つずつ取り出す。",
    "ちょうど K 項の分割に絞るか、上限までの各整数の分割をまとめて求める。",
)
SEARCH_TERMS_BY_MODULE[_ip_module] = ("自然数の分割", "加法分割", "ヤング図形")
_ip_args = {
    "number": "分割する非負整数。負なら ValueError。",
    "parts": "ちょうど何項に分けるか。省略すると項数は自由。該当する分割がなければ空。",
}
API_DETAILS_BY_SYMBOL[_ip_module, None, "iter_partitions"] = {
    "description": "和が number になる正整数の組を、全件を保存せず一つずつ生成する。",
    "argumentDescriptions": _ip_args,
    "returnFormat": "Iterator[tuple[int, ...]]",
    "returnDescription": "各分割の項を大きい順に並べたタプルを、辞書順の大きい方から一つずつ返す。0 の分割は空タプル 1 個。",
}
API_DETAILS_BY_SYMBOL[_ip_module, None, "integer_partitions"] = {
    "description": "和が number になる正整数の組を、並べ替えを区別せずリストにまとめる。",
    "argumentDescriptions": _ip_args,
    "returnFormat": "list[tuple[int, ...]]",
    "returnDescription": "各要素は項を大きい順に並べたタプル。リストは辞書順の降順。0 の分割は [()]、指定した項数で分けられなければ []。",
}
API_DETAILS_BY_SYMBOL[_ip_module, None, "integer_partitions_up_to"] = {
    "description": "0 から limit までの各整数について、分割をすべて求める。",
    "argumentDescriptions": {"limit": "分割する最大の整数。負なら ValueError。"},
    "returnFormat": "list[list[tuple[int, ...]]]",
    "returnDescription": "長さ limit + 1 のリスト。result[i] は integer_partitions(i) と同じ順の分割一覧で、result[0] は [()]。",
}

_window_module = "sequence_structure/SlidingWindowMinimum.py"
MODULE_OVERVIEWS[_window_module] = ("固定幅の各区間の最小値・最大値とその位置", "O(N)")
MODULE_CAPABILITIES[_window_module] = (
    "同じ長さの区間を左から順に調べ、最小値または最大値を列挙する。",
    "同じ値が複数あるときは、左端と右端のどちらの位置を返すか選べる。",
)
SEARCH_TERMS_BY_MODULE[_window_module] = ("スライド最小値", "スライド最大値", "単調キュー", "argmin", "argmax")
for _name, _extreme in (("sliding_window_minimum", "最小値"), ("sliding_window_maximum", "最大値")):
    API_DETAILS_BY_SYMBOL[_window_module, None, _name] = {
        "description": f"長さ width の各区間の{_extreme}またはその位置を左から順に返す。",
        "argumentDescriptions": {
            "values": "大小を比較できる N 個の要素の列。",
            "width": "各区間に含める要素数。1 以上 N 以下でなければ空リストを返す。",
            "index": "True なら値の代わりに元の列での添字を返す。",
            "rightmost": f"{_extreme}が複数あるとき、True なら右端、False なら左端を選ぶ。",
        },
        "returnFormat": "list[T]（index=True なら list[int]）",
        "returnDescription": f"長さ N - width + 1 のリスト。result[i] は半開区間 [i, i + width) の{_extreme}。index=True なら、その値を取る元の列の添字 j。",
    }

_cut_module = "graph_connectivity/CutConnectivity.py"
_cut_vertex_time = "O(log(d+2))。d は x の次数"
_cut_edge = {"edge_id": "除く辺の番号。edges[edge_id] の 1 本だけを除く。"}
_cut_vertex = {"x": "除く頂点。接続する辺もすべて除く。"}
MODULE_OVERVIEWS[_cut_module] = ("辺や頂点を一つ除いた後の連結判定・成分サイズ", "構築 O(N+M)、辺 O(1)、頂点 O(log(d+2))")
MODULE_CAPABILITIES[_cut_module] = (
    "指定した辺や頂点を避けて u から v へ行けるかを判定する。",
    "削除後に u から到達できる頂点数や、各頂点を一つずつ除いたときの連結成分数を求める。",
)
SEARCH_TERMS_BY_MODULE[_cut_module] = ("関節点", "橋", "頂点削除", "辺削除", "通行禁止", "Forbidden Cities")
CLASS_DETAILS_BY_SYMBOL[_cut_module, "CutConnectivity"] = {
    "description": "同じ無向グラフについて、辺または頂点を一つだけ除く独立な問い合わせに答える。",
    "argumentDescriptions": {
        "n": "頂点数、または LowLink。後者では edges を省く。未構築なら build() を呼ぶ。",
        "edges": "無向辺 (u, v) の列。自己ループ・多重辺も入力順に別の番号を付ける。頂点数だけなら辺は空。",
    },
    "constructorCreates": "元の頂点番号と辺番号で、削除後の連結性と成分の大きさを調べられる。グラフ自体は変わらない。",
}
COMPLEXITY_BY_MODULE[_cut_module] = {"CutConnectivity": "O(N+M) 時間・空間。N は頂点数、M は辺数"}
for _method, _time, _description, _args, _format, _returns in (
    ("without_vertex", _cut_vertex_time, "頂点 x を通らずに u から v へ行けるかを判定する。", _cut_vertex,
     "bool", "経路があれば True。u または v が x なら False。"),
    ("without_edge", "O(1)", "指定した辺を使わずに u から v へ行けるかを判定する。", _cut_edge,
     "bool", "経路があれば True。もともと別の連結成分なら False。"),
    ("size_without_vertex", _cut_vertex_time, "頂点 x を除いた後の u の連結成分の大きさを求める。", _cut_vertex,
     "int", "u 自身を含む到達可能な頂点数。u が x なら 0。"),
    ("size_without_edge", "O(1)", "指定した辺を除いた後の u の連結成分の大きさを求める。", _cut_edge,
     "int", "u 自身を含む到達可能な頂点数。u が孤立すれば 1。"),
    ("tolist", "O(N)", "各頂点を除いた後の連結成分数を一覧にする。", {},
     "list[int]", "長さ N の配列。要素 x は頂点 x だけを除いた後のグラフ全体の連結成分数。"),
    ("__str__", "O(N+出力長)", "削除後の成分数を頂点順に表示する。", {}, "str", "tolist() と同じ順の配列の文字列表現。"),
    ("__repr__", "O(N+出力長)", "型名と削除後の成分数を表示する。", {}, "str", "CutConnectivity([...])。中身は tolist() の結果。"),
):
    COMPLEXITY_BY_MODULE[_cut_module][_method] = _time
    API_DETAILS_BY_SYMBOL[_cut_module, "CutConnectivity", _method] = {
        "description": _description, "argumentDescriptions": _args,
        "returnFormat": _format, "returnDescription": _returns,
    }

_sum_multi = "ordered_set/SumMultiset.py"
MODULE_OVERVIEWS[_sum_multi] = (
    "個数を変えながら取る上位・下位の和、値の区間内の個数と和",
    "異なる値が D 種類のとき、更新と順位・和の問い合わせは O(log(D+2))",
)
SEARCH_TERMS_BY_MODULE[_sum_multi] = (
    "多重集合", "順序付き多重集合", "上位k個の和", "下位k個の和", "可変k", "AVL木", "Super Multiset",
)
CLASS_DETAILS_BY_SYMBOL[_sum_multi, "SumMultiset"] = {
    "description": "数値を追加・削除しながら、上位や下位の和をその都度異なる個数で求める。",
    "argumentDescriptions": {
        "values": "初期値を並べた iterable。大小比較・加減算・整数倍ができる数値を使う。NaN は不可。",
    },
    "constructorCreates": "同じ値を個数でまとめて保持する。len で重複を含む要素数を取得できる。len の上限は sys.maxsize。",
}
COMPLEXITY_BY_MODULE[_sum_multi] = {
    "SumMultiset": "O(1 + N log(D+2)) 時間。初期要素数 N、異なる値の数 D。保持領域は過去最大の D に対し O(D+1)",
    "items": "O(D+1) 時間・空間。D は異なる値の数",
    "__len__": "O(1)",
    "__str__": "O(D+1) と文字列化の時間",
    "__repr__": "O(D+1) と文字列化の時間",
}
_sum_multi_amount = "0 以上の整数。負なら ValueError。0 なら変更しない。"
_sum_multi_k = {"k": "選ぶ個数。負の整数なら ValueError。前回の問い合わせとは独立。"}
_sum_multi_range = {"lower": "値の下限。含む。", "upper": "値の上限。含まない。"}
for _method, _description, _format, _returns, _arguments in (
    ("add", "value を amount 個追加する。", "None", "値は返さない。追加した個数だけ順位と和に反映する。", {"value": "追加する数値。", "amount": _sum_multi_amount}),
    ("discard", "value を最大 amount 個削除する。", "int", "実際に削除した個数。存在しなければ 0。", {"value": "削除する数値。", "amount": _sum_multi_amount}),
    ("count", "指定した値の重複数を調べる。", "int", "value が現在何個あるか。なければ 0。", {"value": "個数を調べる数値。"}),
    ("kth", "昇順に並べたときの指定位置の値を求める。", "number", "重複を 1 個ずつ数えた位置 index の値。範囲外なら IndexError。", {"index": "0 が最小値。負の添字は使えない。"}),
    ("sum_k_smallest", "小さい方から k 個を選ぶ。", "number", "重複を含む下位 k 個の和。k が 0 なら 0、要素数を超えれば全要素の和。", _sum_multi_k),
    ("sum_k_largest", "大きい方から k 個を選ぶ。", "number", "重複を含む上位 k 個の和。k が 0 なら 0、要素数を超えれば全要素の和。", _sum_multi_k),
    ("range_freq", "値が半開区間 [lower, upper) に入る要素を数える。", "int", "重複を含む個数。lower >= upper なら 0。", _sum_multi_range),
    ("range_sum", "値が半開区間 [lower, upper) に入る要素を合計する。", "number", "該当する値を個数分ずつ足した和。空区間なら 0。", _sum_multi_range),
    ("__repr__", "型名を付けて値と個数の一覧を表示する。", "str", "SumMultiset に続いて items() の内容を括弧で囲んだ文字列。", {}),
    ("__str__", "値と個数の一覧を表示する。", "str", "items() と同じ順に並べた文字列。", {}),
    ("__len__", "重複を含む要素の総数を求める。", "int", "同じ値も個数分数えた合計。空なら 0。", {}),
    ("items", "異なる値と個数を値の昇順に並べる。", "list[tuple[number, int]]", "各要素が (値, 個数) のリスト。同じ値は 1 回だけ現れ、空なら []。", {}),
):
    COMPLEXITY_BY_MODULE[_sum_multi].setdefault(
        _method, "償却 O(log(D+2))" if _method in ("add", "discard") else "O(log(D+2))"
    )
    API_DETAILS_BY_SYMBOL[_sum_multi, "SumMultiset", _method] = {
        "description": _description, "argumentDescriptions": _arguments,
        "returnFormat": _format, "returnDescription": _returns,
    }

_topk_module = "ordered_set/TopKSum.py"
MODULE_OVERVIEWS[_topk_module] = ("上位・下位k個の和・k番目の値・kの変更", "追加・削除は償却O(log(N+2))、和とk番目の取得はO(1)")
MODULE_CAPABILITIES[_topk_module] = (
    "得点を1個ずつ入れ替えながら、上位k人の合計とk位の得点を取得できる。",
    "largest=Falseなら安い順にk個を選べる。選ぶ個数はset_kで変更できる。",
)
SEARCH_TERMS_BY_MODULE[_topk_module] = ("上位k個の和", "下位k個の和", "ボーダーライン", "priority sum")
CLASS_DETAILS_BY_SYMBOL[(_topk_module, "TopKSum")] = {
    "description": "数値を1個ずつ追加・削除し、上位または下位k個の合計とk番目の値を保持する。",
    "argumentDescriptions": {
        "k": "選ぶ個数を表す0以上の整数。個数が足りなければ全要素を選ぶ。負ならValueError。",
        "largest": "Trueなら大きい順、Falseなら小さい順に選ぶ。負数も選択対象。",
    },
    "constructorCreates": "重複を許す空の集合を作る。addとdiscardで値を入れ替え、set_kで選ぶ個数を変えられる。最初はsum()が0、kth()がNone。",
}
for _method, _description, _format, _returns, _arguments in (
    ("add", "valueを1個追加し、選ぶk個とその和を更新する。", "None", "値は返さない。同じ値も別の1個として保持し、sumへ反映する。", {"value": "比較・加減算・符号反転ができる数値。NaNは渡さない。"}),
    ("set_k", "値を入れ直さずに、選ぶ個数を変更する。", "None", "値は返さない。以後のsumとkthには新しい個数が反映される。", {"k": "新しく選ぶ個数。0以上の整数で、現在の要素数を超えてもよい。負なら状態を変えずにValueError。"}),
    ("kth", "大きい順または小さい順でk番目に来る値を返す。", "number | None", "重複を1個ずつ数えたk番目の値。k=1なら最大値、largest=Falseなら最小値。k=0または要素がk個未満ならNone。", {}),
    ("discard", "現在存在するvalueを1個削除し、選ぶk個とその和を更新する。", "None", "値は返さない。重複は1個だけ削除する。値が存在することが前提で、不在の場合は何もしない動作を保証しない。", {"value": "現在存在する値。選択中のk個以外からも削除できる。存在確認は行わない。"}),
    ("sum", "現在の上位または下位k個の合計を返す。", "number", "largest=Trueなら大きい順、Falseなら小さい順にmin(k, N)個を選んだ和。Nは現在の全要素数。重複を数え、負数も含める。空またはk=0なら整数0。列や選んだ値のlistは返さない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_topk_module, "TopKSum", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

_weighted_module = "union_find/WeightedUnionFind.py"
MODULE_OVERVIEWS[_weighted_module] = ("頂点間の値の差を制約として追加し、未指定の2頂点間の差や、新しい制約の矛盾を調べる。", "構築O(N)。通常版の更新・問い合わせは償却O(alpha(N))、巻き戻し版はO(log(N+1))")
for _owner in ("WeightedUnionFind", "RollbackWeightedUnionFind"):
    CLASS_DETAILS_BY_SYMBOL[(_weighted_module, _owner)] = {
        "description": "値の差を制約として保持し、2頂点間の差と制約の整合性を調べる。" + ("snapshot・rollbackで制約の追加を巻き戻せる。" if _owner.startswith("Rollback") else "経路圧縮を使い、追加した制約は巻き戻さない。"),
        "argumentDescriptions": {"size": "管理する頂点数を表す0以上の整数。"},
        "constructorCreates": "各頂点が独立した状態を作る。mergeで差の制約を追加し、diffで既存の制約から定まる差を取得する。component_countは現在の連結成分数。頂点ごとの絶対値を指定するものではない。",
    }
    for _method, _description, _format, _returns, _arguments in (
        ("weight", "現在の代表頂点を基準とする値の差を返す。", "number", "w[node] - w[root]。rootは現在の代表頂点で、そのweightは0。併合で代表が変わればweightも変わるため、2頂点間の差にはdiffを使う。", {}),
        ("merge", "w[second] - w[first] = differenceという制約を追加する。", "bool", "既存の制約と両立すればTrue。既に同じ差が定まっている場合もTrueで、成分を併合したかどうかではない。矛盾すればFalseで、その制約は採用しない。矛盾の履歴を以後のdiffへ反映することはない。" + ("True・Falseのどちらでも巻き戻し履歴を1件増やす。" if _owner.startswith("Rollback") else ""), {"difference": "secondの値からfirstの値を引いた差。整数やFractionなど、加減算と0との等値判定ができる正確な数値。自動でmodは取らない。"}),
        ("same", "2頂点間の差が既存の制約から定まるか調べる。", "bool", "同じ連結成分ならTrue、異なればFalse。firstとsecondが同じ頂点ならTrue。", {}),
        ("diff", "既存の制約から定まる2頂点間の差を返す。", "number | None", "同じ連結成分ならw[second] - w[first]、別成分ならNone。同じ頂点なら0。Falseになったmergeの制約は含めない。", {}),
        ("size", "nodeと同じ連結成分にある頂点数を返す。", "int", "node自身を含む頂点数。制約がない頂点なら1。", {}),
    ):
        API_DETAILS_BY_SYMBOL[(_weighted_module, _owner, _method)] = {
            "description": _description, "returnFormat": _format,
            "returnDescription": _returns, "argumentDescriptions": _arguments,
        }
    for _method in ("find", "weight", "merge", "same", "diff", "size"):
        COMPLEXITY_BY_MODULE[_weighted_module][_owner + "." + _method] = (
            "O(log(N+1))。数値の加減算・比較をO(1)とする" if _owner.startswith("Rollback")
            else "償却O(alpha(N))、単発最悪O(log(N+1))。数値の加減算・比較をO(1)とする"
        )
    for _method in ("merge", "diff"):
        API_DETAILS_BY_SYMBOL[(_weighted_module, _owner, _method)]["argumentDescriptions"].update({
            "first": "差の基準となる頂点。値を引く側。", "second": "基準からの差を指定・取得する頂点。",
        })
API_DETAILS_BY_SYMBOL[(_weighted_module, "WeightedUnionFind", "find")] = {
    "description": "nodeの連結成分の代表頂点を返し、経路を圧縮する。",
    "returnFormat": "int", "returnDescription": "代表頂点の番号。最小の頂点番号とは限らず、別成分との併合で変わる場合がある。値の差は返さない。",
}
API_DETAILS_BY_SYMBOL[(_weighted_module, "RollbackWeightedUnionFind", "find")] = {
    "description": "代表頂点と、その代表を基準とする値の差を返す。",
    "returnFormat": "tuple[int, number]", "returnDescription": "(root, offset)の組。経路圧縮や履歴への追加は行わない。",
    "returnParts": (
        {"name": "root", "format": "int", "description": "連結成分の代表頂点。最小の頂点番号とは限らず、併合で変わる場合がある。"},
        {"name": "offset", "format": "number", "description": "w[node] - w[root]。weight(node)と同じ値。"},
    ),
}
API_DETAILS_BY_SYMBOL[(_weighted_module, "RollbackWeightedUnionFind", "leader")] = {
    "description": "連結成分の代表頂点だけを返す。", "returnFormat": "int",
    "returnDescription": "find(node)の第1要素root。値の差は返さない。",
}
API_DETAILS_BY_SYMBOL[(_weighted_module, "RollbackWeightedUnionFind", "snapshot")] = {
    "description": "現在の巻き戻し位置を取得する。", "returnFormat": "int",
    "returnDescription": "まだ巻き戻していないmerge呼出しの件数。既存制約の再確認や、Falseを返した矛盾も1件として数える。状態全体のコピーではない。",
}
API_DETAILS_BY_SYMBOL[(_weighted_module, "RollbackWeightedUnionFind", "rollback")] = {
    "description": "指定位置より後のmergeを取り消す。",
    "argumentDescriptions": {"snapshot": "同じobjectの現在の履歴上に残っているsnapshot()の返り値。0なら全て取り消す。Noneなら最後のmerge呼出し1回だけを取り消す。取り消した分岐の古いsnapshotは再利用しない。"},
    "returnFormat": "None", "returnDescription": "値は返さない。連結成分・値の差・component_countを復元する。同じ位置なら何もしない。Noneで履歴が空、または0から現在の履歴件数までの範囲外ならIndexError。矛盾したmergeの取り消しでは履歴だけが減る。",
}
COMPLEXITY_BY_MODULE[_weighted_module].update({
    "RollbackWeightedUnionFind.leader": "O(log(N+1))",
    "RollbackWeightedUnionFind.snapshot": "O(1)",
    "RollbackWeightedUnionFind.rollback": "O(R+1)。Rは取り消すmerge呼出しの件数。snapshot省略時はO(1)",
})

_range_sum_module = "fenwick_tree/RangeAddRangeSum.py"
CLASS_DETAILS_BY_SYMBOL[(_range_sum_module, "RangeAddRangeSum")] = {
    "description": "固定長の数値列に対する区間加算と区間和を管理する。",
    "argumentDescriptions": {"values": "整数Nなら長さNのゼロ列、iterableならその数値列で初期化する。Nは0以上。加減算と整数倍ができる数値を使う。"},
    "constructorCreates": "addで区間へ同じ値を加算し、sumで区間和、prefix_sumで先頭からの和、getで現在の1要素を取得できる。tolistで全要素を確認できる。長さは固定。",
}
for _method, _description, _format, _returns, _arguments in (
    ("add", "半開区間[left, right)の各要素へvalueを加える。", "None", "値は返さない。区間内だけを更新する。left=rightなら何もしない。", {"left": "含む左端。0 <= left <= right <= len(self)。", "right": "含まない右端。", "value": "区間内の各要素への加算量。負数なら減算。"}),
    ("prefix_sum", "現在の列の先頭からright未満までを合計する。", "number", "半開区間[0, right)の要素の合計。right=0なら0、right=len(self)なら全体の和。", {"right": "0 <= right <= len(self)。右端は含まない。"}),
    ("sum", "現在の列の半開区間[left, right)を合計する。", "number", "左端を含み、右端を含まない区間の要素の合計。left=rightなら0。", {"left": "含む左端。0 <= left <= right <= len(self)。", "right": "含まない右端。"}),
    ("get", "区間加算を反映したindex番目の値を取得する。", "number", "現在の配列の1要素。sum(index, index+1)と同じ。", {"index": "0 <= index < len(self)。"}),
    ("__len__", "列の要素数を取得する。", "int", "構築時の長さN。更新しても変わらない。", {}),
    ("tolist", "区間加算を反映した全要素を添字順で取得する。", "list[number]", "長さNの新しいlist。result[i]はget(i)と同じ現在値。返したlistの要素を置き換えても元の列は変わらない。", {}),
    ("__str__", "現在の配列を文字列で表示する。", "str", "tolist()と同じ配列の文字列表現。内部の差分配列ではない。状態を変更しない。", {}),
    ("__repr__", "現在の配列を型名付きで表示する。", "str", "RangeAddRangeSum([...])の形式。状態を変更しない。", {}),
):
    API_DETAILS_BY_SYMBOL[(_range_sum_module, "RangeAddRangeSum", _method)] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _arguments,
    }

_sa_module = "string/SuffixArray.py"
_search_module = "string/StringSearch.py"
_sa_build = "英小文字・bytes は O(N)。整数上限 U 指定時は O(N+U)、座標圧縮時は O(N log(N+2))"
_sa_lcp = "O(1)。区間最小値の表を初めて使うときだけ別途 O(N)"
_sa_args = {
    "sequence": "長さ N の文字列・バイト列・整数列。構築後は変更しない。",
    "upper": "整数列の値が 0 以上 U 以下なら U を指定できる。省略時は整数列を座標圧縮する。",
}
_sa_suffixes = {"i": "本文中の開始位置。末尾は除く。", "j": "もう一方の開始位置。末尾は除く。"}
_sa_ranges = {
    "left1": "1 本目の開始位置。", "right1": "1 本目の右端。含まない。",
    "left2": "2 本目の開始位置。", "right2": "2 本目の右端。含まない。",
}
_sa_cmp = "辞書順で 1 本目が 2 本目より小さければ -1、等しければ 0、大きければ 1。"
_sa_order = "空の接尾辞を除く N 個の開始位置。sa[i] は辞書順で i 番目の接尾辞の開始位置。"
_sa_empty = "先頭に空の接尾辞の位置 N を加えた長さ N+1 の接尾辞配列。"
for _module, _owner in ((_sa_module, "SuffixArray"), (_search_module, "StringSearch")):
    _sa_time = "O((M+1) log(N+2))。M は検索語長"
    _sa_pattern = {"pattern": "探す文字列または列。"}
    if _module == _sa_module:
        _sa_pattern = {"pattern": "探す文字列・列、または substring で切り出した部分。"}
        _sa_time += "。同じ本文の部分文字列は表の構築時に一度 O(N)、以後 O(log(N+2))"
    CLASS_DETAILS_BY_SYMBOL[_module, _owner] = {
        "description": "同じ本文を繰り返し検索し、部分文字列を辞書順で比較する。",
        "argumentDescriptions": _sa_args,
        "constructorCreates": "接尾辞配列 sa を作る。search で一致区間、count で件数、occurrences で本文中の開始位置を求める。",
    }
    COMPLEXITY_BY_MODULE.setdefault(_module, {}).update({
        _owner: _sa_build, "search": _sa_time, "count": _sa_time,
        "occurrences": _sa_time + "。列挙は別途 O(K)、位置順なら O(K log(K+2))。K は出現回数",
    })
    API_DETAILS_BY_SYMBOL[_module, _owner, "search"] = {
        "description": "検索語で始まる接尾辞が、接尾辞配列のどこに並ぶかを求める。",
        "argumentDescriptions": _sa_pattern, "returnFormat": "tuple[int, int]",
        "returnDescription": "半開区間 [left, right)。sa[left:right] が出現位置の列。見つからなければ両端とも挿入位置、空の検索語なら [0, N)。",
        "returnParts": (
            {"name": "left", "format": "int", "description": "一致区間の先頭の順位。"},
            {"name": "right", "format": "int", "description": "一致区間の直後の順位。right - left が出現回数。"},
        ),
    }
    API_DETAILS_BY_SYMBOL[_module, _owner, "count"] = {
        "description": "重なりを含めて出現回数を数える。",
        "argumentDescriptions": _sa_pattern, "returnFormat": "int",
        "returnDescription": "一致した開始位置の個数。空の検索語では本文の長さ N。",
    }
    API_DETAILS_BY_SYMBOL[_module, _owner, "occurrences"] = {
        "description": "重なりを含めてすべての出現位置を列挙する。",
        "argumentDescriptions": {**_sa_pattern, "sort_positions": "True なら本文中の位置が小さい順に並べる。"},
        "returnFormat": "list[int]",
        "returnDescription": "本文中の開始位置。既定は接尾辞の辞書順。見つからなければ空配列で、空の検索語では末尾を除く全位置。",
    }

CLASS_DETAILS_BY_SYMBOL[_sa_module, "StaticSubstring"] = {
    "description": "本文の半開区間 [left, right) をコピーせずに参照する。",
    "argumentDescriptions": {"base": "元の SuffixArray。", "left": "本文の開始位置。", "right": "本文の終了位置。含まない。"},
    "constructorCreates": "同じ本文から切り出した区間と比較できる。base.search に渡すと同じ文字列を本文全体から探せる。",
}
_sa_other = {"other": "同じ SuffixArray から切り出した部分文字列。"}
_sa_pair = {"arguments": "2 つの開始位置 i, j、または半開区間を (l1, r1), (l2, r2) か l1, r1, l2, r2 で指定。"}
_sa_common = "先頭から連続して一致する要素数。先頭が異なるか、片方が空なら 0。"
for _module, _owner, _name, _time, _description, _format, _returns, _args in (
    (_sa_module, None, "sa_is", "O(N+U)", "値の範囲が分かる整数列の接尾辞を辞書順に並べる。", "list[int]", _sa_order, {"sequence": "0 以上 U 以下の整数列。", "upper": "値の上限 U。大きさ U+1 の作業配列を使う。"}),
    (_sa_module, None, "suffix_array", _sa_build, "接尾辞を辞書順に並べ、開始位置を返す。", "list[int]", _sa_order, _sa_args),
    (_sa_module, None, "suffix_array_with_empty", _sa_build, "空の接尾辞も含めて辞書順に並べる。", "list[int]", _sa_empty, _sa_args),
    (_sa_module, None, "lcp_array", "O(N)", "辞書順で隣り合う接尾辞が先頭から何文字一致するかを求める。", "list[int]", "lcp[i] は sa[i] と sa[i+1] から始まる接尾辞の最長共通接頭辞長。N が 1 以下なら空配列。", {"sequence": "元の本文。", "suffix_array": "空の接尾辞を除いた本文の接尾辞配列 sa。"}),
    (_sa_module, "SuffixArray", "__len__", "O(1)", "接尾辞の本数を数える。", "int", "空の接尾辞を除いた本数 N。", {}),
    (_sa_module, "SuffixArray", "__getitem__", "整数 O(1)、スライス O(K)。K は取り出す個数", "辞書順の順位から本文の位置を引く。", "int | list[int]", "sa[index] と同じ開始位置またはその配列。", {"index": "接尾辞の順位またはスライス。"}),
    (_sa_module, "SuffixArray", "with_empty", "O(N)", "空の接尾辞を含む配列を作る。", "list[int]", _sa_empty, {}),
    (_sa_module, "SuffixArray", "lcp_suffix", _sa_lcp, "2 つの接尾辞の最長共通接頭辞長を求める。", "int", _sa_common, _sa_suffixes),
    (_sa_module, "SuffixArray", "lcp_substring", _sa_lcp, "2 つの半開区間内で最長共通接頭辞長を求める。", "int", _sa_common, _sa_ranges),
    (_sa_module, "SuffixArray", "compare_suffix", "O(1)", "位置 i と j から始まる接尾辞の辞書順を比べる。", "int", _sa_cmp, _sa_suffixes),
    (_sa_module, "SuffixArray", "compare_substring", _sa_lcp, "2 つの半開区間の内容を辞書順で比べる。", "int", _sa_cmp, _sa_ranges),
    (_sa_module, "SuffixArray", "distinct_substrings", "O(N)", "本文に現れる空でない部分文字列を数える。", "int", "内容が同じものを 1 回だけ数えた種類数。", {}),
    (_sa_module, "SuffixArray", "substring", "O(1)", "本文の一部をコピーせずに切り出す。", "StaticSubstring", "半開区間 [left, right) の参照。search の引数や他の区間との比較に使える。", {"left": "含む左端。", "right": "含まない右端。省略時は末尾。"}),
    (_sa_module, "StaticSubstring", "__len__", "O(1)", "区間の長さを返す。", "int", "right - left。", {}),
    (_sa_module, "StaticSubstring", "__getitem__", "通常 O(1)。刻み幅が 1 以外のスライスは O(K)。K は元の区間長", "区間内の要素を読むか、さらに区間を切り出す。", "要素 | StaticSubstring | 元の列と同じ型", "整数なら 1 要素、刻み幅 1 のスライスなら参照、それ以外なら実際に取り出した列。", {"index": "この区間の左端を基準とする添字またはスライス。"}),
    (_sa_module, "StaticSubstring", "__str__", "O(K+L)。K は区間長、L は出力長", "切り出した区間を表示する。", "str", "元の列の該当部分を str に渡した結果。", {}),
    (_sa_module, "StaticSubstring", "lcp", _sa_lcp, "2 つの部分文字列の最長共通接頭辞長を求める。", "int", _sa_common, _sa_other),
    (_sa_module, "StaticSubstring", "compare", _sa_lcp, "2 つの部分文字列を辞書順で比べる。", "int", _sa_cmp, _sa_other),
    (_sa_module, "StaticSubstring", "startswith", _sa_lcp, "この部分文字列が other で始まるかを調べる。", "bool", "先頭が other と一致すると True。other が空でも True。", _sa_other),
    (_search_module, None, "lcp_naive", "O(L+1)。L は一致した長さ", "2 つの列を先頭から直接比べる。", "int", _sa_common, {"first": "比較する列。", "second": "もう一方の列。"}),
    (_search_module, "StringSearch", "lcp", _sa_lcp, "接尾辞または部分文字列の最長共通接頭辞長を求める。", "int", _sa_common, _sa_pair),
    (_search_module, "StringSearch", "strcmp", "接尾辞は O(1)。部分文字列は " + _sa_lcp, "2 つの接尾辞または部分文字列を辞書順で比べる。", "int", _sa_cmp, _sa_pair),
):
    _key = _owner + "." + _name if _owner else _name
    COMPLEXITY_BY_MODULE[_module][_key] = _time
    API_DETAILS_BY_SYMBOL[_module, _owner, _name] = {
        "description": _description, "returnFormat": _format, "returnDescription": _returns, "argumentDescriptions": _args,
    }

for _method, _relation in (("__eq__", "等しい"), ("__lt__", "小さい"), ("__le__", "小さいか等しい"), ("__gt__", "大きい"), ("__ge__", "大きいか等しい")):
    COMPLEXITY_BY_MODULE[_sa_module]["StaticSubstring." + _method] = _sa_lcp
    API_DETAILS_BY_SYMBOL[_sa_module, "StaticSubstring", _method] = {
        "description": "同じ本文の部分文字列を辞書順で比較する。",
        "argumentDescriptions": _sa_other,
        "returnFormat": "bool", "returnDescription": "左辺が右辺と" + _relation + "とき True。" if _method == "__eq__" else "左辺が右辺より" + _relation + "とき True。",
    }


_pq = "sequence_structure/PersistentQueue.py"
SEARCH_TERMS_BY_MODULE[_pq] = ("永続キュー", "永続 FIFO", "完全永続キュー")
CLASS_DETAILS_BY_SYMBOL[_pq, "PersistentQueue"] = {
    "description": "過去の版から分岐できるキュー。追加と削除は元の版を変更しない。",
    "constructorCreates": "空の版 0 を作る。更新のたびに新しい版番号を返し、どの版からでも次の版を作れる。",
}
_pq_version = {"version": "参照する版番号。0 は初期状態、−1 は最新版。負の番号は末尾から数え、範囲外は IndexError。"}
_pq_update = "新しく作った版番号。元の版はそのまま使える。"
for _name, _description, _format, _returns, _args in (
    ("append", "末尾に要素を一つ追加した版を作る。", "int", _pq_update,
     {"value": "追加する要素。オブジェクト自体は複製しない。", **_pq_version}),
    ("popleft", "先頭の要素を一つ取り除いた版を作る。", "int",
     "削除後の版番号。取り除いた値は返さない。空なら IndexError。", _pq_version),
    ("front", "先頭の要素を読む。", "object", "この版で最も早く追加されて残っている要素。空なら IndexError。", _pq_version),
    ("back", "末尾の要素を読む。", "object", "この版で最後に追加された要素。空なら IndexError。", _pq_version),
    ("get", "先頭から指定した位置の要素を読む。", "object",
     "指定版をリストにしたときの要素 index。負の添字と要素数以上の添字は IndexError。",
     {"index": "先頭を 0 とする整数。", **_pq_version}),
    ("size", "指定した版の要素数を調べる。", "int", "空なら 0。版の総数ではない。", _pq_version),
    ("__len__", "最新版の要素数を調べる。", "int", "最後に作った版の要素数。", {}),
    ("tolist", "指定した版の全要素を先頭から並べる。", "list[object]", "先頭から末尾の順に要素を入れた新しいリスト。空なら []。", _pq_version),
    ("__str__", "最新版の内容を表示する。", "str", "最新版の要素を先頭から並べたリストの文字列表現。", {}),
    ("__repr__", "型名と最新版の内容を表示する。", "str", "PersistentQueue([...]) の形式。", {}),
):
    API_DETAILS_BY_SYMBOL[_pq, "PersistentQueue", _name] = {
        "description": _description, "returnFormat": _format,
        "returnDescription": _returns, "argumentDescriptions": _args,
    }


_pal = "string/Manacher.py"
SEARCH_TERMS_BY_MODULE[_pal] = ("マナカー法", "区間回文判定", "最長回文", "回文半径")
MODULE_CAPABILITIES[_pal] = (
    "列を固定し、指定区間が回文かを判定する。空区間も回文とする。",
    "各中心の最長回文、全体で最長の回文区間、回文の出現総数を求める。",
)
_pal_seq = {"sequence": "長さ N の文字列・bytes・配列など。添字で要素を読み、等しいかどうかを比較する。"}
CLASS_DETAILS_BY_SYMBOL[_pal, "PalindromeQuery"] = {
    "description": "各中心の奇数長・偶数長の回文半径を前計算する。",
    "argumentDescriptions": _pal_seq,
    "constructorCreates": "半径の配列 odd と even を持つ。元の列を保存せず、任意の区間の回文判定に繰り返し使える。",
}
COMPLEXITY_BY_MODULE[_pal] = {
    "PalindromeQuery": "O(N+1) 時間・空間",
    "is_palindrome": "O(1)", "longest": "O(N+1)", "count": "O(N+1)",
    "__len__": "O(1)", "__str__": "O(N+出力長)", "__repr__": "O(N+出力長)",
    "tolist": "O(N+1) 時間・空間",
}
_pal_lengths = "長さ 2N−1 のリスト。位置 2i は要素 i、位置 2i+1 は要素 i と i+1 の間が中心。隙間に回文がなければ 0。空列なら []。"
_pal_intervals = "位置 2i は要素 i、位置 2i+1 はその直後の隙間を中心とする最長回文の半開区間。空列なら []。"
for _name, _desc, _fmt, _ret in (
    ("manacher", "各要素を中心とする奇数長の回文半径を求める。", "list[int]",
     "長さ N のリスト。odd[i] = k なら、中心 i の最長回文は [i−k+1, i+k) で長さ 2k−1。"),
    ("manacher_even", "各要素の直前の隙間を中心とする偶数長の回文半径を求める。", "list[int]",
     "長さ N のリスト。even[i] = k なら最長回文は [i−k, i+k) で長さ 2k。空でない回文がなければ 0。"),
    ("palindrome_radii", "奇数長と偶数長の回文半径をまとめて求める。", "tuple[list[int], list[int]]",
     "(odd, even)。いずれも長さ N。"),
    ("enumerate_palindrome_lengths", "各中心の最長回文の長さを左から順に求める。", "list[int]", _pal_lengths),
    ("enumerate_palindromes", "各中心の最長回文を左右の端点で表す。", "list[tuple[int, int]]",
     _pal_intervals + " 空の回文は既定で (i+1, i+1)、include_empty=False なら (-1, -1)。"),
    ("get_palindromes", "各中心の最長回文を求め、空の回文だけを特別な値で表す。", "list[tuple[int, int]]",
     _pal_intervals + " 空の回文は (-1, -1)。"),
    ("enumerate_leftmost_palindromes", "各位置で終わる最長回文の開始位置を求める。", "list[int]",
     "長さ N のリスト。result[i] は半開区間 [l, i+1) が回文になる最小の l。"),
):
    COMPLEXITY_BY_MODULE[_pal][_name] = "O(N+1) 時間・空間"
    API_DETAILS_BY_SYMBOL[_pal, None, _name] = {
        "description": _desc, "argumentDescriptions": _pal_seq,
        "returnFormat": _fmt, "returnDescription": _ret,
    }
API_DETAILS_BY_SYMBOL[_pal, None, "enumerate_palindromes"]["argumentDescriptions"] = {
    **_pal_seq, "include_empty": "空の回文をその隙間の空区間で表すか。False でもリストの長さは変わらない。",
}
API_DETAILS_BY_SYMBOL[_pal, None, "palindrome_radii"]["returnParts"] = (
    {"name": "odd", "format": "list[int]", "description": "odd[i] は位置 i を中心に、中央の要素を含めて片側に取れる最大の長さ。"},
    {"name": "even", "format": "list[int]", "description": "even[i] は位置 i の直前を中心に片側に取れる最大の長さ。"},
)
for _name, _desc, _fmt, _ret in (
    ("__len__", "入力列の長さを返す。", "int", "元の列の要素数 N。"),
    ("__str__", "各中心の最長回文長を表示する。", "str", "tolist() と同じ順の長さを並べた文字列。"),
    ("__repr__", "各中心の最長回文長に型名を添える。", "str", "PalindromeQuery([...]) 形式の文字列。"),
):
    API_DETAILS_BY_SYMBOL[_pal, "PalindromeQuery", _name] = {
        "description": _desc, "returnFormat": _fmt, "returnDescription": _ret,
    }
API_DETAILS_BY_SYMBOL[_pal, "PalindromeQuery", "is_palindrome"] = {
    "description": "半開区間 [left, right) が回文かを、中央の半径と区間長から判定する。",
    "argumentDescriptions": {"left": "区間に含む左端。", "right": "含まない右端。省略時は列の長さ。"},
    "returnFormat": "bool", "returnDescription": "逆順と一致するなら True。空区間も True。0 ≤ left ≤ right ≤ N を満たさない場合は IndexError。",
}
API_DETAILS_BY_SYMBOL[_pal, "PalindromeQuery", "longest"] = {
    "description": "最長回文の両端を求める。同じ長さなら最も左のものを選ぶ。",
    "returnFormat": "tuple[int, int]", "returnDescription": "半開区間 [left, right) の端点。空列では (0, 0)。",
    "returnParts": (
        {"name": "left", "format": "int", "description": "回文の先頭。"},
        {"name": "right", "format": "int", "description": "回文の末尾の次の位置。"},
    ),
}
API_DETAILS_BY_SYMBOL[_pal, "PalindromeQuery", "count"] = {
    "description": "空でない回文の出現回数をすべての中心で合計する。",
    "returnFormat": "int", "returnDescription": "回文となる区間の個数。内容が同じでも位置が違えば別に数える。",
}
API_DETAILS_BY_SYMBOL[_pal, "PalindromeQuery", "tolist"] = {
    "description": "半径表から各中心の最長回文長を並べた新しいリストを作る。",
    "returnFormat": "list[int]", "returnDescription": _pal_lengths,
}


_aho_links = "string/AhoCorasickLinks.py"
SEARCH_TERMS_BY_MODULE[_aho_links] = ("アホコラシック", "失敗リンク", "suffix link", "failure tree")
MODULE_CAPABILITIES[_aho_links] = (
    "各接頭辞から、末尾を1文字除いた接頭辞と、先頭を1文字以上除いて残る最長の接頭辞をたどる。",
    "登録した語を入力順に頂点番号へ対応させる。",
)
COMPLEXITY_BY_MODULE[_aho_links] = {"aho_links": "期待 O(L+P+1) 時間・O(V+P) 空間"}
API_DETAILS_BY_SYMBOL[_aho_links, None, "aho_links"] = {
    "description": "登録語からトライの親と失敗リンクを作る。頂点番号は、入力順に左から読んで初めて現れた接頭辞の順。",
    "argumentDescriptions": {
        "patterns": "合計長 L の P 語。文字列、bytes、辞書のキーにできる要素の列を使える。空の語と重複も可。",
    },
    "returnFormat": "tuple[list[int], list[int], list[int]]",
    "returnDescription": "(parent, failure, terminal)。最初の2本は根を含む頂点数 V と同じ長さ。parent[v] は親、failure[v] は登録語の接頭辞でもある最長の真接尾辞の頂点。根ではどちらも 0。長さ P の terminal[i] は i 番目の語の終点で、空の語なら 0。",
}

_aho = "string/AhoCorasick.py"
SEARCH_TERMS_BY_MODULE[_aho] = ("アホコラシック", "複数パターン検索", "多パターン照合", "AC オートマトン", "失敗リンク")
CLASS_DETAILS_BY_SYMBOL[_aho, "AhoCorasick"] = {
    "description": "登録した語を一つの辞書にまとめ、本文中の重なる一致も数える。",
    "argumentDescriptions": {
        "alphabet": "登録語で使う記号を重複なく並べた列。指定すると固定幅の遷移表、省略すると辞書を使う。",
    },
    "constructorCreates": "空の辞書。add ですべての語を登録してから、同じ辞書で複数の本文を検索できる。",
}
COMPLEXITY_BY_MODULE[_aho] = {"AhoCorasick": "固定幅 O(σ+1)、辞書 O(1)"}
_aho_text = {"text": "検索する本文。文字列のほか、登録語と同じ種類の記号を順に読める列も使える。"}
for _name, _time, _description, _format, _returns, _args in (
    ("add", "辞書 O(m+1)、固定幅 O(m+Kσ+1)", "検索したい語を構築前に登録する。", "int",
     "0 から始まる登録番号。同じ語を再登録しても新しい番号を返す。",
     {"pattern": "長さ m の語。空の語も可。K は新たに作る状態数。", "pattern_id": "集計用の ID。省略時は登録番号。複数の語で同じ ID を共有できる。"}),
    ("pattern_count", "O(1)", "重複も含めて登録数を調べる。", "int", "add を呼んで登録した語の総数。", {}),
    ("build", "補完あり O(V(σ+1))、補完なし O(V(σ+1)+L)、辞書 O(V+L)", "失敗リンクと一致数を計算し、登録を締め切る。", "AhoCorasick",
     "構築済みの自分自身。2 回目以降は設定を変えず O(1) で返す。",
     {"complete_transitions": "固定幅で True なら欠けた遷移も埋める。False なら検索時に失敗リンクをたどる。辞書では無効。"}),
    ("step", "補完あり O(1)、それ以外は最悪 O(H+1)", "現在の状態から 1 文字読み進める。", "int",
     "読み終えた位置の状態番号。辞書のどの接頭辞にもつながらない記号なら根の 0。",
     {"state": "前回の戻り値。初めは 0。", "symbol": "次に読む記号一つ。"}),
    ("count_matches", "O(T+1)", "すべての登録語の出現回数を合計する。", "int",
     "重なる一致も、同じ語の複数登録も別々に数えた合計。空の語は 1 登録につき T+1 回。", _aho_text),
    ("count_by_pattern", "O(T+P+1)", "登録した語ごとに出現回数を数える。", "list[int]",
     "長さ P のリスト。要素 i は登録番号 i の出現回数。未出現は 0。同じ語を複数登録したときはそれぞれに同じ回数が入る。", _aho_text),
    ("count_by_id", "O(T+P+1)", "同じ ID に属する語の出現回数をまとめる。", "dict[object, int]",
     "キーは add で指定した ID、値はその ID の出現回数の合計。一度も出なかった ID も 0 で含む。ID はハッシュ可能な値を使う。", _aho_text),
    ("match", "通常 O(T+1)、heavy=True で O(T+P+1)", "出現回数の合計か ID 別の集計を選ぶ。", "int | dict[object, int]",
     "通常は全登録語の出現回数の合計。heavy=True なら ID をキー、合計回数を値とする辞書。",
     {**_aho_text, "heavy": "ID ごとに集計するなら True。"}),
    ("finditer", "全件で O(T+Z+1)", "一致が終わった位置の順に、一致を一つずつ列挙する。", "iterator[tuple[int, object]]",
     "各要素は (end, ID)。長さ m の語の一致区間は半開区間 [end−m, end)。同じ end では長い語から、同じ語なら登録順に返す。",
     {**_aho_text, "internal": "True なら指定した ID の代わりに登録番号を返す。"}),
    ("match_positions", "O(T+P+Z+1)", "一致の開始位置を登録語ごとに並べる。", "list[list[int]]",
     "要素 i は登録番号 i の開始位置を昇順に並べたリスト。未出現なら空、空の語なら 0 から T までの全位置。", _aho_text),
    ("failure_tree", "O(V)", "各状態を失敗リンクの行き先の子とする木を作る。", "list[list[int]]",
     "根は 0。要素 v は失敗リンクが v を指す根以外の状態番号を昇順に並べたリスト。", {}),
):
    COMPLEXITY_BY_MODULE[_aho][_name] = _time
    API_DETAILS_BY_SYMBOL[_aho, "AhoCorasick", _name] = {
        "description": _description, "returnFormat": _format,
        "returnDescription": _returns, "argumentDescriptions": _args,
    }
