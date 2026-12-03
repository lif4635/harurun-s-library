# module追加・削除時のcatalog生成

## 変更内容

以前は旧catalogを現在のsource一覧と照合していたため、moduleを1つ追加・削除するだけでもcacheを破棄し、全moduleを再解析していた。

旧catalogを再利用する際の構造検査と、完成品のsource一覧検査を分離した。変更のないmoduleは再利用し、追加・編集したmoduleとその依存を含むbundleを更新する。削除したmoduleは出力から除く。`--check`と保存直前の検査は、現在のsource一覧との完全一致を引き続き要求する。

公開API・アルゴリズム本体・catalogのschemaは変更していない。生成器自身やcategory定義を変更した場合、または`--full`指定時は、従来どおり全moduleを再生成する。

## 測定条件

- 2026-12-03、PyPy 7.3.19 / Python 3.11.11、WSL2 Linux x86_64。
- 比較元は`5270c50899b7ed16ad8fff177630bcb0fe4587bc`のcatalog生成器。現在のsource・API説明・記事・metadataを両方式に同じ内容で渡した。
- 実ライブラリに検査用の2 modulesを加えたsnapshotをLinuxの`/tmp`へコピーし、各方式を新しいprocessで3回ずつ直列実行した。実行順は交互に変えた。
- 初回の全生成と保存を済ませた同じprocess内で、変更後の`build_catalog`だけを計時する。初回生成、JSON保存、全生成との照合は計時に含まない。cold startのCLI全体やWindows側checkoutの所要時間ではない。
- ピークRSSは更新後・全生成との照合前の`VmHWM`。PyPy本体・JIT・初回全生成も含むため、差分更新だけのメモリ使用量ではない。
- 追加は独立moduleを1つ追加。削除は依存元moduleを削除し、利用側を同じ結果を返す独立実装へ変更。名前変更は依存元のrenameと利用側のimport修正。依存変更は依存元の関数本体だけを編集した。

## 結果

時間・RSSは3回の中央値。件数は実際にAPI・bundleを再生成したmodule数で、削除したmoduleを含まない。

| 変更 | 旧版 | 変更後 | 再解析件数（旧→新） | 旧版RSS | 変更後RSS |
|---|---:|---:|---:|---:|---:|
| 追加 | 27.62秒 | 8.38秒 | 426 → 1 | 281.9 MiB | 250.6 MiB |
| 削除＋利用側の修正 | 26.44秒 | 8.76秒 | 424 → 1 | 265.7 MiB | 284.2 MiB |
| 名前変更＋import修正 | 27.22秒 | 8.92秒 | 425 → 2 | 277.5 MiB | 251.0 MiB |
| 依存元の実装変更 | 8.89秒 | 8.74秒 | 2 → 2 | 257.4 MiB | 272.8 MiB |
| 変更なし | 3.70秒 | 3.73秒 | 0 → 0 | 241.3 MiB | 262.2 MiB |

追加・削除・名前変更は約3.0〜3.3倍速くなった。既に差分処理できていた依存元の編集と変更なしでは、明確な改善は確認できない。RSSは増えるケースもあり、今回の変更を一律のメモリ削減とはしない。

全体のmetadata検査とfingerprint走査は残っている。変更数だけに比例する処理ではなく、追加1件でもこの条件では約8秒かかる。公開APIや提出コードの実行速度を改善した測定ではない。

## 正しさ

各測定で差分生成を全生成と照合し、比較元・変更後の結果hashも一致させる。比較から除くのは生成日時・全入力fingerprint・生成器fingerprint・入力stampの4項目だけで、全moduleの説明・API・source・standalone code・依存・category・統計は比較対象に含む。

専用testは追加・削除・rename・直接依存・推移依存・変更なし・全削除・ランダムな30回の編集を検査する。依存を含むstandalone codeを実行し、削除したmoduleを再解析件数に数えないこと、古いcatalogを完成品として保存できないこと、不正なcacheや生成器変更で全生成へ戻ること、解析失敗時に以前のcatalogが残ることも確認する。

PyPyの全回帰testは1475 passed・10 skipped（782.86秒）。catalog差分生成の専用18件もこの全体検査に含む。通常検査のAPI・catalog・Library Checker提出コード・Codon配布物の同期と説明監査は成功した。実リポジトリのcatalogも生成し直し、module・API・categoryの内容が旧版と完全一致することを確認した。

通常検査の再帰監査では、以前の`compare_check_planning.py`の結果整形helperに再帰が見つかった。明示stackへ置き換え、入れ子・setの順序・元データの維持・深さ2000の回帰testを追加した。8753関数の静的監査を再実行し、直接・相互再帰の検出は0件。これは計測区間外の補助処理であり、検査計画自体の高速化結果としては扱わない。

今回の性能測定はcatalog生成の5ケース×両方式×3回に限定した。全アルゴリズムの性能ベンチマークとオンライン提出は再実行していない。

## 再実行

リポジトリ直下からLinux/WSLのPyPyで実行する。比較は数十分かかる。workerは直列起動し、一時snapshotは正常終了時に削除する。

```sh
pypy3 library_codex/benchmarks/compare_catalog_incremental.py --repeat 3 --output verify/library_checker/benchmarks/comparisons/catalog-incremental.json
pypy3 -m pytest -q library_codex/verify/test_catalog_incremental.py
```

追加だけを調べる場合は`--cases add`を指定できる。[生データ](../../verify/library_checker/benchmarks/comparisons/catalog-incremental.json)に各回の時間・RSS・再解析件数、入力・結果・両生成器のhashを残す。

通常の更新と同期確認は次のcommandを使う。

```sh
pypy3 library_codex/tools/build_library_catalog.py
pypy3 library_codex/tools/build_library_catalog.py --check
```
