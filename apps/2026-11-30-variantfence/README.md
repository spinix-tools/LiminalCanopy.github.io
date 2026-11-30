# VariantFence / キャッシュキー監査 v1.0

## 対象・選定理由（2026-11-30）
CDN設定を変更するWeb制作会社、SRE、公開多言語サイトのQA担当。日本語の[AWS CloudFrontガイド](https://docs.aws.amazon.com/ja_jp/AmazonCloudFront/latest/DeveloperGuide/understanding-the-cache-key.html)と[MDN Vary](https://developer.mozilla.org/ja/docs/Web/HTTP/Reference/Headers/Vary)はキー構成と配信内容の関係を説明。海外の[Cloudflare](https://developers.cloudflare.com/cache/how-to/cache-keys/)はキー統合・分割の設定を提供し、[MaxoPerf](https://www.maxoperf.com/docs/academy/cdn-testing/cache-key-and-vary-testing/)もテストの必要性を解説。需要の間接証拠であり、検索数・市場規模・支払意思は未検証。

## 競合・差別化仮説
[HTTP Caching Test](https://httpcaching.com/)はURLのヘッダー検査、[SokuTools](https://sokutools.com/en/tools/cache-diagnostic/)は貼り付けたヘッダーの診断を提供。本作は実通信を行わず、期待する公開コンテンツの分類とキー構成を比較し、全属性部分集合から混在を最少化する構成を探索する。混在ペア数、キー数、属性数、現行との変更数、マスク順で順位付け。競合全機能の独自性は未確認。専用ブランチのapps一覧、関連コミット検索3語、類似5 README、直近の成果物を確認し明確な重複なし。全ソースの網羅確認ではない。

## 操作・モデル
index.htmlを開く。架空の公開コンテンツを表すJSONを入力し、読み込み後に現行・変更案の属性を選択、比較・全探索を実行。推奨の適用、グループ確認、全候補JSON保存が可能。最大8属性・300ケース・256候補。resourceは同一ホスト・GET内の識別子として常にキーに含める。属性値は完全一致、nullと空文字を区別。混在ペアは同じキーで異なるvariantを持つケースの非順序ペア数。余分な分割は全キー内の異なるvariant数の合計から、resource×variantの種類数を引いた値。サンプルでは現行2キー・混在8ペア、変更案8キー・混在0・余分な分割4、推奨4キー・混在0・余分な分割0。

## 検証
`node test.cjs`: 固定10アサーション、生成300ケースの独立ペア列挙との2,892部分集合照合、最良順位の照合、最大300ケース×256候補に合格。`python test_browser.py`: Playwrightと/usr/bin/chromiumでサンプル、推奨適用、JSON実ダウンロード、旧結果無効化、不正JSON、解消不能例、HTML非実行、390px表示を確認。JS例外・HTTP(S)要求0。ブラウザは同一HTMLのインライン読み込みで検証。

## 制限
有限の入力例に限定した静的モデル。実CDNのキー正規化・Vary・TTL・キャッシュ可否・時系列・ヒット率・実セキュリティは判定しない。キー数の減少はコスト削減率ではない。全候補に混在が残る場合は適用不可。秘密情報・個人情報・実Cookie・認証情報は入力しない。外部API、ネットワーク、永続保存、追加課金なし。
