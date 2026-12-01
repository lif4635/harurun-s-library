# 最長共通部分列

2つの列から順序を保って要素を選び、同じ列にできる最大の長さと、その実例を求めます。要素は飛ばせます。連続部分文字列を求める処理ではありません。

## 主な機能

- `lcs_length(first, second)`は最大の長さ、`restore_lcs(first, second)`は最長共通部分列を一つ返します。
- 通常はbitsetを使用します。同じ文字が多く出現する列に向いています。
- `sparse=True`では、値が一致する添字の組だけを処理するHunt–Szymanski法を使用します。順列や、種類の多い整数列・行単位の差分比較に向いています。

一致する添字の組の数をRとします。

$$
R = |\{(i,j) \mid \mathrm{first}[i]=\mathrm{second}[j]\}|
$$

長い方の長さをN、短い方をMとすると、疎な方式は期待 `O(N+M+R log(M+1))` 時間。長さのみなら`O(M)`空間、復元付きなら`O(M+R)`空間です。hash・比較を定数時間とします。

## 使い方

```python
from library_codex.string.LongestCommonSubsequence import lcs_length, restore_lcs

a = [10, 20, 30, 40]
b = [20, 10, 30, 40]
assert lcs_length(a, b, sparse=True) == 3
result = restore_lcs(a, b, sparse=True)
assert result in ([10, 30, 40], [20, 30, 40])

assert lcs_length("abcde", "ace") == 3
assert restore_lcs("abcde", "ace") == "ace"
```

- `lcs_length`: 0以上min(len(first), len(second))以下の整数。
- `restore_lcs`: 両入力の部分列となる値の列。添字の組ではありません。
- 復元結果の型: firstがstr・bytes・bytearray・tupleなら同じ型、それ以外はlist。
- 空入力の復元結果: 上記の型の空列。

## 方式の選び方

- 同じ値がほとんど重ならない長い列では`sparse=True`を検討します。二乗サイズのbitset辞書を避けられます。
- 例えば全要素が同じ場合、R=N×Mです。この場合に疎な方式を使うと遅くなるため、通常のbitset版を使ってください。
- 自動切替はしません。普段の呼出し方と既定の方式は変更していません。
- 通常版の長さ計算は`O(N ceil(M/w))`のword演算。wは多倍長整数の1桁のbit数です。復元はHirschberg分割を併用し、安全な上界は`O((N ceil(M/w)+N+M) log(N+M+1))`です。
- 通常版はhashできない要素にも対応し、その場合は`O(NM)`のDPへ切り替わります。疎な方式ではhash可能な要素が必要です。
- 複数の最適解がある場合、方式によって復元される列が異なることがあります。辞書順最小ではありません。

## 参考

- [Hunt–Szymanski: A fast algorithm for computing longest common subsequences](https://doi.org/10.1145/359581.359603)
- [kemuniku/cplibのLCS](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/str/lcs.nim)
