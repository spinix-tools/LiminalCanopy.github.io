# Null Margin — マイク角度設計
2026-12-31 / MVP v1.0

## 対象・市場・差別化
宅録、弾き語り、同時録音、録音講師。国内のヒビノ・Studio Orque、海外Shureの教材は指向性と不要音抑制を解説。Ronter Audio Lab（下記URL）やPolarLabは指向性を可視化、mic-room-3dは配置シミュレーション。今回は複数の不要音と独立した角度変動を考慮し、目的音の減衰制約内で最悪S/Bを最大化する逆設計を差別化仮説とする。既存製品全機能、市場規模・支払意思は未検証。
- https://www.hibino-intersound.co.jp/dpa-microphones/3369/
- https://studio.orque.jp/column/column_rec_04.html
- https://www.shure.com/en-US/docs/education/microphone-techniques-for-recording
- https://rontersound.com/audio-tools-for-musicians/microphone-polar-pattern-simulator/
- https://geartakes.com/polarlab-interactive-mic/
- https://github.com/parallelmusic/mic-room-3d

## 使用方法・モデル
index.htmlを開く。先頭を目的音として2〜12音源の方向、距離、1mでの相対レベルを入力。5指向性、角度変動幅、許容減衰、不要音感度下限を指定し探索。各方向区間の極値を解析的に算出し、目的音を前半球に限定、最小目的音電力/最大不要音電力和を整数角度360候補で最大化。正面狙い（整数制約外も可）との比較、極座標図、JSON保存。不要音は無相関、音源は点音源、距離は一定。下限はモデル上の仮定で実機の保証値でない。反射、周波数依存、近接効果、相関、実測音響・ハウリングは対象外。追加API、通信、登録、楽曲・録音使用なし。

## 検証
node test.cjs: 500区間の2001点参照との照合、300整数角度最適化の独立式検算、固定/境界11アサーション合格。初期カーディオイドは320°、最悪S/B 8.15→10.54dB（+2.39dB）。ハイパーは340°、10.78→17.15dB。python test_browser.py: Chromium HTML直接挿入、初期、指向性切替、旧結果無効化、JSON実ダウンロード、解なし、不正入力、リセット、390px幅合格、JS例外・HTTP要求なし。file URL、他ブラウザ、実録音、最大負荷、実需は未検証。

## 重複監査
hourly-app-lab/apps 883項目の名称と関連README9件を確認。譜めくり案はPageRest/TurnWindow/StandCueとの重複を避け棄却。AcousticPairは観測時間の共通区間、StageGapはダンス隊形、NDEF HeadroomはNFC。直近の音楽アプリとも対象が異なる。全ソース比較は未実施。
