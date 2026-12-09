# 実行中の状態を右側に表示する

## 主な機能

Haru Deskを入れたVS Codeで、Pythonから書き出した値やグラフを右側のDebugパネルへ自動表示する。標準出力には書かない。

- `dump(value)`：式名、呼び出し位置、値を表示する。`INF`などの正の定数があれば、絶対値がその半分以上の数値を符号に応じて`INF`または`-INF`と表示する。
- `dump_flow(g, s, t)`：MaxFlowGraph・PushRelabel・MinCostFlowGraphの容量、流量、順方向と逆方向の残余容量を表示する。実行可能解を得たMinCostBFlowにも対応する。
- `dump_graph(n, edges)`：辺listからグラフや木を表示する。重み、多重辺、自己ループ、有向辺に対応する。
- `dump_array(values)`：`dump`との互換用。列や`tolist()`を持つ構造を同じテキスト形式で表示する。

フロー・グラフの書き出しは`O(V + E + B)`。`B`は文字列化した出力サイズ。値の表示では、値の列挙のほかに呼出元sourceの解析とINF定数の照合を行い、setは表示順を整列する。呼び出した時点だけを書き出す。

## 使い方

```python
from library_codex.graph_flow.MaxFlow import MaxFlowGraph
from library_codex.debug.DebugView import dump, dump_flow, dump_graph

g = MaxFlowGraph(4)
for u, v, capacity in [(0, 1, 3), (0, 2, 2), (1, 2, 1), (1, 3, 2), (2, 3, 3)]:
    g.add_edge(u, v, capacity)
g.flow(0, 3)
dump_flow(g, 0, 3)
dump_graph(4, [(0, 1), (1, 2), (1, 3)], name="tree")
INF = 10 ** 18
dist = [0, 4, INF, INF, 9]
dump(dist)
```

VS Codeで開いたworkspace内を作業directoryとして実行する。通常のターミナル、Haru DeskのRun、デバッガのいずれでも同じ形式で使える。戻り値は保存したJSONの絶対pathで、標準出力には何も追加しない。

`dump(dist)`は`dist = [0, 4, INF, INF, 9]`のように表示する。呼び出し元に`INF = 10 ** 18`があれば、絶対値が`5 * 10 ** 17`以上の数値を`INF`または`-INF`と表示する。同じprocess・同じ`name`の出力は同じfileを置き換える。違う`name`ならパネル上の選択欄で切り替えられる。

`labels`には頂点順の表示名、`positions`には頂点順の`[x, y]`を渡せる。座標のyは下向き。グリッドでは`positions=[(v % width, v // width) for v in range(n)]`を指定すると元の配置で表示できる。更新時にはドラッグした配置を維持し、`Reset view`で指定座標に戻す。

## 注意点

- JSONは作業directoryの`.haru-dump`へ一時fileを経由して保存する。Gitへ入れない場合は`.gitignore`へ`.haru-dump/`を追加する。
- 保存先は`directory`、環境変数`HARU_DUMP_DIR`、`.haru-dump`の順で選ぶ。自動表示の対象は開いたworkspace内の`.haru-dump`directoryだけ。
- Haru Deskが有効な、信頼済みworkspaceでPython fileを開いてから実行する。拡張の起動前に保存した古いfileは自動表示しない。
- 最大500頂点・3000辺・10000値・20000表示断片・2 MiB。値数には入れ子の容器も数える。深さ10以上の容器は省略表示する。上限超過や不正な入力は例外とし、以前のJSONを残す。巨大な入力は小さな再現ケースで調べる。
- `Residual`は正の残余容量を持つ辺だけを表示する。逆辺は破線。元の辺番号は詳細欄で確認できる。
- 最小カットと表示するのは、通常の最大流で流量保存を満たし、残余グラフでsinkへ到達できない場合だけ。流量上限で途中停止した結果や`change_edge`後の不整合な状態を最小カットと呼ばない。
- MinCostBFlowは実行可能解を得た後に使う。費用付きフローでは、表示から最適性を判定しない。
- フローやグラフは変更しない。`dump(obj)`と`dump_array(obj)`は`obj.tolist()`を呼ぶため、そのmethodの計算量・内部状態の扱いに従う。
- 実数・整数の辺情報は文字列で転送し、大きな整数をJavaScriptの数値へ丸めない。非有限の値は受け付けない。
- Haru DeskのTestsにある`Dump ON/OFF`で、sourceを編集せず書き出しを止められる。
- 環境変数`HARU_DUMP_ENABLED`が`0`・`false`・`off`・`no`なら、保存せず`None`を返す。渡したiteratorや`tolist()`も呼ばない。ただし、引数の式自体は通常どおり評価される。
- Haru Deskの提出用Copy・Bundleでは、DebugViewのimportと呼び出しを自動でコメント化する。
