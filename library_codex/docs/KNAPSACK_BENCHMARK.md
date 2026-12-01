# ナップサックのPyPy比較

## 対象

- `optimization/BoundedKnapsack.py`: 重さごとの最大価値。単調キューを使い、個数3以下では二進分割、容量で個数制限に届かない場合は無制限DPに切り替える。
- `optimization/KnapsackMeetInMiddle.py`: 容量以下の最大価値。整列済みの状態列を併合し、より軽く価値が高い状態に劣る状態を捨てる。

機能選定は[kemuniku/cplib](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/utils/knapsack.nim)を参照。Nim/C++との言語間速度比較ではなく、同じPyPy上の比較である。

## 再実行

```sh
pypy3 library_codex/benchmarks/compare_knapsack.py --repeat 3 --output verify/library_checker/benchmarks/comparisons/knapsack.json
pypy3 -m pytest -q library_codex/verify/optimization/test_bounded_knapsack.py library_codex/verify/optimization/test_knapsack_meet_in_middle.py
```

比較対象は同scriptに保存。個数制限付きは二進分割した0/1DP、半分全列挙は全状態の列挙・ソート・累積最大値。入力生成は計時外、各試行は新しいprocess、順番を交互にして3回測る。時間は関数全体、RSSは入力・Python runtimeを含むprocess peak。値だけでなく、個数制限付きの返り値全体のhashを照合する。

## 測定結果

2026-12-02、WSL Linux、PyPy 7.3.19 / Python 3.11.11。中央値、RSSは3回の最大値。

| 入力 | 比較実装 | 追加実装 | RSS 比較→追加 |
| --- | ---: | ---: | ---: |
| 80種類、容量60000、各1000個 | 0.4390秒 | 0.3401秒 | 108684→109808 KiB |
| 60種類、容量20000、各2個、重さは71の倍数 | 0.0111秒 | 0.0132秒 | 82572→82656 KiB |
| 36品物、巨大なランダム重量・価値 | 1.0627秒 | 0.0061秒 | 115440→82332 KiB |
| 36品物、重さ=価値=2の冪、順序シャッフル | 0.4614秒 | 0.0766秒 | 108652→114596 KiB |

- 個数が多いケースは約1.29倍。個数が少ないケースは約2ms遅い。単調キューだけを使う初案は約17msだったため、少数個への切替を採用した。初案は最終JSONには含めない。
- 半分全列挙のランダムケースは状態削減が強く効く。一般にこの倍率で速くなるとは限らない。
- 2の冪ケースでは状態削減に頼れない。ソートの回避で時間は減るが、追加実装のRSSは約6MiB大きい。
- 最速提出との比較やオンラインACではない。単純解との小規模比較と、この4入力での反復測定を実施した。

## 正しさの確認

個数制限付き1200入力を個数ごとの全遷移DPと比較。半分全列挙300入力を全部分集合、50入力を容量DPと比較する。空入力、重さ0、負の価値、巨大整数、到達不能な重量、入力非変更、例外、状態が指数個残る入力も固定testに保存した。記事の例はcatalogのstandalone codeだけで実行する。
