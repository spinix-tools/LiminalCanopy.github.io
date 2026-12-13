# FormatFrontier — 条件付き書式の改訂監査 v1.0
2026-12-14 | index.html をブラウザで開くだけ。登録・外部依存・外部通信なし。

## 対象・選定理由・差別化仮説
Excelで在庫表・進捗表・検査表などを保守する担当者、テンプレート制作者、表計算の教育担当。日本語版Microsoftサポートは優先順位・競合・停止の管理を解説し、Google Sheetsの海外向け公式ヘルプも先に真となるルールの優先を説明している。国内外の需要を示す間接証拠であり、市場規模・支払意思は未検証。
- 国内・競合: https://support.microsoft.com/ja-jp/excel/use-conditional-formatting-to-highlight-information-in-excel (Excel標準ルール管理)
- 海外・代替: https://support.google.com/docs/answer/78413 (Sheets標準ルール管理、最初の真を採用)
- 国内技術資料: https://learn.microsoft.com/ja-jp/office/vba/api/excel.formatcondition.priority (VBAでの優先順位管理)
仮説: 実際のデータを持ち込まず、改訂前後の数値範囲を網羅比較し、見た目の差と書式決定元・停止の差を分離できれば、既存のルール管理を補完できる。競合の全機能・独占性は未確認。既存661項目の名称、近接4作品のREADME、関連コミット検索3語を確認。KeyScopeと重複した初案は不採用。全ソースの網羅比較は未実施。

## 操作・制限
A/Bそれぞれ最大100ルール。1行: ID | 下限 | 上限 | #RRGGBB または - | 太字1/0/- | 停止1/0。整数±10億、両端含む、* は無制限。上位優先、属性ごとに最初の指定が勝ち、停止で下位を遮断する。未指定は無色・通常字という抽象状態。固定IDは同じ意味を示すと仮定。境界で区間分割し、全整数の書式・決定元、停止、各ルールの一致・遮断・寄与を集計。JSON保存可能。初期例では101値中30値が変化、最初の差は0。件数は可能な整数値数で実データ行数ではない。XLSX読込・実機Excel/Sheets照合・小数・数式・他属性・手動書式・異なる適用セルは対象外。個人情報を入力しないこと。

## テスト
node test.cjs: 600乱数比較（12,600値ペアとルール別集計）・異常10件・20億1値の境界を通過。python test_browser.py: Chromiumで初期例、コピー、異常入力、JSONダウンロード、390px幅、HTTP要求・JS例外0件を確認。HTML直接読込方式。ブラウザテストはPlaywrightとChromiumが必要。
