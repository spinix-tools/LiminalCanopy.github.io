# NoteReturn — 脚注往復監査 (2026-12-04)

## 使い方
index.html を現行ブラウザで開く。架空サンプルが自動表示される。EPUBを展開してフォルダを選ぶか、同階層のUTF-8 XHTMLファイルを複数選ぶ。要確認の行だけを表示し、戻り先候補を原稿へ手動反映する。JSONはファイル名・ID・hrefを含むので共有前に確認する。登録・外部依存・送信・永続ストレージなし。

## 市場・仮説
対象：電子書籍の個人出版者、編集者、EPUB制作・アクセシビリティ担当者。日本のKDPは脚注の双方向リンクを案内し、DAISYの日本語・英語資料も戻りリンクを推奨する。既存のEPUBCheck（規格検証）、Ace（アクセシビリティ検査）、ToolPipo（構造・参照検査）と補完関係を狙う。共有注のリンクが全参照位置に戻れるかを参照ごとに判定し、相対href候補を出す点が差別化仮説。利用需要・支払意思・競合の全機能は未検証。2026-12-04調査。
- https://kdp.amazon.co.jp/ja_JP/help/topic/GQ6JQ7FM6C72HE4X
- https://kb.daisy.org/publishing/ja/html/notes.html
- https://kb.daisy.org/publishing/docs/html/notes.html
- https://www.w3.org/publishing/epubcheck/
- https://daisy.org/activities/software/ace/
- https://toolpipo.com/tools/epub-structure-link-integrity-checker/

## テスト
`python test_browser.py`（Playwright、/usr/bin/chromium）。架空サンプル：完全往復1/3、戻りなし1、注先IDなし1、未到達注1。10境界ケース、100参照の共有注（50完全往復・50戻り先候補）、実フォルダ読込、JSONダウンロード、無効UTF-8拒否、表示フィルタ、サンプル復帰、390px幅、JS例外・外部HTTP要求0件を確認。file URLは環境制限で起動不可のため同一HTMLをset_contentで検証。

## 制限
EPUB直接解凍・非XML HTML・DTD・base指定・注内部の注参照・暗黙の注・EPUB CFI・読書システムの自動復帰は対象外。注を示すroleまたはepub:typeと一意IDに基づく静的判定。明示参照のない注や未入力文書は違反と断定しない。最大200文書・20MiBの入力制限（最大負荷性能未検証）。実機・他ブラウザ・実書籍・規格適合は未検証。原稿の自動書換えなし。既存案は会話履歴とepub/footnote/reading orderのコミット検索で照合（該当0件、専用ブランチ全作品の網羅比較は不可）。
