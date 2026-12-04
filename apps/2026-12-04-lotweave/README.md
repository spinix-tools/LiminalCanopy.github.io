# LotWeave / 毛糸ロット割当
2026-12-04 · MVP · 外部依存なし

対象：編み物愛好家、教室、小規模作家。同じ色番でも染色ロットで色差が生じるため、総量が足りても同一ロットで編みたい部位に割り当てられない問題を扱う。
市場：国内の[ハマナカ](https://hamanaka.jp/faq)・[オカダヤ](https://www.rakuten.ne.jp/gold/keitomarche/guide/keito.html)は同一ロット利用や別ロットの使い分けを推奨。海外の[Woolio](https://woolio.app/)・[Rowly](https://rowlyknit.com/features/yarn-stash)は在庫・ロット管理、[Ambki](https://ambki.com/yarn-stash-allocation-board/)は在庫割当を扱う。差別化仮説：部位を分割せず、既存ロット別の追加調達重量を厳密に最小化し、総量不足とロット制約による追加負担を分離する。競合全機能・市場規模・購入意向は未検証。
重複確認：専用ブランチ440ディレクトリ名、yarn/skein/dye lotのコミット検索、ThreadGlyph・FitLot・ShimLotのREADME、本会話の既存作を比較。全ソース照合は未実施。

使い方：index.htmlをブラウザで開き、ロット名,残量g と 部位名,必要g を入力（最大5ロット・12部位、整数g）。左右など同一ロットにしたい部位は合算して1行にする。計算・サンプル・JSON保存に対応。部分集合DPで追加重量を最小化し、同値なら追加調達ロット数を最小化する。例：在庫100+100g、需要80+70+50gでは総量不足0g、最小追加20g。
制限：同一商品・色番、重量の確定値、既存ロットの任意量の追加購入を仮定。玉単位の購入、新ロット、色差の実測、編み上がり、在庫の実在性は対象外。外部通信・有料API・個人情報収集なし。

検証：`node test.cjs` 合格（独立全探索300ケース、固定3件、不正入力6件、在庫0g、最大5×12）。`python test_browser.py` 合格（Playwright/Chromium、入力変更・旧結果無効化、JSONダウンロード、エラー、リセット、390px幅、外部HTTP要求・JS例外0件）。file URLは環境制限で拒否されたため同一HTMLをset_contentで検証。他ブラウザ・実制作未検証。
