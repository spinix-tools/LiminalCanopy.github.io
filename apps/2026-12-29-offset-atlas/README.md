# Offset Atlas — マイクロタイミング耳トレ

2026-12-29 / MVP v1.0. `index.html` を Web Audio 対応ブラウザで開く。外部依存なし。

## 対象・選定理由
DTM制作者、ドラマー、音楽教育者。演奏を採点するのではなく、基準拍に対する微小な前後のズレを聴き分ける。24問、80/120/160 BPM、低音・高音 × 早い・遅いの4条件を各6問。A/Bの片方だけをずらし、回答後に方向と量を開示。各条件で2連続正解なら難しく、誤答なら易しくする（5–110 ms）。記録のCSV保存が可能。

## 市場・差別化仮説（2026-12-29調査）
- 日本: なみぐる！リズムトレ https://www.namigroove.com/tools/rhythm/ （タップの前後ズレ測定）、Lalatone https://lalatone.com/ja/rhythm-trainer/ （リズム練習・聴音）。
- 海外: EarMentor https://www.earmentor.com/ （タイミング聴取課題）、Microtiming https://fourms.github.io/sensingsoundandmusic/apps/microtiming/ （楽器別のズレ編集・試聴）。
- 研究関連: https://doi.org/10.1121/10.0041147 （2025年の学会抄録、音域差とタイミング弁別）。本製品の妥当性を実証するものではない。
- 仮説: 4条件を独立した難易度で追跡し、演奏入力不要の短い比較練習に絞ることが差別化になる。競合の存在は需要の間接指標のみ。市場規模・継続率・収益性は未検証。

## テスト
`node test.cjs` : 353ケース合格（全216刺激条件、36階段法更新、100出題順、無効BPM1）。`python browser_test.py` : Chromium/Playwrightで390px幅、再生開始・停止・完了、回答ロック、CSVダウンロード、次問、リセット、外部HTTPなし・JS例外なしを確認。file://直接遷移は環境の管理制限により失敗したためHTML直接注入で検証。実聴、24問完走、他ブラウザ、実機遅延、訓練効果は未検証。

## 制約
純音合成、固定パターン、セッション内記録のみ。階段法の現在値は聴覚閾値ではない。保護楽曲・録音・マイク・登録・外部通信・追加有料APIなし。既知の過去案（Mono Delta, Cue Stitch, Pulse Locksmith, Stick Relay, Pedal Cartographer, Key Truce, Tail Ledger）と用途が異なるが、リポジトリ全件一覧取得失敗のため完全な重複監査は未了。
