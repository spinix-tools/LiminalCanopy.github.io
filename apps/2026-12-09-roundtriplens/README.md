# RoundtripLens / CSV往復監査
2026-12-09 · v1.0 · index.htmlをブラウザで開くだけ。外部依存なし。

**対象・選定理由:** ECの商品マスター、在庫・ETL担当者、Excel利用者。Microsoftの日本語・英語サポートは先頭ゼロ、15桁の精度、指数・日付変換の問題を明記。国内のconbuは事前リスク検査、すぐ計算は文字列としてXLSX化、海外CSV Diffはキー別差分を提供。課題の存在は確認できるが、販売数・市場規模・支払意思は未検証。
- https://support.microsoft.com/ja-jp/excel/keeping-leading-zeros-and-large-numbers
- https://learn.microsoft.com/en-us/troubleshoot/microsoft-365-apps/excel/last-digits-changed-to-zeros
- https://www.conbu.jp/tool/excel-csv-auto-conversion-checker/
- https://sugukeisan.com/excel-csv-converter/
- https://www.csvdiff.org/

**差別化仮説:** 実際の再出力CSVと原本を突合し、列ごとに文字列完全一致と厳密10進数値同値を区別。異なる元値が同じ再出力値に合流した事実を表示する。数値同値も差分から消さない。既存のCSV比較と事前検査の間を埋める仮説で、独占性は未確認。

**操作:** 2つのヘッダー付きカンマ区切りCSVを貼る。安定した一意キー列名と数値列を指定し監査。キー・ヘッダーは完全一致、順序不問。空白キー・重複キー群は比較不能。列追加削除・片側キー・セル差分・合流をJSON保存。引用符、引用内改行、BOM対応。各200万文字、10,000行、80列。数値はASCII十進表記（指数部最大4桁）を文字列で正規化し浮動小数点丸めを回避。数値列の同一文字列は未検証のまま変更なしとする。非個人・非機密データのみ使用。入力の永続保存・外部送信なし。

**検証:** node test.cjs: 420件合格（固定・不正入力19件、乱数参照400件、10,000行1件）。python test_browser.py: Chromiumでサンプル、フィルター、JSON実保存、入力変更時無効化、不正CSV、初期化、HTML文字列の非実行、390px幅、JS例外・HTTP要求0件を確認。HTML直接読み込みで検証。初期例: 照合3行、差分7セル（数値同値2）、合流1群、消失1・追加1キー。Excel実機による再出力、他ブラウザ、市場需要は未検証。合流・15桁ゼロ化の観察は原因を確定しない。変更したキーの同一性推定や失われた値の自動復元、数式安全性診断は行わない。
