# TasteRepair — 試飲順の修復 (2026-12-03)

## 対象と選定理由
小規模食品開発、コーヒー・茶の試飲会、官能評価の授業。途中欠席や順序の偏りが発生しても、実施済みの順序を変えず残りを計画したい利用者向け。国内外に官能評価の実務と専用製品が存在するが、需要規模・支払意思は未調査。

- 国内: 広島県「食品の官能評価」 https://www.pref.hiroshima.lg.jp/soshiki/26/foodfaq1-7.html
- 国内: トライフィールズ「官能評価データの前処理」 https://www.trifields.jp/things-to-keep-in-mind-when-preprocessing-sensory-evaluation-data-11326
- 海外: AreaCacao (Williams 方格など) https://docs.areacacao.com/en/docs/sensory-analysis/evaluations/presentation-order
- 海外: Compusense (進行中の動的設計も提供) https://compusense.com/platform/study-design-data-collection

差別化仮説: 実施済みの任意の順序を直接入力し、残り順を修復する単機能・無料・オフラインの軽量ツール。既存製品に類似機能があり、独占性は主張しない。

## 使用方法
index.html をブラウザで開く。2〜6試料、最終1〜80回、実施済み順（1行1回）、隣接重み0〜10、コード用シードを指定。計算後、追加順のコードのみのCSV、全計画の監査JSON、位置・隣接の回数表を出力できる。個人名や評価結果は不要。コード対応表は運営者専用。

## アルゴリズム
位置と有向隣接の各セルの理想回数は最終回数/試料数。各偏差の二乗和（隣接のみ重み付き）を評価。残りを Williams 順序で埋める基準案と、全順列から貪欲選択する案をそれぞれ最大12周の座標降下で改善し、良い方を採用。大域最適性は保証しない。既存順は固定。基準案より評価値が悪化しない。

## テスト
- `node test.cjs`: Williams 完全ブロック5種、乱数120件の不変条件・独立集計、異常入力5件、サンプル・最大80回に合格。
- `python test_browser.py`: Python Playwright と /usr/bin/chromium。実HTML読み込み、CSV/JSON実ダウンロード、エラー・再計算・残り0回、390px幅、外部HTTP要求とJS例外0件。file URLは環境管理制限で拒否され、set_contentで代替。
- サンプル（ABCDを3回実施済み、最終8回、重み1）: 偏差60→14。実際の官能評価バイアス低減率ではない。

## 制限
全員が全試料を一度ずつ評価する設計のみ。部分ブロック、制約付き順序、統計検定、試食実験、実際の印刷、英語UIは未検証または未実装。コードは決定的で暗号学的匿名化ではない。アレルギー等の安全管理は対象外。外部通信・永続保存・有料APIなし。
重複調査: 専用ブランチ405ディレクトリ名、sensory/tasting/官能評価/Williams のコミット検索。直接重複を発見せず。全ソースの精査は未実施。
