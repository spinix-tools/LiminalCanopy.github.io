# DialectRelay / CSV取込差分 v1.0
2026-11-30。index.htmlをブラウザで開く。登録・サーバー・依存ライブラリ不要。

## 対象・選定理由
日本・海外のEC商品マスター、ETL、CSV連携の移行担当者。区切り文字や引用符設定を変更しても、同じ列数のまま値がずれることがある。日本語のViewCSV、ToolkitsLabは地域差や区切り変換を扱う。海外のDuckDB、BQTools、Data Engineer Toolkitは方言推定・検証を提供。需要の間接証拠であり市場規模や支払意思は未確認。
- https://viewcsv.app/ja/format-csv
- https://toolkitslab.com/tools/csv-delimiter-converter
- https://duckdb.org/2023/10/27/csv-sniffer
- https://www.bqtools.com/data/csv-dialect-detector/
- https://dataeng.tools/validate

## 差別化仮説・操作
推定器ではなく同一入力の旧・新設定を物理開始行で照合する。列数が一致していてもセル値・レコード境界の変更を検出。4区切り×2引用設定の全8候補の列数適合を表示するが自動採用しない。初期例は両設定とも3レコード・列数不一致0、全3開始行でセル変更。2番目の例は引用内改行による境界変化を表示する。JSON保存、差分フィルタ、モバイル対応。既存apps一覧・近似7件のREADMEを確認（KeyPrism、JoinDelta、SchemaFork等はキー照合・結合・スキーマ検証）。全ソース未照合。

## 検証
`node test.cjs`: 固定15件、生成500件の引用付きCSV往復検証に合格。`python test_browser.py`: Chromiumで初期例、境界変更、JSON実ダウンロード、編集時の無効化、解析エラー、フィルタ、入力HTML非実行、390px幅を確認。JS例外・HTTP要求0。HTMLをインライン読み込みして検査（file URL未検証）。

## 制限
100,000文字・2,000レコード・100列。先頭BOM除去、CR/LF/CRLF、厳密な二重引用符と二重化エスケープ、または引用処理なし。空行は1セル。文字コード、型推論、実際のExcel/ETL設定互換性、数式安全性は未検証。比較不能時の差分件数0は一致を意味しない。JSONにはセル値が含まれる。秘密・個人情報を入力しないこと。入力の外部送信・永続保存なし。
