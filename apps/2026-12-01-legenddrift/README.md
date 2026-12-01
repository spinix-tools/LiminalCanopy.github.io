# LegendDrift — 地図凡例の差分監査 / 2026-12-01

## 対象・選定理由
自治体統計、GIS、データジャーナリズム、BIの時系列可視化担当者。時点別の自動分類は相対順位を表すには便利だが、絶対値の変化と凡例の変化を混同しやすい。国内では階級分類の比較教材が公開され、海外のGIS・可視化製品も分類と凡例設定を提供する。需要の代理指標であり、有料需要・市場規模は未検証。
- 国内: https://visualizing.jp/classification-methods-explorable/ （2026-11-23、同一データの10方式比較）
- QGIS日本語: https://docs.qgis.org/3.44/ja/docs/training_manual/vector_classification/classification.html
- 海外: https://developers.arcgis.com/javascript/latest/visualization/best-practices/classed-vs-continuous/ （階級と連続色の比較）
- Datawrapper: https://www.datawrapper.de/docs/how-to-create-a-choropleth-map （段階色・範囲指定）
差別化仮説: 地図を作る代わりに、同一IDの2時点について独立境界と共通境界を比較し、旧新値×旧新境界の4状態から値・境界の寄与を平均分解する。既存の専用ブランチのディレクトリ名とコミット検索（choropleth/legend/classification）で直接の重複なし。全ソースの比較は未実施。

## 操作
index.html をブラウザで開く。ID・旧値・新値をタブ区切りで貼り付ける（見出しなし、最大1000行、架空・非個人データ推奨）。2〜7階級、分位（nearest rank）・等間隔・手動境界、共通境界（旧固定・結合）を選択。手動の結合境界は別入力。監査、フィルタ、JSON保存。端末内処理、登録・外部API・依存ライブラリ不要。
境界値は下側に含め、同値境界は許容する（空階級あり）。寄与は2適用順序の平均で、独立階級差と厳密に一致する。因果推定ではない。独立と共通の階級変化の符号差を報告する。地図描画、欠測、地域境界変更、統計的有意性、実データによる需要検証は対象外。境界表示は8有効桁、計算・JSONは元の数値精度。

## 検証
`node test.cjs`: 500乱数ケース・7966行の分類と行列・分解恒等式の照合、固定例、6不正ケース、1000行の上限入力が合格。`python test_browser.py` (Playwright + Chromium): サンプル、フィルタ、JSONダウンロード、入力変更時の無効化、不正入力、手動境界、HTML非実行、390px幅、JS例外・外部HTTP要求0件を確認。架空6地域の例: 独立分類では全地域の階級不変、旧境界固定では2地域上昇、境界寄与あり3地域。
