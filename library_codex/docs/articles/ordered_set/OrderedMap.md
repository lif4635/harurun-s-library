# keyの順位も調べられる辞書

## 主な機能

`OrderedMap`は、keyと値を対応付けながら、keyを昇順に列挙したり、小さい方からk番目の組を取得したりするclass。登録順ではなくkeyの大小で管理する。`lower_bound`・`upper_bound`はkeyそのものではなく順位を返す。

keyの個数をNとすると、代入・削除・順位検索・k番目の取得は期待O(log(N+2))。登録済みkeyの値取得と包含判定は辞書による期待O(1)、全件の列挙はO(N)。構築は入力の組の個数をMとして期待O(M log(N+2))。

## 使い方

```python
from library_codex.ordered_set.OrderedMap import OrderedMap

scores = OrderedMap([(7, 70), (2, 20), (5, 50), (2, 21)])
ordered = list(scores.items())
found = scores.find(5)
missing = scores.find(4)
left = scores.lower_bound(5)
right = scores.upper_bound(5)
second = scores.kth_element(left)
fallback = scores.get(4, -1)
unchanged = list(scores)
scores[5] = 55
removed = scores.erase(7)
remaining = list(scores.items())
```

- `ordered`は`[(2, 21), (5, 50), (7, 70)]`。同じkeyは1個で、最後に渡した値を保持する。
- `found`は`(5, 50)`、`missing`は`None`。`find`の返り値は位置や代表元ではない。
- `left`は1、`right`は2。5未満・5以下のkeyの個数をそれぞれ返す。
- `second`は`(5, 50)`。`kth_element`は順位から`(key, value)`を得る。
- `fallback`は-1、`unchanged`は`[2, 5, 7]`。`get`・`find`では未登録keyを追加しない。
- `removed`はTrue、`remaining`は`[(2, 21), (5, 55)]`。

### 未登録keyを読む場合

```python
counts = OrderedMap(default_factory=int)
counts[8] += 1
counts[8] += 1
created = counts[3]
count_items = list(counts.items())
```

- `created`は0、`count_items`は`[(3, 0), (8, 2)]`。
- `obj[key]`だけは、未登録なら引数なしで`default_factory()`を呼び、返った値を登録する。既定では`None`を登録する。
- 登録したくない問い合わせには`get`か`find`を使う。初期値の生成が例外になった場合、この読み取りによるkeyの追加は行わない。

## 注意点

- 初期値は`(key, value)`の組のiterable。通常のdictを渡す場合は`OrderedMap(data.items())`とする。
- keyはhash可能で、key同士の等価判定・大小比較が一貫していること。登録後にhashや比較結果を変えない。valueは比較・hashできなくてもよい。
- `default_factory`は引数なしで値を返す関数を渡す。生成中に同じmapを更新しない。
- `lower_bound`・`upper_bound`は条件を満たすkeyがなければ`len(obj)`、空なら0。`kth_element`へ渡す前に範囲を確認する。
- `kth_element`は負の添字も範囲外も`IndexError`。`erase`は削除できたときTrue、未登録ならFalse。
- `items()`はlistやdict viewではなく、key順に組を返すiterator。valueをコピーしない。列挙中に追加・削除しない。
- `keys`・`values`は内部データ。片方を直接変更すると対応が壊れるので、更新にはmapの操作を使う。
- 計算量はkeyのhash・比較をO(1)とした期待値。初期値生成の時間は別にかかる。削除ノードは再利用するが、木の配列は過去最大の要素数に比例する領域を保持する。
