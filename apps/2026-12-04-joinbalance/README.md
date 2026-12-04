# JoinBalance — 結合集計監査 / Join aggregate audit
2026-12-04 / MVP. `index.html` をブラウザで開く。ネット接続不要。

## 対象・選定
ECの商品・在庫集計、業務データ分析、Excel/SQLの結合を行う担当者。日本語版Power Queryにも結合機能があり、Looker日本語資料はファンアウトによる集計誤りを説明している。海外のCSV結合ツールは行数、重複、不一致を事前検査する。競合が多いので、結合そのものではなく符号付き数量の変動の説明に特化した。
- 国内向け資料: https://support.microsoft.com/ja-jp/excel/merge-queries-power-query
- 国内向け課題: https://docs.cloud.google.com/looker/docs/best-practices/understanding-symmetric-aggregates?hl=ja
- 海外競合: https://csv-merge.usefuldock.com/ ; https://dataframe.tools/merge-join-builder/ ; https://data.sparkpond.com/join-csv/
- 海外関連: https://docs.cloud.google.com/looker/docs/reference/param-explore-symmetric-aggregates

## 差別化仮説
キーごとの結合倍率を計算し、両表の元行を1回ずつ集計した基準と結合後SUMを比較。複製・脱落の絶対変動を別に表示するため、合計差ゼロでも相殺を発見できる。結合行を生成しない。サンプルのINNERではAの行数2、合計200が維持されるが、複製1行・脱落1行・絶対変動200。競合の全機能や実需要・収益性は未検証。

## 操作・制限
見出しなしTSV（キー、符号付き整数）、各表5000行、値±10000000、空キー不可、文字列完全一致。INNER/LEFT/FULL対応。最大2500万結合行相当を集計だけで評価。JSON全キー、画面上位200キー。小数、複合キー、NULL、CSV引用符、SQL実行、正しい業務集計の推定は対象外。入力はブラウザ内のみ、永続保存・通信なし（JSONは任意のローカル保存）。個人情報・秘密情報は入力しないこと。

## テスト（実行済み）
- `node test.cjs`: 独立した行ペア列挙との900照合、無効入力6例、パーサ境界2例、相殺と最大5000×5000行の試験に合格。
- `python test_browser.py`: Chromiumでサンプル、FULL変更、旧結果無効化、JSONダウンロード、HTML文字列の非実行、無効入力、390px幅を確認。JS例外・HTTP要求なし。HTMLをset_contentで読み込み。別ブラウザ・実業務データ未検証。
- 重複調査: 会話内先行作品と比較。リポジトリのjoin/cardinality/aggregate/fanout/JoinBalanceコミット検索は該当なし。appsディレクトリの取得はファイル専用APIのため失敗。全作品照合未実施。
