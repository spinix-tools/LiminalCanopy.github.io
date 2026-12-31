# Voicing Witness — 和音の同時割当検査
2027-01-01 / MVP v1.0。index.htmlをブラウザで開く。登録・通信・外部依存なし。

## 対象と市場・差別化仮説
少人数アンサンブル、吹奏楽編曲者、作曲・管弦楽法学習者。国内のSAGBRAINは編成・音域による自動割振り、Harmo Lensは複数パートの和音分析を提供。海外のTembrica・Shardmonicsは演奏可能性検査、MotifKitは和音からの管弦楽化を提供する。今回の差別化仮説は、音高と重複数を固定し、個別には演奏可能でも同時には足りない枠群を厳密に示すこと。市場規模、支払意思、競合全機能は未検証。
- https://sagbrain.com/service/music-ensemble-maker/
- https://shotaste.com/blog/harmo-lens/
- https://tembrica.com/en/orchestration-check
- https://shardmonics.com/
- https://motifkit.com/midi-orchestration-tool/

## 使い方とモデル
発音枠（枠名,実音MIDI番号）と奏者（楽器名,最低,最高,希望中心音）を各1〜12行入力。重複音は別枠。1奏者1音、実音固定、音域内のみ割当。ビット集合DPで充足枠数最大、同数なら中心音からの絶対距離合計最小。全枠部分集合から最大不足数 |S|-|N(S)| を計算し、同数なら最小枠数の証拠を表示。CSV保存。初期例は5枠・5人だが高音3枠に2人しか対応できず4枠充足。高音奏者追加例で5枠充足。仮の音域を使い、実際の奏者に合わせて変更する。音色・音量・息・奏法・複数音楽器・時間的声部連結は対象外。楽曲や録音を含まない。

## 重複監査・検証
専用ブランチ909項目名と関連README 13件（RangeAccord、Key Truce、Part Witness、Transpose Relay等）を確認。共通移調・記譜音照合ではなく同時発音枠の競合検査。全ソース比較は未実施。
Node.js: `node test.cjs` 258ケース合格（250乱数、固定2、異常4、最大1、CSV1）。全列挙との最適値照合、割当整合性、不足証拠を検査。Chromium: 390pxで入力・不足/解消・CSVダウンロード・異常入力・旧結果無効化・リセット・横溢れ・HTTP通信・JS例外を検査し合格。実演、他ブラウザ、市場成果は未検証。Git直接接続はDNSエラー、専用ブランチは連携経由で確認。
