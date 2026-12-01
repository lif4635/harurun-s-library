# 回文分割と疎なLCSのPyPy比較

## 対象と比較方法

- `PalindromePartition`: series linkで最小回文分割を更新する。比較対象は既存`PalindromicTree`を構築し、各prefixの回文接尾辞を全て辿るDP。返すprefix別DP配列全体を照合する。
- `LongestCommonSubsequence`: `sparse=True`のHunt–Szymanski法を、既定のbitset方式と比較する。復元結果は最適解が複数あるため、長さ一致と両入力の部分列であることを検査する。
- `lcs_default`: 変更前`276df5094c2b72a80a479190e33a954e23e03579`の通常版と、変更後の通常版を比較する。旧sourceは通常のmodule名前空間で読み込む。

全ケースは同一入力・同一PyPyで、実行順を交互にして3回ずつ、新しいprocessで計測する。時間は構築を含む関数実行全体。入力生成・検証は計時外。RSSはPython runtimeと入力も含むprocess peak。

## 再実行

```sh
pypy3 library_codex/benchmarks/compare_string_dp.py --repeat 3 --output verify/library_checker/benchmarks/comparisons/string-dp.json
pypy3 -m pytest -q library_codex/verify/string/test_palindrome_partition.py library_codex/verify/string/test_longest_common_subsequence.py library_codex/verify/string/test_string_utilities.py
```

## 結果

2026-12-02、WSL Linux、PyPy 7.3.19 / Python 3.11.11。CPU・OS・source hash・入力hash・各試行の値はJSONへ保存。時間は中央値、RSSは最大値。

| 入力 | 比較対象 | 追加方式 | RSS 比較→追加 |
| --- | ---: | ---: | ---: |
| 回文分割: 同一文字12000字 | 0.1793秒 | 0.0184秒 | 91404→87928 KiB |
| 回文分割: ab反復12000字 | 0.1058秒 | 0.0345秒 | 91472→90004 KiB |
| 回文分割: 26文字種のランダム100000字 | 0.0466秒 | 0.0680秒 | 105012→106572 KiB |
| LCS長: 20000要素の2順列 | 0.1130秒 | 0.0189秒 | 111720→87740 KiB |
| LCS復元: 12000要素の2順列 | 0.1616秒 | 0.0187秒 | 110984→85704 KiB |
| LCS長: 2文字種のランダム3000字 | 0.0052秒 | 0.4148秒 | 82812→83772 KiB |
| LCS復元: 2文字種のランダム3000字 | 0.0516秒 | 0.7780秒 | 84100→152692 KiB |
| LCS通常版の変更前後: 同じ3000字 | 0.0060秒 | 0.0051秒 | 82964→82868 KiB |

- 回文分割は回文接尾辞が多い入力で速い。ランダム文字列は単純なsuffix link DPの方が軽かった。全入力での定数倍改善ではない。
- 疎なLCSは順列の長さ計算で約6倍、復元で約8.6倍。小さい文字集合では一致箇所が膨らみ、時間も復元用メモリも悪化する。そのため既定方式は変更せず、`sparse=True`で明示的に選ぶ。
- 通常版の変更前後は数msの測定であり、高速化を主張する根拠にはしない。既存のbitset処理は維持している。
- 最速提出との比較やオンラインACではない。上の8入力で反復測定した結果。

## 正しさの検証

- 回文分割は長さ0〜11の全二値列4095通りとランダム300列で、各prefixの最小個数と復元区間を二乗DPに照合する。
- LCSは5000組で、通常版・疎な方式それぞれの長さと復元結果を単純DPに照合する。
- Unicode、bytes、tuple、空列、同じ値の反復、通常版のhash不可要素、例外後の状態保持、10万要素の非再帰処理を固定testに残す。
- 記事のコードはcatalogのstandalone codeで実行する。LCSの返り値の型は、str・bytes・bytearray・tuple・listそれぞれを確認する。

## 参照

- [kemuniku/cplibの回文木とseries link](https://github.com/kemuniku/cplib/blob/f835598fec8e14039cf654a67f0244e0a654d035/src/cplib/str/palindromic_tree.nim)
- [Rubinchik–Shur, EERTREE](https://arxiv.org/abs/1506.04862)
- [Hunt–Szymanski, A fast algorithm for computing longest common subsequences](https://doi.org/10.1145/359581.359603)
