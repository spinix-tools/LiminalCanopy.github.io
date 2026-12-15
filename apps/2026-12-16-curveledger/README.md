# CurveLedger / 鉄道模型カーブ余裕表
2026-12-16 · MVP v1.0 · index.html をブラウザで開く。外部依存、登録、通信、永続保存なし。

## 対象・市場・差別化仮説
N/HO等の模型愛好家、運転会・展示レイアウト設計者。国内JAMは2026年8月21–23日に3万人超の来場を公表。トミーテックも曲線ホームと車両の干渉に注意を促す。海外NMRAは2026年8月1–2日のNational Train Showを案内。競合は既に存在するため、単車の張り出し計算ではなく、複数区間×車両群の余裕表、内外で異なる制約車、障害物の必要移動量、候補半径の一括比較に特化する。市場規模・支払意思・独自性の網羅確認は未検証。
- 国内: https://kokusaitetsudoumokei-convention.jp/ ; https://www.tomytec.co.jp/diocolle/lineup/tatemono/tatemono_36.html
- 海外: https://www.nmra.org/events/2026-national-train-show
- 競合: https://www.nmra.com/sites/default/files/standards/sandrp/General/TP/curved_track_center_and_obstacle_clearance_assistant_jul_2017.html (曲線間隔・障害物); https://railforgelab.com/lab (模型計算); https://apps.apple.com/us/app/railsweep-curve-clearance/id6837742541 (車両・障害物・半径比較); https://tools.jforf.pro/en/tools/model-train-curve-overhang/ (複数車両の張り出し)。差別化は仮説。
- 重複: 専用ブランチ715項目の名称とRailNest、RingRoster、PinLoopのREADMEを確認。RailNestは留置線割当で別用途。全ソースは未比較。

## 操作・モデル
車両30、区間20、候補半径40まで。車両行は名称,前端距離,後端距離,台車中心間距離,車幅,メーカー最小半径(不明0)。区間行は名称,現半径,内側障害物距離,外側障害物距離。全て模型実寸mm。前後端距離は台車中心間中点から。片側追加余裕も指定する。剛体長方形と円弧を仮定し、台車半間隔p、半幅h、中点距離d=sqrt(R^2-p^2)とすると内側必要距離はR-d+h、外側はhypot(d+h,max(前端,後端))-R。余裕を加えて障害物距離と比較。幾何範囲外とメーカー最小半径未満は別扱い。候補全件を比較し成立する最小候補を表示。半径変更後も障害物距離が同じという仮定。初期例は現条件1/3区間成立、最小候補315/381/249mm。JSON出力。実際の車両走行、連結器、首振り、カント、緩和曲線、高さ、施工可能性は保証しない。メーカー仕様と試走を優先。実鉄道用途不可。

## テスト
node test.cjs: 500件の独立した境界座標比較、固定例、異常入力、最大24,000候補×車両判定に合格。初回は広い曲線の期待値216mmが誤りで249mmに訂正。python test_browser.py: Chromiumで初期表示、JSON実ダウンロード、旧結果無効化、異常入力、リセット、HTML文字列の非実行、390px幅を確認。JS例外・外部HTTP要求0件。file://は管理環境で拒否されたため同じHTMLを直接ロード。実機・他ブラウザ・利用者評価は未検証。
