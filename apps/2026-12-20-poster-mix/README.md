# PosterMix — 分割印刷の費用設計 v1.0
2026-12-20 / index.html をブラウザで開く。外部ライブラリ・登録・API・通信・永続保存なし。

## 対象と市場
文化祭・同人イベント・小規模展示のポスターを普通紙で組み立てる人。日本ではセブン‐イレブンの普通紙カラー（メディア持込等）がA4 50円・A3 80円、ネットプリントは60円・100円。ポスターコピー機能もある。米国FedEx OfficeはLetter/Tabloidと大判印刷を提供し、料金は店舗による。これらは需要の間接証拠であり、利用意向・市場規模・支払意思は未検証。
- https://www.sej.co.jp/services/multicopy/print/
- https://www.sej.co.jp/services/multicopy/copy/
- https://www.office.fedex.com/copy-and-print-services
- 国内競合: https://utilab.jp/tools/poster-tile-printer/ 、https://luenastay.com/postrop/ （分割PDF作成）
- 海外競合: https://rasterbator.net/faq 、https://helpx.adobe.com/au/acrobat/desktop/print-documents/booklets-posters-banners/posters-banners.html （余白・重なり・分割印刷）

## 差別化・仕様
用紙単価と1枚ごとの手間を独立入力し、A4/A3またはLetter/Tabloidの縦横を行単位で混ぜ、印刷代最小・手間込み最小・単一用紙4方式を比較。行内は同一用紙/向き。動的計画法で被覆高さを状態とし、この制約内で最適（同点は枚数最小）。配置図、継ぎ目の長さ概算、重ね代込みの切り出し座標CSV、計画印刷。初期例600×850mm：混在最安550円8枚、単一最安640円8枚、手間込み最安560円7枚（手間込み665円）。既存分割ツールの独占的な機能差は未確認。

## テスト
`node test.cjs`: 独立した行列挙300ケース×6方式、被覆面積・非重複・切り出し制約、初期例、不正4件、最小/最大寸法2件合格。`python test_browser.py`（Playwright＋Chromium）: HTML直接挿入で初期例、方式選択、CSV実ダウンロード、入力変更時無効化、不正入力、リセット、米国用紙、390px横幅、JS例外・外部HTTPゼロ確認。専用ブランチ740件の名前と関連4件のREADMEを照合。PrintFitは倍率監査、SheetPatchは両面資料の差替えで用途が異なる。全ソース比較は未実施。

## 制約
1〜3000mm、整数mm、余白/重ね代各0〜40mm、料金は同じ通貨の整数。米国用紙は整数mmへの丸め。継ぎ目は図の担当面の境界長であり実テープ長ではない。任意の2次元混在配置の最適性、画像/PDFの加工・印刷データ生成、実寸印刷精度、プリンタの余白実測、店頭料金・大判業者の見積比較、他ブラウザ、実ユーザー・実印刷は未検証または対象外。実際の印刷前に寸法を確認すること。
