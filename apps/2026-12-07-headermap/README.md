# HeaderMap — 表見出しの関連監査 / Explicit table header review

2026-12-07 | MVP | 開発対象: Web制作・アクセシビリティ担当、CMS編集者、表を多用する出版・行政サイトの制作者。

## 使い方
`index.html` をブラウザで開く。HTML断片（table 1個、100,000文字・100行×100列以内）を貼り付け、解析。データセルを選択し、意図した見出しをチェックして「確認済み」にする。実際の直接参照との不足・余分を表示し、修正候補の headers 値を提示する。確認済み結果と全セルの参照エラーはJSON保存できる。入力変更で旧結果を破棄する。外部ライブラリ・API・通信・登録・永続保存なし。秘密・個人情報は入力しないでください。

## 市場と選定理由
- 国内: [日本ウェブアクセシビリティ協会](https://www.jwac.or.jp/faq/assessment/) は miChecker と人手確認の併用を説明。[freee ガイドライン](https://a11y-guidelines.freee.co.jp/current/checks/checklist.html) でも表の認識を実機確認項目にしている。
- 海外: [W3C H43](https://www.w3.org/WAI/WCAG22/Techniques/html/H43) はIDの有効性だけでなく必要な見出しが全て関連付くかの確認を示す。[axe-core](https://dequeuniversity.com/rules/axe/4.10/td-headers-attr?lang=en) は同一表内参照を検査し、[tANDI](https://www.ssa.gov/accessibility/andi/help/modules.html) は関連セル可視化も提供する。
- 差別化仮説: 有効なIDでも意図した見出しが不足・過剰な場合がある。断片を貼り付けて手動の期待集合を確定し、未確認と確認済み差分を別集計してJSONで引き継ぐ、限定的なレビュー補助ツールとして提供。競合の同等機能の不存在・市場規模・支払意思は未証明。
- 重複確認: 会話の既存案、およびリポジトリの table header / rowspan / accessibility / 表 ヘッダー のコミット検索で直接重複は未発見。apps一覧はディレクトリ読み込み不可で、全既存ソースは未比較。

## 検証
`python test_browser.py` (Python Playwright + Chromium `/usr/bin/chromium`、追加有料サービス不要)。6固定参照ケース、3拒否構造、144生成格子、セル選択・期待集合確定・不足強調・JSONダウンロード、入力変更無効化、未信頼HTML非実行・外部HTTP要求0、390px横はみ出しなし、JS例外0を確認。環境ポリシーでfile URLが拒否されたため同一HTMLを set_content で検証。

## 限界
直接の headers/id のみ。scope、暗黙関連付け、間接参照、実際の読み上げ・CSS/ARIA・文書全体のID一意性・WCAG適合を判定しない。ブラウザのHTML補正後のDOMを対象とし、構文バリデータではない。行グループを越える結合・入れ子は拒否。セル文字表示は160 UTF-16コード単位まで。手動期待集合の意味的正しさは利用者判断。全件規模での性能、他ブラウザ、実運用は未検証。
