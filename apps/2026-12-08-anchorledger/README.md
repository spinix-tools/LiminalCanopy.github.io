# AnchorLedger — 静的サイト改修前後のリンク監査
2026-12-08 / v1.0 / 依存ライブラリなし

## 対象と選定理由
小規模Web制作、GitHub Pages、技術文書・個人サイトの管理者。HTMLの改修でページ自体は開くのに古いアンカーだけ失われる問題を、公開前に検出する。日本・海外ともに既存のリンク検査製品があり、需要の間接証拠とした（市場規模・実利用・支払意思は未検証）。

- 国内: [Okada NoteBook HTMLリンク診断](https://s-okada.org/tools/html-link-check) は貼付HTML内のアンカーなどを検査する。[SiteLinkChecker](https://sirius2-web.com/freesoft/site-link-checker/) はサイト巡回型のリンク・アンカー検査を提供。
- 海外: [lychee](https://github.com/lycheeverse/lychee) はオフライン・フラグメント検査対応のCLI。[Hobix](https://hobix.com/learn/check-internal-links) は静的サイトのローカル検査手順を提供。
- 差別化仮説: 二つのローカルフォルダを選ぶだけで、従来からの問題・正常から問題になったリンク・新規リンクの問題・解消・削除・未検査の変化を分離。CI不要、未公開のHTMLを送信しない。競合全機能との優位性は未証明。
- 重複確認: hourly-app-lab/apps の521項目の名前と、anchor / broken link / fragment link / アンカー / link checker のコミット検索で直接の重複なし。全ソース比較ではない。

## 操作
index.htmlをブラウザで開く。サンプルでは正常→問題1組、新規リンクの問題1組、改修後の問題3組。改修前と改修後のサイトルートフォルダを選択（前は省略可）、公開パスを設定し、比較。JSONで直接入力も可能（相対パスをキー、HTML文字列または非HTMLはnull）。結果フィルタ・JSON保存。集計はリンク元パスと生hrefの組単位、重複出現回数も記録。

## 検証と制限
`python test_browser.py`（Python Playwright + Chromium、/usr/bin/chromium）。実ブラウザで初期例、フィルタ、JSONダウンロード、URL解決16例、重複件数、悪意あるHTMLの非実行、入力エラー、単独検査、実フォルダ読込、差分5分類、390px横溢れなしを確認。ページ例外・HTTP要求0件。file URLは環境ポリシーで拒否されたため同じHTMLを直接読み込み。別ブラウザは未検証。

静的a/area hrefのみ、UTF-8、各500ファイル・HTML5MB（貼付は500万文字）・2万リンク。index.html型の公開規則を仮定。絶対URL・base href・テキスト断片・非HTML内アンカーは未検査。サーバーのリダイレクト、動的DOM、CSS/JS/画像のsrc、ファイルの改名追跡は対象外。欠落は入力範囲内の判定。重複アンカーは警告であり404ではない。比較結果はメモリ内のみ、ユーザーが選択したJSON出力を除き保存・送信なし。外部API、課金、個人情報収集なし。
