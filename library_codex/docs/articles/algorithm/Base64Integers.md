# 整数列の符号化と復号

長さ `n` の整数列の各要素を `w` ビットで表し、6ビットずつ文字に変換する。空でない列では先頭の1文字に `w` を記録する。

## 主な機能

- `encode_integers(values)` は全要素が非負なら最大値のビット長と6の大きい方を `w` とする。各要素は符号なし64ビット以内とする。
- `encode_integers(values, signed_bits=w)` は負数を含む場合に限り、全要素の下位 `w` ビットを使う。既定は64ビット。
- `decode_integers(encoded, signed=False)` は入力順の整数列を返す。負数を含む列の復元には `signed=True` を指定する。

符号化・復号ともに `O(n)` 時間。空列は空文字列に対応する。

## 使い方

```python
from library_codex.algorithm.Base64Integers import decode_integers, encode_integers

assert decode_integers(encode_integers([0, 63, 64])) == [0, 63, 64]
s = encode_integers([-128, 0, 127], signed_bits=8)
assert decode_integers(s, signed=True) == [-128, 0, 127]
```

負数を含む列では、すべての要素について次を満たす幅を選ぶ。

$$
6\le w\le 64,\qquad -2^{w-1}\le a_i<2^{w-1}
$$

6ビット未満では末尾の埋め合わせの0が余分な要素として復号されることがある。
