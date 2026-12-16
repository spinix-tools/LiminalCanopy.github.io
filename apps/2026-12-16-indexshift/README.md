# IndexShift — 改版索引の移行 / Index remapping

2026-12-16 | 対象: 書籍・マニュアル・同人誌の編集者、索引担当者。旧ページがまとまりとして保存・移動される改版で、既存索引の再入力を減らす。

## 需要・競合（2026-12-16確認）
- 日本: [東海共同印刷](https://www.tkp.co.jp/service/edit/index_up) は本文校了後の索引作業の時間制約を説明。[WZ Editor](https://www.wzsoft.jp/wzmac/help/page4.html) は索引ページの自動更新を提供。
- 海外: [Publication Intelligence](https://publicationintelligence.com/) は索引の検査・修復、[Book Index Workbench](https://www.pagemage.tech/software-book-index-workbench.html) は範囲・相互参照検査（表示価格29 USD）。
- 差別化仮説: 原稿へのマーカー埋め込みや索引の新規生成ではなく、旧版→新版の明示的なページ対応に基づく既存索引の移行・未対応参照の監査。検索流入を狙う。利用者数・支払意思・競合の全機能は未検証。

## 操作
index.html を開く。旧版総ページ数、新版順の旧ページ範囲（新規ページは +2 等）、旧索引（見出しとページ範囲をタブで区切る）を入力。計算すると新しい参照・未対応の旧参照・ページ対応表が表示される。JSONは個々の対応、TXTは警告付き移行案。外部依存・送信・保存機能なし（明示的なファイル出力のみ）。

## 検証
`node test.cjs`: 500件の独立ページ対応比較、異常入力12件、初期例、10000ページ境界に合格。`python test_browser.py`: ChromiumでHTML直接ロード、JSON/TXTダウンロード、重複拒否、旧結果無効化、文字列の非実行、390px幅を確認。JS例外・HTTP要求0件。Python Playwrightと/usr/bin/chromiumが必要。

## 限界
旧・新各10000ページ、索引1000行、展開参照200000件。旧ページは1回まで。完全表記の正整数ページのみ。ページ内容が保持される仮定で、分割・統合・ページ内改稿、ローマ数字、略記、相互参照、PDF自動照合は非対応。省略されたページは未対応とし、内容が消失したとは断定しない。過去の会話内の作品とは別用途。GitHubの索引・repagination・IndexShift・index locator・page mappingのコミット検索は0件、apps一覧取得失敗のため網羅的重複検査は未完了。
