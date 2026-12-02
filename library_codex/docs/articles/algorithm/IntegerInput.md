# 整数列をまとめて読み込む

空白区切りの整数を、入力全体や分割した文字列を保持せずに読み込む。大量の整数を入力する問題向け。

## 主な機能

- 符号付きの十進整数を、入力順のlistまたは整数型の`array.array`へ格納する。
- 要素数が分かっていれば`count`を渡して領域を確保し、個数も検査する。分からなければ省略できる。
- 読み取りは既定で64 KiBずつ。Bバイト・N個の入力ならO(B)回の整数演算とO(N + chunk_size)の空間を使う。整数が機械語に収まらない場合、その桁数に応じた演算・格納コストが別途かかる。

## 使い方

先頭行の個数を読み、その後の整数を最後まで読み込む。標準入力では`stream`に`sys.stdin.buffer`を渡す。

```python
from io import BytesIO
from library_codex.algorithm.IntegerInput import read_ints

stream = BytesIO(b"3\n10 -2 +4")
n = int(stream.readline())
values = read_ints(stream, n)
assert values == [10, -2, 4]
```

固定幅の整数配列が必要なら`typecode`を指定する。

```python
from io import BytesIO
from library_codex.algorithm.IntegerInput import read_ints

values = read_ints(BytesIO(b"10 -2 4\n"), typecode="q")
assert values.tolist() == [10, -2, 4]
assert values.typecode == "q"
```

- `values[i]`: 入力でi番目の整数。要素数は読み取った整数の個数。
- `typecode=None`: `list[int]`を返す。整数の大きさを固定しない。
- `typecode="q"`など: 指定した整数型の`array.array`を返す。要素のバイト数は`values.itemsize`で確認できる。

## 注意点

- 現在位置からEOFまで読む。`count`は「ここで読み取りを止める個数」ではなく、残りの整数の総数。複数の配列を読む場合はまとめて読み、後から分ける。
- 対話型問題には使わない。EOFが来るまで待つ。
- `+`・`-`と十進数字を受け付ける。区切りはASCIIの空白、タブ、改行など6種類。小数、16進表記、桁区切りの`_`は受け付けない。
- 不正な文字、数字のない符号、`count`との個数不一致は`ValueError`。整数配列の範囲外は`OverflowError`。エラー時も入力位置は巻き戻さない。
- 小さい入力では通常の`read().split()`より遅い場合がある。入力処理以外やCPythonでの高速化は保証しない。

## 参考

- [Pythonの整数配列](https://docs.python.org/3.11/library/array.html): 型コードと値の範囲。
- [NyaanのPython入力実装](https://github.com/NyaanNyaan/library/blob/b3981adc80a800b2584980b01821324ea6c77183/unused/python/fastio.py): 固定サイズのバッファで読む方式を比較した。ここでは標準入力の差し替えやPyPy専用moduleを必要としない。
