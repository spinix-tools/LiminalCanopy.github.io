# ChainWindow — チェーン点検範囲 (2026-12-15)
対象：自転車愛好家、整備講習、専門店。index.html を開く。12.7 mmピッチのチェーンの複数区間測定を記録し、測定範囲の重複・未測定箇所を表示する。

## 市場・差別化仮説
- 国内：シマノのTL-CN42 https://bike.shimano.com/ja-JP/products/service-and-upgrade-parts/pdp.P-TL-CN42.html 、Y's Roadの2026-10-20整備記事 https://ysroad.co.jp/kawasaki/2026/10/20/192405 。
- 海外：Park Toolの測定法 https://www.parktool.com/en-int/blog/repair-help/when-to-replace-a-chain-on-a-bicycle 、BikeRadarの複数区間測定の説明 https://www.bikeradar.com/advice/workshop/how-to-know-when-its-time-to-replace-your-bicycle-chain 、2025-11-29公開の計測再現性研究 https://link.springer.com/article/10.1007/s12283-025-00532-5 。
- 直接競合：Chain wear calculator https://play.google.com/store/apps/details?id=net.rothkranz.chainwear （2026-08-03更新、表示100+ダウンロード）。単純な伸び率計算ではなく、環状の測定範囲を管理し、指定幅で全範囲を覆う追加測定回数を最小化する。競合の全機能・直接需要・支払意思は未検証。
- 重複確認：専用ブランチ692項目の名前、chain wear/チェーン伸び/ChainWindowのコミット検索（各0件）、GearFlowのREADMEを確認。全ソース比較は未実施。弦張力・三点試験の案は関連既存アプリがあり不採用。

## モデル・使い方
全2〜200ピッチ、測定最大200行。基準ピンから進行方向のピッチ番号を指定する。区間伸び率=100×(実測ピン中心間長/(12.7×幅)−1)。任意の未測定ピッチを覆う最初の追加区間を全候補列挙し、残りの環を直線化して最初の未測定ピッチから貪欲に覆う。全追加区間は同じ幅なので最少回数を得る。同点は列挙順。区間の伸び率は個別ピッチの摩耗値ではない。初期例は72/110測定済み、38未測定、追加2回（49,97）、参考線以上1区間。JSON保存可能。

## 検証・制限
`node test.cjs`：n=2〜8の全マスク・幅で独立BFSとの3584比較、固定6・異常6アサーション合格。`python test_browser.py`：ChromiumでHTML直接読み込み、初期値・JSON実ダウンロード・環状区間・旧結果無効化・入力エラー・リセット・390px幅、JS例外/外部HTTP要求0件を確認。テスト時のみPlaywrightと/usr/bin/chromiumが必要。
実機、測定器精度、測定荷重、接近可能性、異なるピッチ規格、他ブラウザ、実需は未検証。全範囲を覆っても局所異常の不存在は証明できない。使用継続・交換・安全性の判定ではない。メーカー指定の工具・基準と専門店の判断を優先する。登録・外部通信・個人情報収集・有料API・永続保存なし。
