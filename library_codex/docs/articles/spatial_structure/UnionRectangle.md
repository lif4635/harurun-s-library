# 長方形を重ねた図形の面積と周長

## 主な機能

一辺 2 の正方形を二つ、辺をそろえて横に並べると、幅 4、高さ 2 の長方形になる。面積は 8、周長は共有する辺を除いて 12。

- `union_rectangle_area(rectangles)` は、重なった部分を一度だけ数えた面積を返す。
- `union_rectangle_perimeter(rectangles)` は、外周と穴の縁を足した長さを返す。

## 使い方

一枚の長方形は `(left, right, bottom, top)` の順に指定する。領域は $$[\mathrm{left},\mathrm{right})\times[\mathrm{bottom},\mathrm{top})$$。

```python
from library_codex.spatial_structure.UnionRectangle import union_rectangle_area, union_rectangle_perimeter

rectangles = [(0, 2, 0, 2), (2, 4, 0, 2)]
assert union_rectangle_area(rectangles) == 8
assert union_rectangle_perimeter(rectangles) == 12
```

一枚ずつ登録するなら `UnionRectangle` を使う。次の例では外側が一辺 4、中央の穴が一辺 2 の正方形になる。

```python
from library_codex.spatial_structure.UnionRectangle import UnionRectangle

r = UnionRectangle()
r.add(0, 4, 0, 1)
r.add(0, 4, 3, 4)
r.add(0, 1, 1, 3)
r.add(3, 4, 1, 3)
assert r.run() == 12
assert r.perimeter() == 24
r.add(1, 3, 1, 3)
assert r.perimeter() == 16
```

## 返り値

- `run()` は面積、`perimeter()` は周長を一つの数で返す。穴を埋めると内側の縁が消えるので、この例の周長は 8 短くなる。
- 離れた領域があればすべて足す。有効な長方形がなければどちらも 0。
- `tolist()` は追加した長方形を入力順に並べたリストのコピーを返す。

## 注意点

- 幅または高さが 0 以下の長方形は登録されるが、計算では無視する。端点を自動で入れ替えない。
- 負の座標や重複も扱える。整数座標なら丸め誤差はない。
- `add` は償却 $$O(1)$$。長方形が $$N$$ 枚なら、面積も周長も一回あたり $$O(N\log N)$$ 時間、$$O(N)$$ 追加領域。登録内容はそのままで、毎回計算し直す。

## 仕組み

左から右へ走査するとき、同じ位置で始まる長方形をすべて加え、次に終わる長方形をすべて除く。覆う長さの増加分と減少分を足すと、縦の境界の長さになる。共有辺では覆う長さが変わらない。縦横を入れ替えると横の境界も求まる。
