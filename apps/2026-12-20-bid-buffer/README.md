# BidBuffer / 入札予算の防波堤
2026-12-20 · MVP v1.0。index.htmlをブラウザで開く。依存ライブラリ・登録・API・外部送信・永続保存なし。

## 対象・選定理由・差別化仮説
国内外の美術品・古物・コレクター品を複数入札する個人。SBIの2026年7月10〜11日開催の競売は約6.57億円、落札率86.9%。毎日オークションは落札額に16.5%を加算し送料は別。Art Basel/UBSの2026年報告では2025年世界公開アート競売額207億ドル（前年比9%増）、ただし5万ドル未満の売上は2%減。市場の存在はアプリの需要を直接証明しない。
国内競合のBidMachine・オークファンは自動入札・複数案件管理、海外のCalculator Academy・Bid Smartは総費用と上限の逆算を提供する。AuctionIQも上限計算と案件管理を提供。差別化は複数の入札中上限と落札済額を一つの円予算に拘束し、全落札・円安の同時シナリオで残予算と次の1件の入札上限を再計算する点。手数料2段階・税対象・固定費も個別設定。支払意思・競合の全機能・独占的新規性は未検証。既存735ディレクトリ名と関連8 READMEを確認した範囲では直接重複なし（全ソース未照合）。

参考（2026-12-20閲覧）：
- https://www.sbiartauction.co.jp/en/news/article/221
- https://www.my-auction.co.jp/buy/successful_bid.html
- https://theartmarket.artbasel.com/the-art-market-2026/auctions
- https://www.christies.com/help/buying-guide-important-information/financial-information
- https://lafl.jp/bidmachine/
- https://help.aucfan.com/hc/ja/articles/56942687508249
- https://calculator.academy/auction-cost-calculator/
- https://apps.apple.com/jp/app/auction-calculator-bid-smart/id6743553371
- https://auctioniq.live/

## 操作・仕様
最大20ロット。候補／入札中／落札済／不落札を指定。入札中の上限と落札済の額だけを拘束し、候補も全部落札したケースを別表示。円安率は外貨のみ一律適用。税はなし・手数料のみ・落札額＋手数料から選択。固定費は円。費用は円単位で切り上げ、二分探索で指定刻みの上限を求める。JSON出力あり（再読込なし）。候補上限は各1件だけの試算で同時使用不可。落札済でも外貨未決済と仮定するため、決済済は円の確定額に置き換えること。入力は手動、実際の関税・税・価格刻み・決済額・落札ルールは未検証。浮動小数点の境界では1円程度保守的な差が出る場合がある。サンプルの率・為替は例示で、公式レートの自動取得なし。

## テスト
`node test.cjs`：JS構文、固定17アサーション、独立BigInt総当たりとの500ケース比較すべてPASS。ChromiumでHTML直接挿入、状態変更・予算超過・空欄・追加削除・リセット・JSON実ダウンロード・390px横幅・JSエラー0・外部HTTP要求0を確認。file://起動は環境管理ポリシーで拒否され未確認。他ブラウザ・実機・実取引・需要は未検証。
