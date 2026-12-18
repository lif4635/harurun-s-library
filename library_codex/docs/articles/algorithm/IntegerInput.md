# 空白区切りの整数列の読み込み

## 主な機能

バイナリストリームから EOF まで十進整数を読み、入力順に返す。既定では 64 KiB ずつ読み込む。

## 使い方

標準入力では `stream` に `sys.stdin.buffer` を渡す。

```python
from io import BytesIO
from library_codex.algorithm.IntegerInput import read_ints

stream = BytesIO(b"3\n10 -2 +4")
n = int(stream.readline())
assert read_ints(stream, n) == [10, -2, 4]

values = read_ints(BytesIO(b"10 -2 4\n"), typecode="q")
assert values.tolist() == [10, -2, 4]
```

- `count` は残りの整数の総数。指定しても EOF まで読み、個数が異なれば `ValueError` を送出する。対話型問題には使えない。
- 既定の返り値は `list[int]`。固定幅の整数配列 `array.array` が必要なら `typecode` を指定する。範囲外の値は `OverflowError`。
- 符号は `+` と `-`、区切りは ASCII の空白文字。小数や 16 進表記は受け付けない。

## 参考

- [Pythonの整数配列](https://docs.python.org/3.11/library/array.html): 型コードと値の範囲。
- [NyaanのPython入力実装](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/unused/python/fastio.py): 固定サイズのバッファで読む方式を比較した。
