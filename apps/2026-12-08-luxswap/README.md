# LuxSwap — 展示ケース配分 / Exhibition case assignment
2026-12-08 | MVP v1.0

## 対象と選定理由
小規模美術館・博物館、大学資料館、アーカイブの展示担当者。東京国立博物館は照度・展示期間の制限を実践し、Panasonicも照明設計上の保存と視認性の両立を解説する。海外では単体の露光計算・記録ツールが存在する。複数作品とケースの競合解消に特化した補完ツールを仮説とした。市場規模、販売実績、支払意思は未調査。

- 国内: https://www.tnm.jp/modules/r_free_page/index.php?id=132&lang=ja
- 国内: https://www2.panasonic.biz/jp/lighting/plam/manual/plan/museum/
- 海外: https://national-gallery.github.io/Lux-Allowance-Calculator/about.html （期間の積算照度）
- 海外: https://play.google.com/store/apps/details?id=com.hammercreative.exhibitlight （個別記録と展示日程、調査時$5.99）
- 海外: https://app.pch.gc.ca/application/cdl-ldc/description-about.app?lang=en （退色予測）

## 使い方と差別化
index.htmlをブラウザで開く。各作品の残予算、最大・最低照度、各ケースの開館・閉館照度と時間をカンマ区切りで入力。最大12件ずつ、整数。積算照度は開館lux×時間＋閉館lux×時間。単独の適合表、最大展示数を達成する割当、その中で最小総露光量、先着順との差、Hall条件の不足集合、JSON保存を提供する。初期例: 最適3/3、先着2/3、総17000 lx·h。競合例: 最適2/3、2作品の適合ケースが1個。

## テスト（実行済）
`node test.cjs` : 600ケースの独立全列挙比較（個数・総露光・経路・不足数）、固定例、不正入力7例、12×12境界合格。`python test_browser.py` : ChromiumでHTML直接読込、初期例、競合例、JSON実ダウンロード、入力変更で旧結果無効化、不正入力、HTML文字列の非実行、390px横溢れなし、JS例外・HTTP要求0件。file://は管理制限で拒否され、set_contentに切替。ブラウザテストにはPlaywrightと/usr/bin/chromiumが必要。

## 制限と重複防止
同一の固定期間、1作品1ケース、全作品同優先、開館時間が正の組合せのみ。予算は担当専門家が承認・入力する値で、初期値は架空。非展示時の露光は事前控除。材質、UV、分光特性、温湿度、実物測定、規格適合、実館での有用性、他ブラウザは未検証。全入力は端末内のみ。GitHubコミット検索8語（lux, exposure budget, 照度, museum, LuxSwap, exhibition, lux-hour, 展示ケース）は該当なし。apps一覧はディレクトリ取得制限のため未確認。既存全ソース比較は未実施。
