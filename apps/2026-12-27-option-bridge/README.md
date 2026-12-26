# Option Bridge / SKU変換監査
2026-12-27 · MVP 1.0

## 対象・市場・差別化仮説
EC運営者、商品データ移行担当、小規模制作会社。色名・サイズ名を販売先用に統一すると、異なるSKUが同じ選択肢になることがある。国内の[ECマスターズ](https://www.ec-masters.club/p/rms-mandatory-check-guest)はSKU必須項目監査、[BACKYARD](https://backyard.site/product/item/)はモール別バリエーション調整を提供。海外の[Shopify](https://help.shopify.com/en/manual/products/variants/add-variants)は選択肢の組合せでバリエーションを定義し、[iazo Variant Integrity Auditor](https://apps.shopify.com/variant-integrity-auditor)は既存カタログの重複SKU・欠損を監査。本作は変更前のSKUと2軸の明示的対応表から変更後の衝突・価格相違・未対応を予測し、元SKUへの対応を保持する。店舗接続不要。需要の定性的な手掛かりであり、売上・市場規模・支払意思・競合全機能は未検証。

## 操作
index.htmlをブラウザで開く。見出しなしTSVで1商品分のSKU、色、サイズ、価格、在庫を入力（最大2,000行）。色とサイズの旧値→新値を別々に指定し監査。衝突組の元SKUを確認し、必要なら対応表を直して再計算。フィルター、全結果JSON保存、印刷が可能。サンプルは6 SKU、一意1、衝突2組4 SKU（価格相違1組）、未対応1。色の墨をInk、LをLargeへ対応させると全6 SKUが一意になる。

## モデルと制限
2軸・1商品・完全一致（前後空白除去）。元SKUと元の組合せの重複を拒否。未登録の対応値を自動補完しない。価格・在庫は同一単位の非負整数。衝突の解消や在庫加算を自動実行しない。実店舗の制約、Unicode正規化、多商品、3軸、CSV直接解析、意味的同義性は対象外。個人情報・秘密情報は入力しない。通信・永続保存・有料APIなし。

## テスト・重複監査
Node: サンプル、5不正入力、生成500ケースの独立ペア比較、2,000行境界に合格。Chromium/Playwright: HTML直接挿入、フィルター、JSON実ダウンロード、対応表修正、旧結果無効化、不正入力、初期化、390px横溢れなし、JS例外・HTTP要求ゼロ。実店舗、他ブラウザ、印刷、実需は未検証。専用ブランチの789項目名と関連README 7件を確認。VariantFenceはCDNキー、MatrixDriftはCI構成、RenameRelayはファイル改名順序。本作は商品オプション変換後のSKU衝突監査。全コード照合は未実施。
