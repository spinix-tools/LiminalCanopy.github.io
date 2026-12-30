# Root Atlas — マルチサンプル録音設計 / Sample root planner
2026-12-31 / MVP v1.0。`index.html` をブラウザで開く。外部依存・登録・通信なし。

## 対象・選定理由・差別化仮説
自作サンプラー音源の制作者、DTM・ゲーム音響担当。録音前に必要な音を選ぶ工程を支援する。国内向けの Ableton・Apple の資料と海外の Logic・Kontakt の資料には、マルチサンプルのゾーン割当や等間隔録音が存在する。候補音・録音数・最大移調幅・重点音の重みから、録音対象の部分集合とキーゾーンを同時に選ぶ計画機能を差別化仮説とした。需要の定性的な傍証であり、国内企業の競合網羅、売上・支払意思・独自性の実証は未実施。
- 日本: https://www.ableton.com/ja/live-manual/12/live-instrument-reference/ ; https://support.apple.com/ja-jp/guide/logicpro/lgced6eded3c/mac
- 海外: https://support.apple.com/guide/logicpro/auto-sampler-controls-lgced6eded3c/mac ; https://docs.native-instruments.com/ni-tech-manuals/kontakt-manual/en/classic-view
- 重複監査: apps 885項目名と関連README 3件。Layer Guard（ベロシティ層保持）、Velocity Bridge（鍵盤補正）、LayerPilot（CSS）とは対象が異なる。LoopGaugeとの重複を避けループ検査案を棄却。全コード比較なし。

## 操作・計算
MIDI音域0–127、録音可能な候補音、最大録音数、最大絶対移調幅、重点音の整数重みを入力。全音をカバーする連続区間ごとの最小費用を求め、区間数別の動的計画法で重み付き移調半音数の二乗和を最小化。最近傍割当（同距離は低音）を再計算し、ゾーン、RMS、最大移調幅、最低必要録音数、予算別曲線を表示。CSVとSFZ雛形を保存。SFZは自作・許諾済みWAVを root_060.wav 等の名前で用意する必要がある。デフォルトは最低3録音、4録音で51/60/63/69、RMS 1.658 st、最大4 st。これは移調量であって調律誤差や知覚音質ではない。

## 検証・限界
`node test.cjs`: 400生成条件を候補部分集合の全列挙と照合、固定9アサーション合格（全128鍵、制約不成立、同距離、CSV/SFZ等）。`python test_browser.py`: ChromiumでHTML直接注入、初期値、CSV/SFZ実ダウンロード、入力変更の無効化、制約不成立、異常入力、リセット、全候補、390px幅、JS例外・外部HTTPなしを確認。初回はボタンIDが form.reset を隠す不具合を検出し修正。実音源、SFZ対応プレイヤーでの読込、他ブラウザ、file:// 起動、音質・市場性は未検証。単一レイヤー・録音1音の費用一定・正の重み・全鍵カバーのみ。音声取得・保護楽曲使用・個人情報収集・追加課金なし。
