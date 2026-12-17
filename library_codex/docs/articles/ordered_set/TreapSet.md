# 値の追加・削除と、順位・前後の検索

## 主な機能

`TreapSet`は、重複しない値を昇順に管理するclass。通常の`set`のように追加・削除しながら、「小さい方から何番目か」「指定値のすぐ前・すぐ後は何か」を問い合わせられる。文字列やtupleも、要素同士を比較できれば使える。

現在の要素数をNとすると、追加・削除・包含判定・順位・前後の検索は期待O(log(N+2))。要素数の取得はO(1)、全要素の列挙はO(N)。

初期値が昇順か降順なら、重複があっても入力M個からO(M+1)で構築する。途中で順序が崩れたら、そこから通常の挿入を使う。一般の入力では異なる値の個数をNとして期待O(M log(N+2))。整列の有無を指定する必要はない。

## 使い方

```python
from library_codex.ordered_set.TreapSet import TreapSet

values = TreapSet([7, 2, 7, 5])
ordered = values.tolist()
second = values.kth(1)
before = values.bisect_left(5)
through = values.bisect_right(5)
at_least = values.ge(5)
after = values.gt(5)
at_most = values.le(5)
previous = values.lt(5)
missing = values.gt(7, default="なし")
added = values.add(4)
duplicate = values.add(5)
removed = values.discard(7)
remaining = values.tolist()
```

- `ordered`は`[2, 5, 7]`。入力の順序によらず昇順で、7は1個だけ。
- `second`は5。`kth`は位置を受け取り、値を返す。
- `before`は1、`through`は2。`bisect_left`は5未満、`bisect_right`は5以下の**個数**を返す。
- `at_least`と`at_most`は5。`ge`・`le`は指定値と等しいものを含む。
- `after`は7、`previous`は2。`gt`・`lt`は指定値と等しいものを含まない。
- `missing`は`"なし"`。条件を満たす値がなければ`default`を返す。省略時は`None`。
- `added`と`removed`はTrue、`duplicate`はFalse。追加・削除は集合が変わったかを返す。
- `remaining`は`[2, 4, 5]`。

## 大量に削除した後

削除した枠は次の追加で再利用する。すぐに要素を増やすならそのままでよい。少ない要素のまま使い続けるなら、削除を終えてから一度だけ `compact()` を呼ぶと、空き枠を取り除ける。

```python
from library_codex.ordered_set.TreapSet import TreapSet

ids = TreapSet(range(1000))
for i in range(998):
    ids.discard(i)
ids.compact()
assert ids.tolist() == [998, 999]
assert ids.add(12) and ids.kth(0) == 12
```

- 空き枠がなければO(1)。残ったN個を新しい配列に移すのにO(N+1)時間・追加空間を使う。長さPの旧配列を解放する処理も含めるとO(P+1)時間。
- 一時的に新旧両方の配列を持つ。配列が短くなっても、プロセスの使用メモリがすぐ減るとは限らない。

## 注意点

- 初期値はiterableを渡す。`TreapSet(10)`で10要素を作ることはできない。`TreapSet(range(10))`なら0から9を登録する。
- 同じ値を複数個保持する多重集合ではない。追加回数を数えたい場合は別途個数を管理する。
- `kth`は負の添字を受け付けず、範囲外なら`IndexError`。空の集合への`min()`・`max()`も`IndexError`になる。空の場合も値を返したければ`ge`などの`default`を使う。
- 要素同士の`==`・`<`・`<=`が一貫した全順序を定めること。整数と文字列の混在やNaNは対象外。登録後に要素の比較結果を変えない。
- 計算量は要素の比較をO(1)とし、乱択による木の平衡を仮定した期待値。木が偏ると1回の検索・更新はO(N)になる。文字列や独自classでは比較自体のコストもかかる。
- `tolist()`は新しいlistだが、格納した要素自体はコピーしない。`for value in values`で列挙中に追加・削除しない。
- 列挙中は`compact()`も呼ばない。内部の番号が変わるため、途中だった列挙は続行できない。
