# 巨大整数の除算

10進・16進の整数を文字列で受け取り、商と余りを文字列で返す。負の商を切り下げるか、0方向に丸めるかを選べる。

## 主な機能

- `divide_decimal(first, second)` は10進の除算。Pythonの整数変換の桁数上限を変えずに使える。
- `divide_hex(first, second)` は16進の除算。小文字も読み、結果は大文字にそろえる。

## 使い方

$$-17$$ を $$5$$ で割ると、Python の `divmod` では $$-17=(-4)\times5+3$$、0方向に丸めると $$-17=(-3)\times5-2$$。

```python
from library_codex.number_theory.BigIntegerDivision import divide_decimal, divide_hex

assert divide_decimal("-17", "5") == ("-4", "3")
assert divide_decimal("-17", "5", trunc=True) == ("-3", "-2")
assert divide_decimal("100000000000000000001", "3") == ("33333333333333333333", "2")
assert divide_hex("-ff", "10", trunc=True) == ("-F", "-F")
```

## 返り値

- `(q, r)`：商と余りの順。被除数を $$A$$、除数を $$B$$ とすると $$A=qB+r$$ を満たす。
- `q`：既定では $$\lfloor A/B\rfloor$$。`trunc=True` なら小数部分を捨てて0方向に丸める。
- `r`：絶対値は $$|B|$$ 未満。0以外なら、既定では除数と同符号、`trunc=True` では被除数と同符号。

## 注意点

- 除数が0なら `ZeroDivisionError`。先頭の符号や余分な0があっても同じ。
- 数字は半角で、符号は先頭の `+` か `-` のみ。空白、`_`、`0x`、空文字列は `ValueError`。
- 返り値には先頭の余分な0や `+` を付けない。ゼロは `"0"`。

## 計算量

入力の合計桁数を $$N$$、整数の除算時間を $$D(N)$$、乗算時間を $$M(N)$$ とする。

- 10進：除数が512桁以内なら $$O(N)$$。長い被除数は上位から区切り、直前の余りに次の桁をつないで割る。一般の上界は $$O((D(N)+M(N)+N)\log(N+1))$$。
- 16進：組み込みの整数変換と除算で $$O(D(N)+N)$$。
- どちらも追加領域は $$O(N)$$。
