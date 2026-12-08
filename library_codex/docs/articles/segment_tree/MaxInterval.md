# 一点更新と最大・最小部分配列和

## 主な機能

数列の値を1か所ずつ置き換えながら、指定した半開区間の中で「連続する1要素以上を選んだ和」の最大値・最小値を求める。正負が混じる得点列から、合計が最大の連続部分を選ぶときなどに使う。

`MaxInterval`は1区間の集約値を表すclass。`max_interval_segment_tree(values)`は、その集約値を使う`SegTree`を作るfunction。構築O(N)、一点代入と部分区間の取得O(log N)、全体の取得`all_prod()`はO(1)。

`tree.prod(l, r).maximum`が表す値は、空でない照会区間について次のとおり。

$$\max_{l\le i<j\le r}\sum_{k=i}^{j-1}a_k$$

返すのは和の値で、最大になる部分配列の端点は保持しない。

## 使い方

```python
from library_codex.segment_tree.MaxInterval import MaxInterval, max_interval_segment_tree

tree = max_interval_segment_tree([-2, 3, -1, 4, -5])
whole = tree.all_prod()
summary = (whole.sum, whole.maximum, whole.minimum)
middle = tree.prod(1, 4)
middle_best = middle.maximum
tree.set(2, MaxInterval.single(-10))
after = tree.all_prod().maximum
empty = tree.prod(2, 2)
```

- `summary`は`(-1, 6, -5)`。全体の和は-1、最大は部分列`[3, -1, 4]`の6、最小は`[-5]`の-5。
- `middle_best`は6。半開区間`[1, 4)`、つまり`[3, -1, 4]`の中だけで選ぶ。
- `after`は4。位置2を-10へ置き換えた後は、`[4]`が最大になる。
- `empty.length`は0、各和は0。空区間用の単位元であり、空でない区間で和0の部分配列が見つかったという意味ではない。

## 集約値の読み方

- `length`: 区間内の要素数。
- `sum`: 区間全体の和。
- `maximum`・`minimum`: 空でない連続部分の和の最大値・最小値。
- `left_maximum`・`left_minimum`: 区間の左端を含む、空でないprefixの和の最大値・最小値。
- `right_maximum`・`right_minimum`: 区間の右端側の要素を含む、空でないsuffixの和の最大値・最小値。

たとえば上の`middle`では、prefixは`[3]`・`[3, -1]`・`[3, -1, 4]`。`left_maximum`は6、`left_minimum`は2。各属性の読み取りはO(1)。

## 同じ値の繰り返しと連結

```python
from library_codex.segment_tree.MaxInterval import merge_max_interval

negative = MaxInterval(-3, 4)
negative_summary = (negative.sum, negative.maximum, negative.minimum)
combined = merge_max_interval(negative, MaxInterval.single(5))
combined_best = combined.maximum
identity = MaxInterval()
```

- `negative`は`[-3, -3, -3, -3]`を表し、`negative_summary`は`(-12, -3, -12)`。全要素が負でも、最大値を0へ切り上げない。
- `combined`はその右へ5を連結した集約値。`combined_best`は5。左右の順序を守る。
- `identity`は空区間。`MaxInterval(5)`もlengthの既定値が0なので空区間になる。1要素には`single(5)`または`MaxInterval(5, 1)`を使う。
- constructorと連結はO(1)。繰り返した値の配列を実際には作らない。

## 注意点

- 更新は`tree.set(i, MaxInterval.single(x))`。数値xだけを直接渡さない。
- `tree.add`は集約値同士の連結であり、数値への加算には使わない。数値を増やすなら`tree.set(i, MaxInterval.single(tree.get(i).sum + delta))`とする。
- `prod`・`all_prod`の返り値やその属性を直接書き換えない。木の内部と同じobjectを返す場合がある。
- `merge_max_interval`は入力を変更しないが、片方が空ならもう片方をそのまま返す。常に新しいobjectになるわけではない。
- 空部分配列も選べる問題なら、空でない区間で得た最大値と0の大きい方を答えにする。
