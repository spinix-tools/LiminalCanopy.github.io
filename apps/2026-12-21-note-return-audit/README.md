# NoteReturn Audit — EPUB脚注の往復点検 v1.0
2026-12-21 / 静的HTML、外部依存・登録・追加課金なし。index.htmlをブラウザで開く。

## 対象・選定理由
個人出版者、電子書籍編集者、学術・技術書の制作担当者。脚注を複数の本文位置から参照する場合、行き先が実在しても戻り先が全参照をカバーするとは限らない。国内のでんでんコンバーターは脚注付きEPUB生成を提供し、公式サイトには87万件超のファイル変換が表示されている（利用者数・脚注需要そのものではない）。海外DAISYは複数参照と戻りリンクの混乱を具体的に指摘する。

## 差別化仮説・資料（2026-12-21確認）
EPUBCheckは仕様適合・内部参照整合性、Aceはアクセシビリティ検査、でんでんコンバーターは生成を担う。本作は本文参照単位の直接往復と、明示戻りリンクの不一致を可視化する補助ツール。戻りリンクの不足は必ずしも規格違反ではない。検索語「EPUB 脚注 戻る」「EPUB footnote backlink checker」を想定。市場規模・支払意思・競合の全機能は未検証。
- https://conv.denshochan.com/ （変換件数）
- https://conv.denshochan.com/about （脚注生成）
- https://www.w3.org/publishing/epubcheck/ （公式検査）
- https://daisy.org/activities/software/ace/ （アクセシビリティ検査）
- https://kb.daisy.org/publishing/docs/html/notes.html （戻りリンクの推奨）
- https://kb.daisy.org/publishing/docs/html/reflinks.html （複数参照の課題）

## 操作・制約
展開済みEPUBのXHTMLを `@@ Text/ch1.xhtml` のような相対パス見出しで区切って入力。同階層ファイルは選択追加可能（異なる階層は手動でパス指定）。50ファイル・200万文字まで。EPUB名前空間のtypeまたはDPUB-ARIA roleで明示された脚注/後注とa参照を検査。参照a自身の一意なidを必要とする。相対パス・UTF-8 percent encoding・同一ファイル内参照に対応。未入力先、ID欠落/重複、脚注種別不足、直接戻り不足、対応しない明示戻り、参照なしを区別。診断JSON・印刷。本文のHTMLは描画せず外部通信・永続保存なし。秘密・個人情報は入力不要。
EPUB ZIP直接読込、DTD/ENTITY、base/xml:base、通常HTML、xml:id、非XHTML名前空間のID、リンク先の意味・端末の戻る機能、通常リンク全般は対象外。未入力範囲の孤立は断定しない。入力マークアップを変更しない。全件合格はEPUB適合性を保証しない。

## テスト・重複確認
`python test_browser.py`（Playwright、Chromium /usr/bin/chromium）: 固定18、異常7、乱数200ケース全合格。フィルタ、JSONダウンロード、ファイル追加、旧結果無効化、クリア、入力内スクリプト非実行、390px幅、外部HTTP・JS例外0件。file://起動は実行環境でブロックされたためHTML挿入で試験。実EPUB、他ブラウザ、実印刷、上限負荷は未検証。
既存754ディレクトリ名と関連4件（ChapterRelay, IndexWitness, IndexShift, CueRefs）およびISBN ReconcileのREADME冒頭を確認。索引や時間コードではなくXHTML脚注往復を対象に選定。全既存ソースの網羅比較は未実施。
