# Pulse Handoff — テンポ接続ラボ
2026-12-30 / MVP 1.0

## 対象・選定理由
変拍子やメトリック・モジュレーションを扱うドラマー、作曲家、編曲家、DAW制作者。国内の[O-TO](https://o-to.khufrudamonotes.com/o-to-metric-modulation)と[倍テン！](https://apps.apple.com/jp/app/%E5%80%8D%E3%83%86%E3%83%B3/id6760682622)は音価・BPM計算、海外の[Subdivide](https://www.subdivide.app/programmable-metronome)はプログラム可能なクリック、[Metronome Beats](https://stonekick.com/metronome.html?region=japan)はメーカー公称1,000万超ダウンロードの練習用メトロノーム。2026-12-30確認。関連需要の傍証であり本アプリの需要・独自性を実証するものではない。
差別化仮説：共通細分拍による接続を可視化し、DAWに丸めたBPMを入力した際の累積ずれを計算し、理論値・丸め値双方のクリックをWAVで比較できる小型QAツール。

## 使い方
index.html をブラウザで開く。旧BPM、旧・新の1拍あたり等分数、丸め桁、前後の拍数を入力。理論値と丸め値を別々に生成し、音量を下げて試聴・保存する。BPM_new = BPM_old × n_old / n_new。終端ずれ = 新区間拍数 × (60/BPM_rounded − 60/BPM_new) × 1000 ms。正は遅れ。初期値100×4/3を133に丸めると32拍後に+36.09 ms。クリックは自作合成音、16 kHz/16 bit PCM、外部通信なし。理論値は浮動小数点計算で、WAVの発音位置はサンプル単位に丸める。単一の急なテンポ切替のみ、DAW固有の処理・実機遅延・聴感・実需要は未検証。

## 検証
`node test.cjs`：300ケース合格（290条件の数式・イベント比較、固定例1、異常8、WAV1）。`python browser-test.py`：Chromium/PlaywrightでHTML直接注入、理論・丸めWAVのデコード長、実ダウンロード、変更時の無効化、入力エラー復帰、390px幅、JS例外・HTTP通信なしを確認。file:// は環境の管理制限で拒否された。実際の聴取・他ブラウザは未検証。テストは配布ZIPに同梱。
既知の直近6件（Recall Gap、Accidental Trace、Velocity Bridge、Breath Weave、Switch Bridge、Contrast Seam）とは用途が異なる。専用ブランチのapps全一覧取得は失敗し、全件重複監査は未完了。
