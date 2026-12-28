# Layer Guard — ベロシティ境界監査
2026-12-29 / MVP v1.0。index.html をブラウザで開く。登録・外部依存・通信なし。

## 対象・選定理由
DTM制作者、ドラム打ち込み、サンプラー音源設計者。ベロシティ調整で音量だけでなくサンプル層が変わる問題を扱う。国内のAbleton解説と海外のBATTERYマニュアルに実際の層割当機能がある。一般的なMIDI編集やベロシティ圧縮と併用する事前検査を選定。市場規模・支払意思・競合の網羅性は未検証。
- 国内: https://sleepfreaks-dtm.com/ableton-live-tips/velo-control/
- 国内競合: https://www.ssw.co.jp/products/ability3/in-depth_midi07.html
- 海外: https://docs.native-instruments.com/ni-tech-manuals/battery-manual/en/editor-page
- 海外: https://samplingassistant.com/docs/guides/velocity-layers/

## 差別化・操作
元のベロシティ列（1–127、最大128音）、層の開始値（昇順）、整数加算量を入力。通常加算（1–127にクリップ）と層保護案を比較。元層を固定し、希望合計に最も近い実現可能合計を選び、その条件で通常加算との差の二乗和を最小化する。各音の許容区間への射影から、最小限界費用の1単位変更を反復する。CSVに音ごとの値と層を出力。合成音の試聴は波形による模式的な例のみ。既定例は通常2/8音が層変更、保護案0/8音、両平均85.00。

## 検証・制約
Node.js: 500ケースの全列挙との比較、追加12アサーション合格。Chromium（HTMLをset_contentで読み込み）: 表示、異常入力、リセット、CSVダウンロードと内容、AudioContext開始・停止、390px幅、外部HTTP・JS例外なしを確認。file://直接遷移は実行環境の管理制限により未検証。実聴、他ブラウザ、実DAWでの往復は未検証。MIDIファイル直接入出力なし。単一楽器・排他的な連続層のみ。クロスフェード、重複層、ラウンドロビン、音量の知覚的均一性、音色同一性は保証しない。保護楽曲・録音は取得・使用せず、個人情報収集・課金なし。

テスト: `node test.cjs`、`python browser_test.py`（後者はPlaywrightとChromiumが必要）。
