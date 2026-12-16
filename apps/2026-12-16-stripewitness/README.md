# StripeWitness / 柄合わせ監査
2026-12-16 · MVP · 単独HTML、通信・依存ライブラリ・登録不要。

## 対象・市場・仮説
洋裁愛好家、型紙制作者、小規模縫製教室。裁断前に複数の合印が同時に合わせられるか検査する。国内の CHECK&STRIPE は柄合わせの準備を解説し、ラ・スーラは顧客からの質問が多いと説明（2026-10-30）。海外の SewCalcs は追加用尺を推定、MPattern は実寸柄を表示して手動配置、PatternNest は参照点を持つ型紙配置を扱う。直接の競合も存在するため、差別化は用尺や配置でなく、固定条件を含む矛盾の証拠集合と最小位相移動を返す監査工程に置く。市場規模・支払意思・独自性の網羅確認は未検証。

- https://checkandstripe.com/sewinglesson/howto/n_howto_renoncule.html
- https://la-suila.jp/apps/note/archives/12193
- https://sewcalcs.uk/fabric-and-yardage/pattern-matching-calculator/
- https://www.mpattern.app/en/manual/marker/match-stripes-checks
- https://madegrain.com/patternnest/

## 使用法・モデル
index.html をブラウザで開く。周期 R（整数mm）、パーツの現在位相と固定フラグ、合印の符号付き距離を入力。条件 x_A+u ≡ x_B+v (mod R) をグラフで伝播し、矛盾時は閉路または固定条件を含む証拠集合を提示。成立時は自由成分ごとに全位相を比較し、円周上の最短移動量の絶対値の総和を最小化。同点は探索順の最初。40パーツ・120合印・周期2000まで。成立例は位相 0,4,16、総移動7mm。矛盾例は合印1mmの変更で不成立。JSON出力・印刷操作あり。

## テスト（実行済み）
`node test.cjs`: 小規模独立全探索500/500（成立169、不成立331）、矛盾証拠集合も独立全探索、固定例・異常入力6件・最大境界合格。`python test_browser.py`: Chromiumで成立/矛盾切替、JSONダウンロード、コメントによる制約解除、旧結果無効化、不正値、390px横溢れなし、JS例外/HTTP要求0。印刷実出力・実際の布での検証は未実施。ブラウザ試験はHTML直接ロード。

## 限界・重複確認
同一方向の一次元・均一周期・整数mm・点の一致を仮定。移動量は実際の裁断位置の移動や追加用尺ではない。布幅、重なり、方向反転、二次元チェック、曲線全体、伸縮、実裁断を保証しない。過去会話の制作物と比較し、GitHubの StripeWitness / stripe / plaid / 柄合わせ / seam phase コミット検索は各0件。ただし apps 一覧取得失敗のため全既存作品との重複確認は未完了。
