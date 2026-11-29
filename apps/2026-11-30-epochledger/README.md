# EpochLedger / 日付移行監査
2026-11-30 · ローカルWeb MVP

## 対象・選定理由
Excelの旧Macブック、部門間の表、CSV移行を扱う経理・データ移行・QA担当者。Microsoftの日本語・英語公式説明は1900/1904方式の1462日差とコピー時の変換問題を明示している。国内の実務解説も存在する。需要の存在を示唆するが、市場規模・検索数・課金意向は未測定。
- 日本: https://support.microsoft.com/ja-jp/excel/date-systems-in-excel
- 海外: https://support.microsoft.com/en-us/excel/date-systems-in-excel
- 競合: https://theomnikit.com/dev/excel-1904-date-system （列一括変換）
- 競合: https://toolvore.com/tools/excel-date-converter （一括変換・行エラー・出力）
- 関連: https://support.microsoft.com/en-gb/excel/basic-tasks-in-spreadsheet-compare （汎用ブック比較）

## 差別化仮説
変換そのものではなく、移行前後の対応済み数値を突き合わせ、正常変換・数値未変換候補・その他差異・空欄・不正値・先で表現不可を区別。期待シリアル値と暦日差を示し、修正対象の絞り込みと監査証跡を支援する。直接競合の網羅調査、顧客評価は未実施。

## 使い方・仕様
index.htmlをブラウザで開く。元・先の方式を指定し、日付セルだけを同じ行順で2列貼り付ける（カンマまたはタブ、見出しなし）。最大5000行、小数9桁までをBigIntで正確に比較。JSON/TSVは全行を出力。入力変更で旧結果を消去する。登録・外部API・保存領域・通信なし。1900方式の60日目全体、負値、指数表記は拒否。1900方式の1日目から9999-12-31、1904方式の0日目から9999-12-31を対応範囲とする。日内小数は時刻の正確な日単位表記。差は架空の閏日を除いた暦日差。数値が同じでも意図や原因を確定しない。元ブック変更、xlsx解析、行マッチング、数式や書式検証、許容誤差の自動適用は行わない。

## テスト
- node test.cjs: 固定18/18、決定的な生成500/500。双方向変換、日付、端点、架空日、精度、最大行数。
- python test_browser.py: Chromiumでサンプル、フィルター、JSON/TSV実ダウンロード、無効値、旧結果無効化、クリア、390px幅を確認。ページ例外・外部HTTP要求0。管理環境のfile://制限のため同一HTMLをインライン読込。実Excel・他ブラウザとの互換性未検証。
- 重複確認: 専用ブランチの324ディレクトリ名、1904/serial date/epochのコミット検索（該当なし）、hizuke-shiwakeのREADME（写真整理）を確認。全ソースの照合は未実施。
