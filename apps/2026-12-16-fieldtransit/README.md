# FieldTransit / 実視界測定ラボ
2026-12-16 | 単体HTML。`index.html` をブラウザで開く。登録・外部通信・追加課金なし。

## 対象・市場・差別化仮説
天体観望愛好家、天文部、中古アイピースの比較をする人。国内ではビクセンの無料Eyepiece Book（2016-05-31発表）が天体の見え方と視野内移動を模擬し、CalculatorBoxは仕様から実視界を計算する。海外のastronomy.toolsも仕様比較、Countfolk（2026-10-31レビュー）は同一赤緯での3回の計時平均・ばらつきを計算する。本作は異なる赤緯・中心通過方法・秒誤差上限の混在を扱い、共通範囲と矛盾する記録対を明示する。中心不明の測定を直径の確定値として平均しない。既存機能の全調査・利用者数・支払意思は未検証。
- 国内: https://www.vixen.co.jp/post/160531a/ ; https://calculatorbox.org/ja/t/telescope-field-of-view-calculator/
- 海外: https://astronomy.tools/calculators/field_of_view/ ; https://countfolk.com/star-drift-field-of-view-calculator/ ; https://astrospeedrun.com/learn/o2/o2-5/
- 重複: 専用ブランチ723項目の名前を確認。STARPACKは観望用接眼レンズ集合の選定、DriftWitnessは音声同期、FrameFrontierはボウリング。全ソース比較は未実施。

## 操作・モデル
追尾停止、恒星の通過を計時または手入力（最大100行）。各行は赤緯度, 秒, 秒誤差上限, full/half/bound。球面角距離 D=2asin(cos(赤緯)*sin(pi*秒/86164.0905)) を度へ変換。fullは中心を通る端→端、halfは中心→端で角距離を2倍、boundは中心不明の端→端なので下限のみ。各記録の範囲の共通部分を求める。比較値は任意。JSON保存可。初期例は0.9944〜1.0027度、比較値1.05度は範囲外。矛盾は原因の確定ではない。

## テスト・限界
`node test.cjs`: 独立ベクトル角距離1000件、固定5シナリオ、異常入力11件、100行境界合格。`python test_browser.py`: Chromiumで初期例、矛盾、下限のみ、JSONダウンロード、旧結果無効化、異常入力、計時・追記・リセット、390px幅を確認。JS例外・HTTP要求0件。HTML直接ロードで試験。他ブラウザ・実観測は未検証。
円形視野・静止した望遠鏡・既知赤緯・中心通過の正確さを仮定。秒誤差上限は統計的信頼区間ではない。大気差・中心誤認・視野境界の曖昧さ・光学的非対称性は未補正。太陽は観測対象外。
