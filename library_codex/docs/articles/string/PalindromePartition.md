# 最小個数の回文に分割する

文字列や整数列を、いくつの連続した回文に切り分けられるかを求めます。末尾へ要素を追加しながら最小個数を更新でき、実際の切り分け方も復元できます。

## 主な機能

- `PalindromePartition(sequence)` は、全prefixの最小回文分割数を保持するclassです。
- 長さNまでの構築・追加を合わせて期待 `O(N log(N+1))` 時間、`O(N)` 空間。要素のhash・比較を定数時間とします。
- 過去のprefixの最小個数は`count(end)`で`O(1)`、区間の復元は分割数Kに対して`O(K)`です。

## 使い方

```python
from library_codex.string.PalindromePartition import PalindromePartition

s = "abacdc"
solver = PalindromePartition(s)
assert solver.count() == 2
assert solver.ranges() == [(0, 3), (3, 6)]
parts = [s[l:r] for l, r in solver.ranges()]
assert parts == ["aba", "cdc"]
assert solver.count(3) == 1
assert solver.add("x") == 3
```

- `count()`: 現在の全体を分ける最小個数。空列なら0。
- `ranges()`: 左から並べた半開区間`[l, r)`のlist。各区間の中身が回文で、隙間なく全体を覆います。
- `count(end)`・`ranges(end)`: 先頭end要素だけを対象にします。end位置の要素は含みません。
- `tolist()`: 長さN+1の配列。要素iが先頭i要素の最小分割数です。

## 仕組み

回文木のsuffix linkを一つずつ辿ると、同じ文字が続く場合に二乗時間になります。長さの差が同じ回文群をseries linkでまとめ、DPの最小値を共有します。ノードは整数IDと配列で保持し、ノードごとのclassや空dictは作りません。

## 注意点

- 回文の種類数・出現回数ではなく、列全体を切り分ける個数です。
- `add`は1要素の追加です。文字列を渡す場合は1文字ずつ追加してください。
- 1回の追加だけを見ると、長いsuffix linkを辿って`O(N)`になる場合があります。追加全体の償却で上の計算量になります。
- 要素はhash可能で、格納後に比較結果やhashが変わらないものにしてください。
- 最小分割が複数ある場合は、そのうち一つを返します。辞書順は保証しません。
- 途中の書換え・削除には対応しません。

## 参考

- [kemuniku/cplibのseries link](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/str/palindromic_tree.nim)
- [Rubinchik–Shur: EERTREE, Section 4](https://arxiv.org/abs/1506.04862)
