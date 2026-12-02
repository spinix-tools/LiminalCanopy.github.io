# EdgeTone — 板はぎ色合わせ
2026-12-02 / MVP / `index.html` をブラウザで開く。登録・外部通信・API・追加課金なし。

## 対象・市場・差別化仮説
家具工房、木工教室、DIYの天板製作。日本の家具工房KOMAは木目合わせの工程を紹介し、アクロージュファニチャーは2枚はぎの天板を販売。海外WOOD magazineの講座では色・木目の選択を扱う。既存のOak & Grain Designerは板のレイアウト・樹種・寸法・切断表、CutOptimは木目方向・連続性を扱う。EdgeToneは既に用意した同長の板について、接合辺の3点の色を手入力して順番と平面内180°回転を厳密最適化する。切断計画や模様設計ではなく接着前の色合わせに限定。需要・支払意思・競合の網羅性は未検証。
- 日本: https://www.youtube.com/watch?v=Yd-TYaes3JA / https://www.acroge-furniture.pro/products/collection/collection-board/2080.html
- 海外: https://www.youtube.com/watch?v=dK8daE-tZSM / https://oakandgrain.net/designer / https://cutoptim.com/docs/grain-direction / https://strip-planner.com/
- 重複確認: 既存378ディレクトリ名、関連6 README、4語のコミット検索。木取り日和は切断割付、JoinDeltaはデータ結合。全ソースの照合は未実施。

## 操作とモデル
2〜10枚。左・右辺それぞれ上中下のRGB色と180°回転許可を指定。入力順・回転なしと最適配置を比較し、接合ごとの色差、最大接合差（参考）、配置図、JSON・印刷を得る。回転は左右交換と上下逆順。部分集合・末尾板・回転の動的計画法でRGB各成分の絶対差の合計を最小化。板は各1回使用。最大接合差は最適化しない。実際の知覚色差、木目、寸法差、含水率、加工、強度は対象外。図は均一幅・色の模式表示。個人情報不要。サーバー・永続保存なし。

## 検証
`node test.cjs`: 独立全列挙240/240、固定5件、10枚上限合格。`python test_browser.py`: ChromiumのHTML直接読み込み（set_content）で追加・削除・回転制約・色編集・JSONダウンロード・リセット・390px表示を検証、JS例外と外部HTTP要求0件。初期サンプルの総色差1200→87（92.8%減）。実物での色評価とfile URL直接起動は未検証。
