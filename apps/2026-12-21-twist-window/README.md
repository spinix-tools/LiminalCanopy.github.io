# TwistWindow — カード織りの撚り予報
2026-12-21 / MVP 1.0

## 対象・選定理由
カード織り愛好家・染織教室。国内では[市立伊丹ミュージアム](https://itami-im.jp/learning/1dayws-cardori/)が2026-01-12の講座を告知し、[ておりや](https://teoriya.net/event/workshop/)が2026年の複数講座を掲載。海外では[FoAM](https://foam.net/blog/2018/01/12/untangling-tablet-weave/)が未織部分の撚り蓄積を解説。需要の定性的な手掛かりであり、市場規模・利用者数・収益性は未測定。

## 競合・差別化仮説
[Tablet Weaving Draft Designer](https://jamespbarrett.github.io/tabletweave/)は撚りと反復の表示、[Turnwarp](https://apps.apple.com/jp/app/turnwarp/id6847170802)はカード別撚りと反復の均衡判定、[Twisted Threads](https://www.shelaghlewins.com/tablet_weaving/twt_patterns.php)は図案設計・作業支援。本作は指定反復回数・許容値に対する最初の超過段、超過なし完了周期、全カード共通の開始段の厳密比較に特化。既存競合の同等機能不存在は未証明。日本語の「カード織り ねじれ」等の検索流入を想定。既存765項目名と関連4 READMEを確認、全ソース比較は未実施。

## 操作・モデル
index.htmlをブラウザで開く。各カードのF/B/0列（24枚×60段まで）、反復1〜100回、許容絶対値0〜6000（90度単位）を指定。初期撚り0、カードの固定向き、全カード共通の循環シフトを仮定。全開始段を列挙し最大絶対値を最小化、同値は初超過が遅い方、さらに同値は早い開始段。カード別推移、順位表、JSON保存、印刷。サンプルは現行ピーク17・初超過15段→第4段開始で16・19段、超過なし完了1→2周期。開始段変更は模様の開始位置・カード姿勢に影響し得る。実物の撚り・張力・糸切れ・模様の同一性は保証しない。外部依存・通信・登録なし。

## 検証
- `node test.cjs`：400生成条件について明示的な回転列と接頭和で全候補を照合、固定・不正・最大規模10件合格。
- `python test_browser.py`：ChromiumでHTML挿入、選択・JSON保存・不正入力・リセット・均衡列・390px幅を検査、JS例外・外部HTTP各0件。file://直接起動は環境ポリシーで拒否。他ブラウザ・印刷・実際の織りは未検証。
