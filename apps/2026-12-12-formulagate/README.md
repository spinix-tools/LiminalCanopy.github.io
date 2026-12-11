# FormulaGate / CSV数式回帰検査
2026-12-12 · MVP · `index.html` をブラウザで開く。依存ライブラリ・登録・外部通信なし。

## 対象・選定理由
CSV出力を保守するSaaS開発者、QA、セキュリティ担当者。国内のJVN iPediaはCSV数式要素の中和に関する脆弱性を掲載し、国内技術解説でも注意が必要とされる。海外のOWASPは先頭記号、全角記号、制御文字、保存再読込時の挙動を問題としている。競合のToolHub・g3n-dataは単一CSVの候補検査と加工、Papa Parse・csv-stringifyはエスケープを提供する。需要の間接証拠であり、検索数・売上・支払意思は未調査。
- 国内: https://jvndb.jvn.jp/ja/contents/2026/JVNDB-2026-011928.html / https://comcomponent.com/knowledge/csv-injection/
- 海外: https://wstg.owasp.org/latest/11-Injection/12-CSV_Injection/ / https://toolhuben.com/ja/csv-formula-injection-scanner/ / https://g3n-data.com/tools/csv-formula-injection-scanner/ / https://csv.js.org/stringify/options/escape_formulas/

## 差別化仮説・操作
合成テスト用の改訂前後CSVを、安定した識別列と列名で照合。行・列の順序変更に依存せず、新規候補・候補値変更・解消・行削除・同一候補を区別する。単一CSVの無害化ではなくリリース前QAを狙う。初期例は候補2→3件、新規2・解消1・同一1。JSONレポートはセル値・識別値を含めない（列名は含む）。候補の表示上限500件、全候補はJSONに収録。既存616アプリ名と近接7件のREADMEを確認。DialectRelayはCSV解釈差分で数式安全性を対象外としており、今回とは異なる。全ソースの網羅比較は未実施。

## テスト
`node test.cjs`: 独立期待値との500生成比較、固定パース・分類・サンプル、異常入力7組、1000行上限に合格。`python test_browser.py` (Playwright / Chromium): 実HTMLのサンプル、絞り込み、JSON実ダウンロード、編集時の旧結果無効化、重複ID拒否、リセット、390px横溢れなし、JS例外・HTTP要求0件を確認。HTMLはset_contentで読み込み、file URL直接起動は未検証。

## 制限
各20万文字・1000データ行・80列、カンマ/セミコロン/タブ、厳密な二重引用符。前後は同一列名集合・空欄なしの一意ID。ヘッダーは構造検査のみで数式候補検査の対象外。符号付き数値も候補として残す。空白後の記号は追加の保守的ヒューリスティック。静的検査のみで数式実行・無害化・CSV再出力・Excel等の実際の解釈・保存再読込・他ブラウザは対象外または未検証。未検出は安全性を保証しない。秘密・個人情報・実データを入力しないこと。入力の永続保存・外部送信なし。
