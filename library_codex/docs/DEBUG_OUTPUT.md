# デバッグ出力

`PersistentQueue.tolist(version)` は指定した版の要素を先頭から末尾へ並べる。`str` と `repr` は最新版を表示する。要素数を $$N$$ として $$O(N+1)$$ 時間・追加空間。版や要素は追加しない。

`Polya.items()` は巡回型とその出現数を初出順で返す。各巡回型はサイクル長と個数の組を長さ順に並べたタプル。`str` は同じリスト、`repr` は `Polya([...])` の形式で、置換の一覧は展開しない。

`SubtreeIndex.tolist()` は深さ優先で初めて訪れた順に頂点番号を並べた `order` のコピーを返す。親配列ではない。`str` は同じ並び、`repr` は `SubtreeIndex(order=...)`。いずれも状態を変更しない。

`PalindromePartition.tolist()`は空prefixから全体までの最小回文分割数を返す。長さN+1、要素iが先頭i要素への答え。`str`は同じ配列、`repr`は型名付きで表示する。O(N)要素の列挙で状態は変更しない。

`PersistentDeque.tolist(version)`は指定版の列を順に展開する。`str`・`repr`は最新の版を表示する。O(N)時間・空間で、読み取りによるnode追加はない。共有された巨大な列も全要素を展開する。

`PersistentLinkCutTree.tolist(version)`は頂点番号順の値を返す。辺は含まない。O(N log(N+2))時間・O(N)追加空間で、版やnodeは増やさない。`str`・`repr`は最新の版の同じ内容。

`RetroactivePriorityQueue.items()`は最後に残る`(push時刻, 値)`を時刻順に返す。途中時刻の状態ではない。Nスロット・A残存要素に対しO(N)時間・O(A)追加空間。`str`・`repr`でも同じ内容を表示し、状態は変えない。

`PrioritySearchTree.items()`は有効な点だけを`(ID, x, y)`のlistでID順に返す。`str`は同じlist、`repr`は`PrioritySearchTree([...])`。固定点数Nに対してO(N)時間で、状態は変更しない。

`IntervalMap.items()`は左端順の`(left, right, value)`のlistを返す。各組は半開区間`[left, right)`への割当てで、隙間を含めない。`str`は同じlist、`repr`は`IntervalMap([...])`。全件列挙はO(I)時間・追加空間。表示で状態は変わらず、値は深いコピーではない。

## VS Codeの右側へ自動表示

`debug/DebugView.py`の`dump`・`dump_flow`・`dump_graph`で現在の状態を保存すると、Haru DeskがDebugパネルを自動更新する。`print`は標準出力、`dump`は式名と呼び出し位置を持つデバッグ表示として別に扱う。利用方法と制限は[DebugView](articles/debug/DebugView.md)を参照。

主要なデータ構造は、内部node配列ではなく利用者から見える論理的な内容を `str(obj)` と `repr(obj)` で表示します。

```python
segment = SegTree(lambda a, b: a + b, 0, [1, 2, 3])
print(segment)  # [1, 2, 3]
segment         # SegTree([1, 2, 3])
```

## 出力形式

| 構造 | `str(obj)` | 内容を直接取得するAPI |
| --- | --- | --- |
| Segment Tree・Lazy/Dual Segment Tree・Segment Tree Beats | `[value0, value1, ...]` | `tolist()` |
| Persistent Segment Tree | 最新versionの`[value0, value1, ...]` | `tolist(version)` |
| 2D Segment Tree | `[[row0...], [row1...], ...]` | `tolist()` |
| Dynamic Segment Tree | `{index: value, ...}` | `items()` |
| Fenwick Tree | `[value0, value1, ...]` | `tolist()` |
| SWAG Queue・Deque | 先頭または左端からのlist | `tolist()` |
| Erasable Heap・FastSet・BinaryTrie | 昇順のlist。multisetは重複を残す | `tolist()` |
| BitSet | 1 が立つ位置の昇順リスト。最下位ビットが位置 0 | `tolist()` |
| Union-Find | 連結成分ごとの2次元list | `groups()` |
| IncrementalMSF | `(追加順ID, u, v, 重み)`をID順に並べたlist | `edges()` |
| Implicit Treap・Dynamic Wavelet Matrix | 現在の列 | `tolist()` |
| SortableArray | 現在の配列順の`(key, value)`のlist。O(N)時間で状態を変えない | `tolist()` |
| TreapSet | keyの昇順list | `tolist()` |
| StaticThresholdSearch | 元の配列を入力順に表示。`repr`には比較方向の`smaller`も含める | `tolist()` |
| RangeSet | 半開区間の端点の組を左端の昇順に並べたlist | `intervals()` |
| PointSetRangeFrequency | 更新後の列を添字順に並べたlist | `tolist()` |
| RangeMajority | 更新後の列を添字順に並べたlist。O(N)時間・追加領域 | `tolist()` |
| OrderedMap | key順のdict | `items()` |
| Permutation Tree | node index順のdict list | `tolist()` |
| XorBasis | 昇順の簡約基底。表現できる値の全列挙ではない | `tolist()` |
| UnionRectangle | 追加順の長方形list | `tolist()` |

`repr(obj)` は同じ内容へ型名を付けます。たとえば `FastSet([2, 5, 9])` のように表示します。

## 計算量について

これらはデバッグ用です。通常は保持要素数に対して線形時間が必要で、Heapなどはsortも行います。提出コードの反復処理内では呼ばず、状態確認に使ってください。

圧縮BinaryTrieの`tolist()`は重複を含む昇順listをO(N)で返します。BinaryTrieMonoidの`items()`はキーの昇順の`(key, value)`のlistをO(D)で返し、strは同じ順序のdict、reprは`BinaryTrieMonoid({...})`です。どちらも全体XORを反映し、表示によって状態は変わりません。

Lazy/Dual Segment TreeとSegment Tree Beatsの `tolist()` は、保留中の遅延更新をleafへ反映してから値を返します。集約結果は変わりません。

## 両端回文木

`DequePalindromicTree.tolist()`と`str(obj)`は現在の列を先頭から末尾の順で示します。`repr(obj)`は`DequePalindromicTree([...])`です。列の長さをNとしてO(N)時間で、回文のカウンタや更新状態は変更しません。

## 群の差・木の距離更新・区間最頻値

`PotentialUnionFind.tolist()`は頂点番号順の`(代表頂点, その代表からの群の差)`を返します。`str`は同じlist、`repr`は`PotentialUnionFind([...])`です。経路圧縮だけを行い、制約は変更しません。

`CentroidDistanceFenwick`・`CentroidDistanceAdd`・`StaticRangeMode`の`tolist()`は現在値を元の頂点番号・添字順に返します。`str`は同じlist、`repr`は型名を付けます。`CentroidDistanceAdd`ではO(N log² N)、他2つではO(N)かかります。

## 両端キュー

`Deque.tolist()`は左端から右端の順の浅いコピーをO(N)時間・追加メモリで返す。`str`は同じlist、`repr`は`Deque([...])`。表示で列の内容や両端は変わらない。

## 区間代入

`RangeAssignSegTree.tolist()`は区間代入を反映した現在値をindex順に返す浅いコピー。`str`は同じlist、`repr`は`RangeAssignSegTree([...])`。O(N)時間で、opを呼び出さずに遅延情報を下ろし、論理値を変更しない。

## 一次式の区間加算

`RangeLinearAddRangeMin.tolist()`は、保留中の一次式加算も含めた現在値をindex順に返します。
`str`は同じlist、`repr`は`RangeLinearAddRangeMin([...])`です。時間・追加メモリはO(N)で、内部の遅延状態は変更しません。

## Tree Wavelet Matrix

`TreeWaveletMatrix.tolist()`と`str(obj)`は、constructorへ渡した頂点値を頂点番号順のlistで返します。`repr(obj)`は`TreeWaveletMatrix([...])`の形です。内部のHLD順や圧縮後のrankは表示しません。

## 長方形加算・点取得

`RectangleAddPointGet.items()`は登録点の`(x, y, 現在値)`を座標の辞書順に返す。重複登録は一つにまとめる。`str`は同じlist、`repr`は型名を付ける。O(N log²(N+1))時間・O(N)追加メモリで、更新状態は変更しない。

## Permutation Tree

`PermutationTree.tolist()`は、内部の平坦な配列から各nodeの`kind`、`left`、`right`、`minimum`、`maximum`、`parent`、`children`を読み出し、node index順のdict listで返します。`children`はcopyなので、返り値を変更しても木の親子関係は変わりません。`repr(obj)`は`PermutationTree([...])`の形です。

## 永続区間アフィン変換

`PersistentRangeAffineRangeSum.tolist(version)`は指定版の配列を添字順の新しいlistで返す。省略時と`str`は最後に作った版を使い、`repr`は`PersistentRangeAffineRangeSum([...], mod=...)`。O(N+1)時間・追加メモリで、ノード・版の追加や遅延状態の書き換えは行わない。

## 静的区間転倒数

`StaticRangeInversions.tolist()`は構築時の配列を添字順に返す浅いコピー。`str`は同じlist、`repr`は`StaticRangeInversions([...])`。`tolist()`はO(N+1)時間・追加メモリで、前計算した表やqueryの答えを変更しない。

## 木上の合成和と矩形アフィン変換

`TreePathCompositeSum.tolist()`は頂点番号順の値、`edges()`は入力順の現在の`(u, v, b, c)`を返す。`str`は両者の組、`repr`は型名と法を加えた表記。列挙はO(N)時間・追加メモリ。

`RectangleAffineSum.tolist()`は入力順の現在の重みで、無効な点は`None`。`str`は同じlist、`repr`は座標・重み・法を型名付きで表示する。列挙はO(N+1)時間・追加メモリ。保留中の作用を反映するが、論理的な値は変わらず、その後も更新・集計を続けられる。

## 子孫参照マージのセグメント木

`SegTreeTraversal.tolist()`は現在の葉を配列添字順の新しいlistとして返す。内部ノード・余った葉は含めない。`str`は同じlist、`repr`は`SegTreeTraversal([...])`。O(N+1)時間・追加メモリで、要素自体は深いコピーではない。表示で木の状態は変えない。

## 行列のFrobenius分解

`Frobenius.tolist()`は構築時の行列をmodで正規化した新しい二次元list。行・列は入力順で、直前の累乗結果や内部基底ではない。O(N²)時間・追加空間。`str`は同じ行列、`repr`は`Frobenius([[...], ...], mod=...)`。表示や返されたlistの変更で分解は変わらない。

## 辺・頂点の削除後の連結性

`CutConnectivity.tolist()[x]` は頂点 x だけを除いたときのグラフ全体の連結成分数。毎回新しい配列を O(N) 時間・空間で返す。`str` はその配列、`repr` は `CutConnectivity([...])`。表示しても削除は行わない。

## 凸多角形

`ConvexPolygon.tolist()` は `points` のコピーを返す。時計回りの入力は反転し、始点を再掲した末尾の点は 1 つ除く。辺の途中の点や連続する重複は残す。`str` はその列、`repr` は `ConvexPolygon([...])`。列挙は O(N)、表示は O(N+出力長)。

## 中心の辺更新と最小カット

`DynamicStarMinCut.tolist()`は中心から元頂点への辺重みを元頂点順に返す新しいlist。`str`は同じlist、`repr`は`DynamicStarMinCut([...])`。列挙はO(N)時間・追加メモリで、固定辺やカット候補の内部状態は含まない。`cut()`では最小カットを実現する、中心を含まない側の元頂点を昇順listで確認できる。いずれも更新状態は変更しない。

## 回文の区間判定

`PalindromeQuery.tolist()` は各中心の最長回文長を、文字・隙間の順に交互に並べた新しいリスト。空列なら `[]`。`str` は同じリスト、`repr` は `PalindromeQuery([...])`。列挙は $$O(N+1)$$ 時間・空間。表示しても半径表は変わらない。

## 区間加算・区間和

`RangeAddRangeSum.tolist()`は区間加算後の要素を添字順の新しいlistで返す。内部の差分や末尾の番兵は含めない。`str`は同じlist、`repr`は`RangeAddRangeSum([...])`。O(N)時間・追加空間で、表示後も更新・集計を続けられる。
