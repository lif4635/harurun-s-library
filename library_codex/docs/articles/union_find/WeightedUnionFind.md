# 値の差を管理するUnion-Find

## 主な機能

「頂点1の値は頂点0より5大きい」のような制約を追加し、ほかの2頂点間の差や、新しい制約が矛盾するかを調べる。

`merge(a, b, d)`が追加するのは、次の等式。

$$
w_b-w_a=d
$$

- `WeightedUnionFind`: 追加と問い合わせを償却O(alpha(N))で行う。追加済みの制約は取り消さない。
- `RollbackWeightedUnionFind`: 追加と問い合わせをO(log(N+1))で行い、過去の位置まで制約の追加を取り消せる。

Nは頂点数、alphaは逆Ackermann関数。数値の加減算・比較をO(1)とする。どちらも構築はO(N)。辺の重みの合計や、頂点の絶対値を管理する構造ではない。

## 使い方

```python
from library_codex.union_find.WeightedUnionFind import WeightedUnionFind

uf = WeightedUnionFind(4)
first = uf.merge(0, 1, 5)
second = uf.merge(1, 2, -2)
forward = uf.diff(0, 2)
backward = uf.diff(2, 0)
unknown = uf.diff(0, 3)
again = uf.merge(0, 2, 3)
conflict = uf.merge(0, 2, 4)
after = uf.diff(0, 2)
```

- `first`, `second`, `again`: すべて`True`。既に同じ差が定まっていても、矛盾しなければ`True`。
- `forward`, `backward`: `3`, `-3`。`diff(a, b)`はbの値からaの値を引く。
- `unknown`: `None`。頂点3とはまだ制約でつながっていない。
- `conflict`: `False`。差3が定まっているところへ差4は追加できない。
- `after`: `3`。矛盾した制約は採用しない。矛盾があった成分を恒久的に無効化する動作ではない。

## 代表頂点と値の基準

`find(v)`は代表頂点の番号、`weight(v)`はその代表から見た値の差。代表の値を0と置いたときの相対値なので、別成分と併合して代表が変われば`weight(v)`も変わる。2頂点間の差が欲しい場合は`diff(a, b)`を使う。

巻き戻し版の`find(v)`は、番号だけでなく次の組を返す。

- `root`: 代表頂点の番号。番号だけなら`leader(v)`でも取得できる。
- `offset`: `weight(v)`と同じ、vの値からrootの値を引いた差。

どちらも`size(v)`はvと同じ成分の頂点数、`component_count`は現在の成分数を表す。

## 制約を一時的に追加する

```python
from library_codex.union_find.WeightedUnionFind import RollbackWeightedUnionFind

uf = RollbackWeightedUnionFind(4)
uf.merge(0, 1, 5)
saved = uf.snapshot()
uf.merge(1, 2, -2)
joined = uf.diff(0, 2)
root, offset = uf.find(2)
rejected = uf.merge(0, 2, 4)
uf.rollback()
still_joined = uf.diff(0, 2)
uf.rollback(saved)
separated = uf.diff(0, 2)
kept = uf.diff(0, 1)
```

- `saved`: `1`。巻き戻し位置は、まだ取り消していない`merge`の呼出し件数。
- `joined`, `still_joined`: ともに`3`。最初の`rollback()`は、`False`になった最後の`merge`だけを取り消す。
- `root`, `offset`: この例では`0`, `3`。代表頂点は一般には最小番号とは限らない。
- `separated`: `None`。`rollback(saved)`で頂点2との制約を取り消した。
- `kept`: `5`。保存前の制約は残る。

## 注意点

- `merge`の返り値は「成分を新しく併合したか」ではなく「制約が矛盾しないか」。矛盾が一度でもあったことを保持したい場合は、呼出し側で`False`を記録する。
- 巻き戻し版は、矛盾した追加や同じ制約の再確認も1回の履歴として保持する。問い合わせは履歴を増やさない。
- `snapshot`は状態のコピーや永続版のIDではない。現在の履歴に残る位置にだけ戻せる。一度取り消した分岐の古い位置を、新しい分岐で再利用しない。
- 履歴が空の`rollback()`は`IndexError`。`rollback(0)`は空でも使える。
- 整数や`Fraction`など正確に加減算できる値を使う。浮動小数点の誤差を許す比較は行わず、自動でmodも取らない。
- 通常版の領域はO(N)。巻き戻し版は残している`merge`履歴H件を含めてO(N+H)。
