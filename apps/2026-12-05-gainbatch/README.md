# GainBatch / 音量調整バッチ設計
2026-12-05 · MVP v1.0

## 対象・選定理由
朗読制作者、音声編集者、音声教材制作者。国内のインプレス2026年調査ではオーディオブック利用率9.6%。米国APAの2026年6月5日発表では2025年売上24.3億ドル（前年比9%増）。いずれも周辺市場の指標であり、本ツールの需要・支払意思は未検証。
- 国内市場: https://prtimes.jp/main/html/rd/p/000007525.000005875.html
- 海外市場: https://www.audiopub.org/surveys
- 国内競合: https://anysweb.jp/ja/audio-loudness-report/ （単体の測定レポート）、https://toolpipo.com/tools/audio-quality-checker/ （音声品質測定）
- 海外競合: https://acxcheck.com/check/ （複数章検査）、https://github.com/audacity/audacity-support/blob/main/audio-editing/audiobook-mastering.md （Audacityによる測定・調整）

## 差別化仮説・仕様
既に計測した各章のRMS・サンプルピークから、固定ゲインのみで目標を満たす閉区間 [RMS下限−RMS, min(RMS上限−RMS, ピーク上限−ピーク)] を算出。区間の右端が最小のものを選び、その端点を含む区間をまとめる貪欲法で、調整可能行を覆う設定数を最小化する。各グループ内では共通区間でゼロに最も近いゲインを採用。不成立行は別報告。グループの連続性や全体のゲイン絶対値合計は最適化しない。競合の同等機能の不存在は未確認。
index.html をブラウザで開き、1行につき RMS,ピーク を入力して計算（最大200行、0.1 dB単位、-120〜0 dBFS）。JSONは整数の0.1 dB単位。音声ファイルの読込・測定・編集なし、登録・通信・追加APIなし。初期値はACXに似た例で、公式適合判定ではない。ノイズ、LUFS、真のピーク、音質、既存クリッピングは対象外。入力丸めによる誤差を考慮しDAWで再測定すること。

## テスト・重複確認
node test.cjs: 固定10チェック、独立ビットマスクDP照合300件、200行境界に合格。python test_browser.py: Chromiumで計算、JSON実ダウンロード、入力変更、不正入力、リセット、390px横溢れなし、JS例外・HTTP要求0件を確認。file URLは環境管理制限で拒否され、同一HTMLをset_contentで検証。他ブラウザ・実音声・市場検証は未実施。
専用ブランチの461ディレクトリ名と関連5 READMEを確認。StemCheckは同期ループ検品、LoopGaugeはループ継ぎ目、AcousticPairは録音時間の比較。本作は章間の固定ゲイン設定最小化。全ソースの網羅比較は未実施。
