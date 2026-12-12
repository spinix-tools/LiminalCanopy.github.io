# RoseOffset — 風配図の境界感度検査
2026-12-12 / MVP / `index.html` をブラウザで開く。依存ライブラリ、アカウント、外部通信なし。

## 対象と市場仮説
環境・気象観測の実務者、学校・大学の教材作成者、個人の気象観測者。国内では東京管区気象台の風配図（1991–2020年統計）や環境省風況マップに風向頻度の用途がある。海外には Python windrose（区分・オフセット設定）、Iowa Environmental Mesonet（期間・階級設定）、LabCanvas（CSV・風配図生成）がある。一般的な描画機能ではなく、区分境界の感度検査を追加し、最頻区分の頻度の変動を容易に監査することが差別化仮説。市場規模・支払意思・競合全機能は未検証。
- https://www.jma-net.go.jp/tokyo/shosai/chiiki/fuuhai/index.htm
- https://www.env.go.jp/earth/ondanka/windmap/index.html
- https://python-windrose.github.io/windrose/usage-output.html
- https://github.com/python-windrose/windrose/blob/main/windrose/windrose.py
- https://www.mesonet.agron.iastate.edu/sites/dyn_windrose.phtml
- https://www.labcanvas.com/tools/wind-rose-generator

## 操作と仕様
2列CSV（風が来る方向、m/s）を貼り付け、4/8/16区分、静穏上限、中心回転を設定。北中心の基準図と同一尺度の回転図、最頻区分の比率の最小・最大、全走査を比較し、JSONを保存できる。静穏は閾値以下、全観測を分母とする。境界は下端包含・上端排除、360°=0°。同率首位は全表示。0.5°刻みで1区分幅未満のみ走査（連続角度の極値ではない）。最大5,000行。等重みの観測を仮定し、欠測補完・風速階級・観測誤差・安全判断は対象外。初期データは架空：35件中静穏2件、最頻件数13〜20（37.1〜57.1%）。

## テスト
`node test.cjs`：独立角度区間照合6,300ヒストグラム、異常入力14件、境界・360°・静穏のみ・最大5,000行の試験に合格。
`python test_browser.py`：PlaywrightとシステムChromiumを使用。HTML直接読み込み、操作、JSON実ダウンロード、入力変更時の無効化、区分変更、390pxの横溢れなし、JS例外・外部HTTP要求0件を確認。他ブラウザ・実観測データは未検証。スクリーンショットはローカル成果物。

## 重複確認
hourly-app-lab の既存629項目の名称と wind rose / windrose / wind direction / 風配図 のコミット検索を確認（該当なし）。全ソースの網羅比較ではない。
