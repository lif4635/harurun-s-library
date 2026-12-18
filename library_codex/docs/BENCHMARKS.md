# 実装の比較記録

[公式ケースの反復測定一覧](../../verify/library_checker/benchmarks/README.md) · [比較条件と手順](LIBRARY_CHECKER_COMPARISON.md)

以下は測定時点の記録。比較には各文書の入力、実行環境、source revisionを使い、現在の実装の速度と混同しない。

- [差分検査の対象選択](CHECK_PLANNING_BENCHMARK.md)
- [次数指定で直径最大の木を作る・Prüfer 列の復号](TREE_CONSTRUCTION_BENCHMARK.md)
- [RangeSet の一括構築と整列済み TreapSet](INTERVAL_BUILD_BENCHMARK.md)
- [次数列の判定・単純無向グラフと二部グラフの構築](DEGREE_SEQUENCE_BENCHMARK.md)
- [部分木の区間・LCAと経路の共通部分・区間辺の構築と最短路](TREE_INDEX_BENCHMARK.md)
- [LIS・重み付き LIS・XOR の境界探索・対称性のある彩色](LIS_XOR_POLYA_BENCHMARK.md)
- [module追加・削除時のcatalog生成](CATALOG_INCREMENTAL_BENCHMARK.md)
- [整数入力の時間とメモリ](INTEGER_INPUT_BENCHMARK.md)
- [RangeAddRangeSumの線形初期化](RANGE_ADD_BUILD_BENCHMARK.md)
- [ErasableHeapの先頭削除](ERASABLE_HEAP_BENCHMARK.md)
- [ErasableHeapの削除予約と自動再構築](HEAP_COMPACTION_BENCHMARK.md)
- [TopKSumの個数辞書の再構築（不採用）](TOPK_COMPACTION_BENCHMARK.md)
- [TopKSumの境界判定と個数辞書の廃止](TOPK_BOUNDARY_BENCHMARK.md)
- [FastSetの整数列・0/1列・全登録からの構築](FAST_SET_BUILD_BENCHMARK.md)
- [OrderedMapの初期値生成と例外時の状態](ORDERED_MAP_BENCHMARK.md)
- [置換群の生成元走査・逆置換の再利用・固定点の省略](PERMUTATION_GROUP_BENCHMARK.md)
- [Stirling固定k列の前計算削減](STIRLING_COLUMN_BENCHMARK.md)

- [個数制限付き・半分全列挙ナップサック](KNAPSACK_BENCHMARK.md)
- [最小回文分割・疎なLCS](STRING_DP_BENCHMARK.md)
- [両端回文木の総出現回数と固定配列のしきい値探索](PALINDROME_THRESHOLD_BENCHMARK.md)

- [編集距離・疎な微分方程式とDirichlet再測定](REFERENCE_EXPANSION_BENCHMARK.md)
- [区間map・暗黙最短路・制約付き畳み込み](REFERENCE_ALGORITHMS_BENCHMARK.md)
- [永続列・永続動的木・遡及キュー・遠い係数](PERSISTENT_RETROACTIVE_COEFFICIENT_BENCHMARK.md)
- [Frobenius分解による行列累乗](FROBENIUS_BENCHMARK.md)
- [BIT・Comb・LCAのAPI統一前後](../../verify/library_checker/benchmarks/comparisons/api-alignment.json): 同じ入力を別PyPy processで反復測定。再実行は`pypy3 library_codex/benchmarks/compare_api_alignment.py --cases bit comb lca --size 262144 --queries 2000000 --repeat 5 --output verify/library_checker/benchmarks/comparisons/api-alignment.json`。
- [SegTreeのAPI統一前後](../../verify/library_checker/benchmarks/comparisons/segtree-api-alignment.json): 一点加算・区間和・境界探索を同じPyPyで交互に5回測定。再実行は`pypy3 library_codex/benchmarks/compare_api_alignment.py --cases segtree --baseline f9e475b285750f540f49fc0303f581d62ddfd7e0 --size 262144 --queries 2000000 --repeat 5 --output verify/library_checker/benchmarks/comparisons/segtree-api-alignment.json`。

## グラフ・木

- [中心の辺更新と全域最小カット](DYNAMIC_STAR_MIN_CUT_BENCHMARK.md)
- [木の経路に沿った一次関数の合成和](TREE_PATH_COMPOSITE_SUM_BENCHMARK.md)
- [辺追加最小全域森](INCREMENTAL_MSF_BENCHMARK.md)
- [彩色多項式](CHROMATIC_POLYNOMIAL_BENCHMARK.md)
- [二部グラフの辺彩色](BIPARTITE_EDGE_COLORING_BENCHMARK.md)
- [有向最小全域木の速度とメモリ](ARBORESCENCE_BENCHMARK.md)
- [木の距離分布の速度とメモリ](TREE_DISTANCE_FREQUENCY_BENCHMARK.md)
- [オイラー閉路の数え上げ](DECIMAL_ADDITION_BENCHMARK.md)
- [動的木のパス積・動的グラフの成分加算](DYNAMIC_TREE_BENCHMARK.md)
- [最大流・最小費用b-flow](FLOW_BENCHMARK.md)
- [SCC・一般マッチング](GRAPH_ALGORITHMS_BENCHMARK.md)
- [CodonとPyPyのSCC・2-SAT比較](../../verify/library_checker/codon/README.md)
- [木分解・st-numbering・マンハッタンMST・k本の最短walk](GRAPH_DECOMPOSITION_BENCHMARK.md)
- [彩色・クリーク・独立集合・C4・Steiner木・chordal判定](GRAPH_ENUMERATION_BENCHMARK.md)
- [木の距離範囲和・区間最頻値・群の差](TREE_RANGE_BENCHMARK.md)
- [二部マッチング・区間Union-Find・部分木クエリ](LIBRARY_CHECKER_COMPARISON.md)

## データ構造・範囲クエリ

- [Union-Findの成分列挙](UNION_FIND_GROUPS_BENCHMARK.md)
- [TreapSetの削除領域再利用](TREAP_STORAGE_BENCHMARK.md)
- [TreapSetの空き枠回収とIntervalMapの再構築](TREAP_COMPACT_BENCHMARK.md)
- [RangeSetの区間更新と空き枠回収](RANGE_SET_BENCHMARK.md)
- [TreapSetの削除時の回転削減](TREAP_DELETE_BENCHMARK.md)
- [TreapSetの前後検索](TREAP_NEIGHBOR_BENCHMARK.md)
- [区間k番目の一括処理・動的y座標の点列挙](OFFLINE_SPATIAL_BENCHMARK.md)

- [子孫参照マージのセグメント木・Keyboard](SEG_TREE_TRAVERSAL_BENCHMARK.md)
- [二次元点の矩形アフィン変換と矩形和](RECTANGLE_AFFINE_SUM_BENCHMARK.md)
- [区間ソートと非可換な区間積](SORTABLE_ARRAY_BENCHMARK.md)
- [区間転倒数の一括処理と都度問い合わせ](RANGE_INVERSIONS_BENCHMARK.md)
- [永続区間アフィン変換・版間の区間コピー](PERSISTENT_AFFINE_BENCHMARK.md)
- [動的列・区間頻度](DATA_STRUCTURE_BENCHMARK.md)
- [BinaryTrie・Stern–Brocot木](BINARY_TRIE_PERFORMANCE.md)
- [Wavelet Matrix・一次式加算・区間加算](RANGE_QUERY_BENCHMARK.md)
- [区間代入・巨大配列](AFFINE_RANGE_BENCHMARK.md)
- [二次元の加算・範囲和](SPATIAL_QUERIES_BENCHMARK.md)
- [Deque・木の最小転倒数](DEQUE_TREE_ORDER_BENCHMARK.md)
- [区間過半数・nim積](NIMBER_MAJORITY_BENCHMARK.md)

## 数論・多項式・線形代数

- [集合冪級数の合成で変換を再利用する](SET_SERIES_CACHE_BENCHMARK.md)
- [GF(2^64)係数の畳み込み](BINARY_FIELD_CONVOLUTION_BENCHMARK.md)
- [NTT上限を超える畳み込み](LARGE_CONVOLUTION_BENCHMARK.md)
- [Dirichlet積と除算](DIRICHLET_BENCHMARK.md)
- [乗法的関数の総和](MULTIPLICATIVE_SUM_BENCHMARK.md)
- [上下限付き単調増加列の数え上げ](INCREASING_SEQUENCES_BENCHMARK.md)
- [64bit整数の畳み込み](CONVOLUTION64_BENCHMARK.md)
- [大量の階乗問い合わせ](FACTORIAL_QUERIES_BENCHMARK.md)
- [平方因子を持たない整数の計数](SQUARE_FREE_BENCHMARK.md)
- [固定法の離散対数](FIXED_DISCRETE_LOG_BENCHMARK.md)
- [2冪法の乗法畳み込み](MULTIPLICATIVE_CONVOLUTION_POW2_BENCHMARK.md)
- [巨大整数の10進・16進乗算](BIG_INTEGER_MULTIPLICATION_BENCHMARK.md)
- [巨大整数の商・余り](BIG_INTEGER_DIVISION_BENCHMARK.md)
- [線形漸化式の遠くの連続項](CONSECUTIVE_RECURRENCE_BENCHMARK.md)
- [素数の個数](PRIME_COUNT_BENCHMARK.md)
- [φ関数の総和](TOTIENT_SUM_BENCHMARK.md)
- [等比重み付き多項式和の速度とメモリ](POLYNOMIAL_EXPONENTIAL_SUM_BENCHMARK.md)
- [多変数の循環畳み込み](MULTIDIMENSIONAL_CONVOLUTION_BENCHMARK.md)
- [巨大整数の10進・16進加算](DECIMAL_ADDITION_BENCHMARK.md)
- [凹列のmin-plus畳み込み](MINPLUS_CONCAVE_BENCHMARK.md)
- [多項式の評価・補間・累積和](POLYNOMIAL_SAMPLING_BENCHMARK.md)
- [多項式の合成逆・剰余・因数分解](POLYNOMIAL_ALGORITHMS_BENCHMARK.md)
- [任意法・q二項係数](BINOMIAL_BENCHMARK.md)
- [整数・有理数](NUMBER_THEORY_BENCHMARK.md)
- [行列積・行列累乗](MATRIX_ALGORITHMS_BENCHMARK.md)
- [余因子行列](ADJUGATE_BENCHMARK.md)
- [F₂連立方程式・空間交差・長方形の和集合面積](F2_AND_RECTANGLE_BENCHMARK.md)

## 文字列・幾何

- [ユークリッド最小全域木とドロネー三角形分割](EUCLIDEAN_MST_BENCHMARK.md)
- [凸包の層分解](CONVEX_LAYERS_BENCHMARK.md)
- [三角形内の点数え上げ](TRIANGLE_POINT_COUNT_BENCHMARK.md)
- [文字列・両端回文木](STRING_ALGORITHMS_BENCHMARK.md)
- [最近点対](CLOSEST_PAIR_BENCHMARK.md)
