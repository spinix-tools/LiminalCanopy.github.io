# Accent Fence / アクセント保護ヒューマナイザー
2027-01-02 · MVP v1.0

## 対象・選定理由
DTM制作者、ドラマー、MIDI打ち込み学習者。ゴーストノートとアクセントの強弱差を保持したまま変動を加える。国内のDTM教材やベロシティ加工製品、海外のAbleton Liveに関連機能があり、既存需要の傍証となる。固有需要・支払意思・ヒット可能性は未検証。
- 日本: [Sleepfreaks スネアロール](https://sleepfreaks-dtm.com/produce-recipe/snare-roll/)、[ABILITY MIDI](https://www.ssw.co.jp/products/ability/in-depth/midi/index.html)
- 海外: [Ableton Live Velocity](https://www.ableton.com/en/manual/live-midi-effect-reference/)、[Velocity Chance](https://help.ableton.com/hc/en-us/articles/360019144299-Note-and-Velocity-Chance-in-Live-11-FAQ)

## 使い方・差別化仮説
index.htmlをブラウザで開く。16ステップのA（アクセント）、G（ゴースト）、休符と元値、変動半径、最低差、BPM、シードを指定。通常案と保護案の範囲を可視化し、合成パーカッションを比較試聴し、1小節のGMスネア用SMF Format 0または設計JSONを保存する。既存の一律・個別ランダム化に対し、元値を含む各範囲を維持しながら全Aと全Gの最低差を保証し、総変動幅を最大化する点が仮説。乱数は再現可能な疑似乱数で、数学的独立性は主張しない。

## モデル
通常範囲は[ max(1,v-r), min(127,v+r) ]。全Gの上限をt以下、全Aの下限をt+gap以上とする。tを最大G元値から最小A元値-gapまで整数全探索し、総幅Σ(hi-lo)の最大を採用。同点は小さいt。初期例は最悪差 -16→20、総幅528→392（74.24%保持）。元値が条件を満たさなければ保護案なし。音量・知覚上のアクセントや音楽性は保証しない。任意MIDI入力・複数楽器・DAW実機連携は未対応。

## テスト
`node test.cjs`：404ケース合格（400生成条件、独立2境界全探索による最適値照合、標本抽出条件、異常3件、MIDIヘッダ等1件）。`python browser_test.py`：Chromiumで初期UI、合成音再生開始・停止、MIDI/JSONダウンロード、成立不能の検出、390px幅、JS例外・HTTP要求なしを確認。file://遷移は管理ポリシーで拒否されたためHTML直接挿入で実施。実聴・DAWインポート・他ブラウザ・ユーザ調査は未検証。外部ライブラリ・有料API・音源取得・データ送信なし。

## 重複監査
会話中のDuck Deadline、Tempo Mosaic、Kettle Ahead、Pitch Parallax、Mark Relay、Release Trace、Chord Shelter、Comma Budgetとは主要機能が異なる。GitHubのapps一覧取得は失敗したため全既存実装との重複は未確認。
