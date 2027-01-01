# Residue Vote — 倍音と知覚音高
2027-01-02 / MVP v1.0。index.htmlをブラウザで開く。外部依存なし。

## 対象・選定理由・差別化仮説
DTM制作者、音響・音楽理論の学習者、講師。日本ではWaves JapanのR-Bass解説、Music Switchの低域解説が、小型スピーカーにおける倍音の利用を扱う。海外にはMissing Fundamental Demo、Emergent Mind Labs、Daqartaの直接競合があり、Perfect EarはGoogle Playで500万以上のダウンロード表示（耳トレ全般の需要の傍証）。本作は自由試聴に加え、基音あり／基音なし連続／偶数倍音のみを均等・ランダム順で比較し、f／2f／不明を正誤とせず条件別に記録・CSV出力する。差別化は仮説であり、競合全機能、固有需要、収益性は未検証。
- https://wavesjapan.jp/articles/plugins-so-simple/
- https://music-switch.com/plugins/ja/guide/low-end/
- https://kazinix.github.io/missing-fundamental/
- https://www.emergentmind.com/visualizations/missing-fundamental
- https://www.daqarta.com/dw_yyff.htm
- https://play.google.com/store/apps/details?id=com.evilduck.musiciankit

## 操作・限界
120/140/160/180 Hz、倍音集合[1,2,3,4]／[2,3,4,5]／[2,4,6,8]、fと2fの基準音を比較。3条件×4周波数×低い基準音のA/B位置2通り=24問。対象と基準音2種類の再生完了後に回答。定常RMS0.06、同振幅正弦波、0.8秒、20msフェード。周期は倍音番号のGCDで計算。等ラウドネス・実スピーカーの伝達特性・音色の統制・聴力検査・教育効果の実証ではない。低い音量で使用。登録・録音・外部通信・永続保存・有料API・保護楽曲なし。回答はメモリ内、任意CSV保存のみ。

## テスト・重複
node test.cjs：143/143合格（100出題、40波形条件、3追加ケース）。波形のRMS、倍音投影、周期、ピーク、集計、異常入力を検査。python browser_test.py：Chromiumで自由試聴、停止、通常速度の1問、残り23問は16倍速で通し操作、全A回答の均等集計、CSV24レコード、リセット、390px幅、JS例外・外部HTTP要求ゼロを確認（HTML直接挿入）。実聴、実機、他ブラウザ、通常速度24問通しは未検証。既存apps 931項目名とFormant Compass／Harmonic Route／Mask WitnessのREADMEを比較。共鳴・弦運指・マスキングとは異なる知覚音高比較。全既存ソース網羅は未実施。直接Git通信はDNS失敗、専用ブランチに連携保存を試行。
