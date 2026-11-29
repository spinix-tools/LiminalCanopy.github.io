# TableEcho / 表見出し差分監査

2026-11-29 | `index.html` をブラウザで開く。登録・依存ライブラリ・外部API不要。

## 対象・選定理由
自治体・企業のWeb担当、制作会社、アクセシビリティQA担当。複雑な表の改修では参照先が有効でも別の見出しに変わる場合がある。日本語MDNと海外の実務ガイドは明示的な見出し関連付けを解説している。市場規模・利用意向は未測定。

## 競合・差別化仮説
- 国内向け資料: https://developer.mozilla.org/ja/docs/Learn_web_development/Core/Structuring_content/Table_accessibility
- 海外実務: https://www.ssa.gov/accessibility/andi/help/developerguide.html
- 競合: https://accessibilitytoolset.com/tools/text/table-accessibility-checker/ （構造検査）
- 競合: https://www.toolsfyi.com/tools/design-tools/html-table-header-reference-auditor （参照監査）
- 競合: https://pypi.org/project/table-a11y/ （属性補完）
- 仮説: 単一版の検査より、同一セルIDをキーにした二版の参照差分が改修時のレビューに役立つ。競合の全機能は未確認。

## 機能・制限
各HTML最大100,000文字・5,000要素。一意なtdのidをキーに同一表内の明示的headers参照、見出しテキスト、欠落・重複・誤参照を比較する。順序だけの変更とデータ値変更は無視。追加・削除と比較対象外化は区別できない。scope・暗黙割当・再帰参照・CSS/ARIA・実際の読み上げ・意味上の正しさは未評価。入力は端末内処理、永続保存・外部通信なし。秘密・個人情報を入力しないこと。適合性認証ではない。

## テスト
`python test_browser.py`（Playwright・Chromiumが必要）。環境のfile URL制限のため同一HTMLをset_contentで読み込み。13比較ケース合格、初期例4セル中2差分・1要確認、JSON実ダウンロード、旧結果無効化、入力上限、390px表示、スクリプト非実行、HTTP要求・JS例外0件を確認。実際の支援技術は未検証。

## 重複確認
専用ブランチ313アプリのディレクトリ名と関連3語（table accessibility / headers / rowspan）のコミット検索を確認。直接重複は見つからなかったが全ソース未照合。
