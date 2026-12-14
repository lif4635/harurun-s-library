# 最小値・最大値を取り出し、指定した値も削除する

## 主な機能

同じ数値を複数個保持できる優先度付きキュー。最小値を取り出すだけでなく、途中の既存値を指定して1個削除できる。候補を追加しながら、期限切れなどの理由で任意の候補を外したいときに使う。

`ErasableHeap(values)`は最小値を優先し、`maximize=True`なら最大値を優先する。`values`は初期値のiterableで、整数の要素数ではない。構築はO(N)、先頭取得`top`はO(1)。追加・削除は償却O(log(H+2))で、Hは削除予約を含めて内部に残っている要素数。

## 使い方

```python
from library_codex.sequence_structure.ErasableHeap import ErasableHeap

heap = ErasableHeap([4, 1, 1, 3])
heap.erase(1)
first = heap.top()
removed = heap.pop()
heap.push(2)
heap.erase(3)
remaining = heap.tolist()

maximum = ErasableHeap([1, 4, 2], maximize=True)
maximum.erase(2)
largest = maximum.top()
ascending = maximum.tolist()
```

- `first`は1。最初にあった2個の1のうち、1個だけ削除した。
- `removed`も1。`top`と異なり、`pop`は返した値を取り除く。
- `remaining`は`[2, 4]`。削除済みの3は含まれない。
- `largest`は4。最大値を優先する設定でも、`ascending`は昇順の`[1, 4]`。
- `push`・`erase`は値を返さない。空の`top`・`pop`は`IndexError`。

## 削除予約とメモリ

先頭の値はすぐに取り除く。それ以外は別のヒープへ削除予約を入れ、先頭に来たときに実際に取り除く。`len(heap)`と`tolist()`は、予約済みの値を除いた現在の内容を返す。

たとえば0を残したまま、大きい値を追加してすぐ削除し続けると、論理的には1個でも内部のヒープは増えていく。内部の要素数Hと、現在残る個数Nは区別する必要がある。保持領域はO(H)で、自動の圧縮・再構築はしない。

削除予約をK個まとめて清掃する`erase`・`pop`の1回はO((K+1)log(H+2))かかる。ただし各予約を清掃するのは高々1回なので、操作列全体では償却対数時間になる。`top`の時点では先頭は清掃済みで、清掃をやり直さない。

必要なら`ErasableHeap(heap.tolist(), maximize=...)`で現在値から作り直せるが、列挙・sortを伴うため毎回は行わない。`tolist`は期待O(H+N log(N+2))時間・O(H)追加空間。これは数値の比較・hash・符号反転をO(1)とした計算量。

## 注意点

- `erase(value)`には、現在存在する値だけを渡す。存在確認はしないため、不在の値を渡すと個数と削除予約が壊れる。重複は呼び出し1回につき1個減る。
- 整数や有理数、通常の実数など、比較と符号反転ができる数値を使う。NaNは使わない。巨大整数では数値演算自体のコストもかかる。
- `tolist`・`str`・`repr`は値のhashを使う。昇順の表示であり、内部配列や最大値優先時の取り出し順ではない。
- `heap`・`erased`・`size`など内部属性を直接変更しない。削除予約と先頭が整っていることを前提に操作する。
- `repr`にはmaximizeの設定を含めない。文字列から同じ設定の構造を復元する用途には使わない。
