# FeedAnchor — ポッドキャストRSS移行監査
2026-11-30 / MVP v1.0

## ターゲット・選定理由
個人配信者、制作会社、移行支援担当者。国内では朝日新聞・オトナルが第6回利用実態調査を2026年3月に公表。Appleの日本語移行ガイドは旧・新フィードの比較とGUID維持を求める。海外のCastosも移行前のエピソード数・フィード検証を推奨。移行時の重複配信や欠落を防ぐ明確な課題があるが、需要規模・支払い意欲は未計測。

## 競合・差別化仮説
Podbase/Cast Feed Validatorはフィード検証、Apify Podcast Migration Checkerは旧新比較（公開ページに比較単位課金の記載）、Podcast Move ReceiptもGUID比較と移行記録を提供。比較自体は新規性ではない。FeedAnchorは日本語UI、端末内XML比較、候補根拠の明示と人手による一対一のGUID復元指示、重複・空ID時の指示禁止、依存なしを組み合わせる。競合優位性・市場での独自性は仮説。検索流入と制作会社への試用で検証したい。

## 起動・機能
index.htmlをブラウザで開く。サンプル入り。旧・新の公開用RSS 2.0 XMLを貼るかUTF-8ファイルを選択し比較。各2MB・300件まで。GUIDの完全一致、属性差（タイトル・公開日時・音声URL）、不在・新規、空・重複IDを区別。URL一致またはタイトル＋公開日時の文字列一致を候補として示す。人手で同じ回と確認した組のみ復元指示に追加し、監査JSONを保存。外部通信・永続保存・API課金なし。秘密URL・個人情報は入力しないこと。

## 検証結果
Chromium/Playwrightで固定16件・生成200件合格。サンプル、手動対応、重複対応拒否、JSON実ダウンロード、旧結果無効化、不正XML、2ファイル読み込み、HTML非実行、390px横溢れなし、HTTP要求・JS例外0件を確認。実行: python test_browser.py（Playwrightと/usr/bin/chromiumが必要）。環境のfile://制限によりHTMLをset_contentで読み込み。

## 限界
配信先やXMLは自動変更しない。候補は同一音声の証明ではない。RSSの全仕様、リダイレクト、音声、配信サービスの動作、実市場での成功は未検証。XML宣言の文字コードにかかわらずファイル入力はUTF-8限定。GUIDのない回をURL代替IDとは扱わない。既存321アプリのディレクトリ名とコミット検索（podcast/RSS/GUID）で直接の重複は見つからなかった。全ソースは未照合。

## 調査資料（2026-11-30確認）
- https://prtimes.jp/main/html/rd/p/000002123.000009214.html
- https://podcasters.apple.com/ja-jp/support/3965-how-to-change-hosting-providers
- https://support.castos.com/article/118-validate-your-rss-feed-before-migrating-your-podcast
- https://apify.com/agentworks-lab/podcast-migration-checker
- https://podcast-move-receipt.arelvia-studio.com/podcast-guid-migration-check
