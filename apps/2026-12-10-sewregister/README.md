# SewRegister — 再製本の綴じ穴照合 (2026-12-10)

## 対象・市場・差別化
手製本工房、修理担当者、製本教室。国内では神奈川県立歴史博物館の和綴じ体験が穴あけテンプレートを提供し、東京都立図書館の資料保全室も修理・製本の道具を紹介。海外では米国議会図書館が既存穴を使った補強事例を公開し、iBookBindingStore は穴あけ治具を販売（Mini Signature Punching Tool は93レビュー、£15〜と表示）。定性的な需要の証拠で、利用者数・支払意思は未測定。
- 国内: https://ch.kanagawa-museum.jp/ouchi/watoji / https://www.library.metro.tokyo.lg.jp/guide/about_us/collection_conservation/conservation/tools/index.html
- 海外: https://wwws.loc.gov/preservation/conservators/diderot/treatment.html / https://store.ibookbinding.com/collections/tools-for-sewing-books
- 競合: Kettle Stitch https://apps.apple.com/jp/app/kettle-stitch/id6827533069 （製本計画・穴位置） / Kettlestitch https://apps.apple.com/jp/app/kettlestitch/id6835830844 （折丁・穴あけ計画）。
- 仮説: 新規の穴配置ではなく、既存の実測穴と基準穴を一対一で対応付け、未対応穴と近接注意箇所を可視化する独立検算。競合の全機能・独自性は未検証。

## 操作・モデル
index.html を開く。基準位置、背の長さ、照合許容差、警戒距離、折丁別の旧穴を入力。F は天から、R は地から。整数0.1mmで最大30折丁、各30穴、背1〜1000mm。順序を保つ一対一対応数を最大化、同数なら絶対位置差の総和を最小化するDP。同点は決定的な一例のみ。未対応基準穴と任意の旧穴との距離が警戒距離未満なら注意表示。JSON・印刷、通信・登録・永続保存なし。JSONの位置単位は0.1mm。初期例は16基準枠のうち14対応、未対応基準2、未対応旧穴1、近接注意1。

## テスト・限界
node test.cjs: 独立した順序付き対応全列挙500件、固定例、7異常入力、30×30境界に合格。python test_browser.py: Chromium HTML直接読込、JSON実保存、入力変更時の結果無効化、逆向き、空行・不正入力、初期化、390px幅、JS例外・HTTP(S)要求なしを確認。実物・印刷実行・file URL起動・他ブラウザ未検証。全折丁の背長を共通とする。紙の損傷・強度・縫い方・測定誤差は扱わず、新規穴の安全性を保証しない。貴重資料の処置は専門家に相談。
重複調査: 専用ブランチapps直下581項目の名称、関連5語のコミット検索、関連8作品READMEと会話履歴を確認。全ソース比較は未実施。
