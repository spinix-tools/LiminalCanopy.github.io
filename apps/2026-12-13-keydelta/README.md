# KeyDelta — 突合前の正規化監査 (2026-12-13)

## 対象と選定理由
EC・在庫・商品マスタ担当者、Excel/CSV利用者、ETL担当者。日本語の全角・半角、空白、大小文字の表記差を吸収すると未一致は減る一方で、複数の行が同じキーに集まり意図しない結合増殖が起こりうる。実需の根拠は以下の公開資料であり、支払意思・市場規模・ヒット率は未検証。

- 国内: [Microsoft Power Query マージ](https://support.microsoft.com/ja-jp/excel/merge-queries-power-query)、[CSV不整合チェッカー](https://webdev-studio.jp/tools/csv-inspector)（表記ゆれ・重複検査）。
- 海外: [pandas merge](https://pandas.pydata.org/docs/user_guide/merging.html)、[dplyr join](https://dplyr.tidyverse.org/reference/mutate-joins.html)（結合多重性・検証）、[CSV Merge by Key](https://csv-merge.usefuldock.com/)（ブラウザ内の結合前診断、投影行数）。
- 差別化仮説: 同じ複合キーについて正規化前後の一致組を比較し、未一致だった左行の救済と、既一致左行への追加組、新たな多重一致を分離。単なる重複警告や結合実行ではなく、正規化規則の採否を検討できる。競合の全機能は未検証。
- 重複調査: 当チャットの過去案とは異なる。GitHubコミット検索 CSV join, cardinality, many-to-many, JoinAudit, merge keys, KeyDelta, normalization, CSV merge, 突合 は各0件。全apps一覧・ソースの網羅照合は未実施。

## 操作
index.htmlをブラウザで開く（単一HTML、ネット不要）。非個人データのCSVを左右へ貼り付け、1始まりの照合列番号を対応順で入力。NFKC、前後空白、小文字化を選び比較。最大各20,000行・100万文字。見出し必須。カンマ、引用符・引用符内改行、CRLF、BOM対応。空欄またはNFKC+trimで空になるキー構成要素を含む行は両条件で一致対象外。数値・日付への型変換は行わない。

キーごとに左右の出現数の積を合算。元の一致数は元キー別に積を合算するので巨大な結合を生成しない。新規一致左行は一致0→1以上、既一致への追加組は元から一致した左行の増加分、新規多重左行は一致数0/1→2以上（前二者と重なる場合あり）。JSONには全グループのキーと集計が入る。画面は300件まで。多重一致が不正か、正規化されたコードが同じ対象かは人間が確認。NFKCは全半角以外も変更。実データ運用・Shift-JISファイル直接読込・結合済みCSV出力は対象外。個人情報・秘密情報を入力しない。外部送信、サーバー保存、API、有料サービスなし。

## 検証結果
- `node test.cjs`: 500件の疑似乱数ケースを独立した行ペア全列挙と比較、CSV引用符・異常入力・列番号、各20,000行から4億組の投影を確認。PASS。
- `python test_browser.py`: Chromiumで初期結果（2→6組、新規一致左2行、既一致への追加1組、新規多重左2行、左外部結合6→8行）、JSONダウンロード、設定変更、無効入力、リセット、390px幅、JS例外/HTTP通信0件を確認。PASS。HTML直接読み込み方式。Python PlaywrightとChromiumがテスト実行時のみ必要。
