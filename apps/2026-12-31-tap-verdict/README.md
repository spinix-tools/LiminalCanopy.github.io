# Tap Verdict — リズム採点の曖昧性
2026-12-31 / MVP 1.0. `index.html` をブラウザで開く。登録・外部ライブラリ・通信なし。

## 対象・選定理由・差別化仮説
リズム学習者、ドラム奏者、音楽講師。密な音型で欠落・余分・早い/遅いの判定が対応付けに依存する問題を扱う。国内の[なみぐる！](https://www.namigroove.com/tools/rhythm/)と[Rhythm Academia](https://sinqwell.net/rhythm-academia/)、海外の[Rhythm Tap](https://play.google.com/store/apps/details?id=com.simonj.rhythmtrainer)と[Rhythm Reading Trainer](https://play.google.com/store/apps/details?id=com.felicemarra.rhythmreader)はタップ採点を提供。Rhythm Tapは順序を保った一対一対応を明示。差別化は同一最大対応数で、総絶対誤差が最良値+許容差以内の全解から、各発音・タップの対応候補と欠落/余分の可能性を示すこと。需要規模・収益性・競合全機能は未検証。

## 操作・モデル
目標・タップ時刻（整数ms、各120件）、対応窓、総誤差余裕、手動遅延補正を指定。順序保存・一対一の対応を動的計画法で最大化し、次に絶対誤差合計を最小化。前向き/後ろ向き最短距離で各辺の許容解への参加可否を判定する。候補を個別に選んでも同時に成立するとは限らない。初期例は6目標・5タップ、最大対応5、最小総誤差320ms、曖昧2目標。合成クリックのカウントインとタップ記録、結果図・JSON出力。実演奏の意図・自動遅延校正・音高・長さは対象外。ブラウザ処理時刻の誤差を含む。保護楽曲・録音不使用。

## テスト・重複確認
`node test.cjs`：507ケース合格（500生成条件を全対応列挙と比較、固定・異常・最大件数7）。`python browser_test.py`：ChromiumでHTML直接読込、390px幅、例切替、JSON実ダウンロード、入力変更時無効化、異常入力、合成クリック開始・タップ・終了・中止、JS例外・外部HTTPなし。初回UI構文エラーを修正後に合格。実聴・他ブラウザ・練習効果未検証。専用ブランチ893項目名と関連README10件を確認。Pulse Recallはガイド有無の演奏差、Tuplet Budgetはグリッド割当、Offset Atlasは聴覚弁別、Pulse Locksmithは周期識別。全既存コードの網羅比較なし。追加課金・個人情報収集なし。
