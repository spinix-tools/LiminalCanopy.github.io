# ReturnCliff / 返品の境界
2026-12-20 · MVP · index.html をブラウザで開く。外部依存なし。

## 対象・選定理由・差別化仮説
通販で複数商品を購入し、自己都合の返品を検討する消費者、ECの問い合わせ担当者。国内では経産省の2024年BtoC-EC市場26.1兆円（2025-08-26公表）、サカゼン・adidasがクーポンや送料無料条件を失う際の返金調整を明示。海外ではNRFの2025年調査がオンライン売上の19.3%の返品を推計し、Smash Billiardsが送料の再請求条件を明示。市場規模は本アプリの需要を直接示さない。
国内競合のロジくるは既知の返金額・返送料・手数料から実質額を計算。海外のNext Gatesは選択商品の割引・返品・交換、RefundMathはShopifyの割引按分を扱う。ReturnCliffは定額クーポンと送料無料条件を残存注文で再判定し、必須・任意・保持を固定して全返品組合せを比較、手元に残す主観価値も反映する。支払意思・利用需要・競合全機能は未検証。

- https://www.meti.go.jp/press/2025/08/20250826005/20250826005.html
- https://www.sakazen.co.jp/page/guide_return/
- https://faq.adidas-group.jp/faq/show/2623?category_id=107&site_domain=adidas
- https://cdn.nrf.com/research/2025-retail-returns-landscape
- https://smashbilliards.com/policies/refund-policy
- https://logikuru.com/tools/return-shipping-cost-benefit
- https://nextgates.com/shopping-discount-return-calculator/
- https://apps.shopify.com/refundmath

## 操作・モデル
最大16点、税込整数の共通通貨単位。定額割引の最低金額と送料無料条件（割引前/後）、往路送料の再請求額、返送料、負の店舗精算の扱いを入力。元の商品支払額−残存商品支払額−往路送料を店舗精算とし、必要に応じ0で下限、自己負担返送料を引いた実質戻りから主観価値を差し引く。全65,536候補まで厳密列挙、上位20案を表示、全件CSV保存・印刷。サンプルでは#3のみ返品で実質700・価値差引400、#2+#3の返品で実質−500。実店舗の規則ではなく仮定の試算。按分・ポイント・税再計算・交換・複数発送・元の有料送料の返金・法的権利は対象外。個人情報不要、外部送信・永続保存・追加API・課金なし。

## 検証・重複確認
node test.cjs：固定例、独立再帰列挙500ケース、最大65,536候補、不正3ケース合格。python test_browser.py：Chromiumに同一HTMLを直接挿入し、初期結果、CSV実保存、入力変更、エラー、初期化、追加削除、並べ替え、390px幅、JS例外・HTTP通信0件を確認。file URL起動、実店舗精算、実印刷、他ブラウザは未検証。専用ブランチ734名称と関連README9件を確認。既存CouponBoundaryは購入時の割引設定QA、ParcelBandは発送サイズ境界。梱包案は既存類似のため棄却。全ソース比較は未実施。
