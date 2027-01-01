# EQ Transfer Deck

EQブーストの識別成績が音色によって変わるか比較する、単体HTMLの耳トレMVP。対象はDTM制作者・音響技術の学習者・講師。ダウンロード後、対応ブラウザで index.html を開き、音量を下げて開始する。外部素材・通信・アカウント・API不要。

## 選定理由・差別化仮説
国内向け「耳トレ道場」には周波数当てがあり、HarmonizeはGoogle Playで5万以上のダウンロード（音感学習全般の需要指標）。海外のSoundGym、TrainYourEarsにはEQ識別・設定可能な課題がある。今回は同じEQ条件を明暗2種類の合成音で比較し、音色を変えたときの識別成績を可視化する小さな無料ツールに特化。市場規模・収益性・独自性の網羅確認は未実施。
- https://play.google.com/store/apps/details?hl=ja&id=com.apppppp.harmonize
- https://www.soundgym.co/games/index
- https://docs.trainyourears.com/options/exercise-editor/
- https://eqtrainer.app/

## 操作・仕様
250/1000/4000 Hzから選択。Q=1、2/4/8 dB、Bright/Dark、各4問（正解A/B各2問）をランダム順に出題。同じ乱数源の原音とピーキングEQ音をRMS一致・共通ピーク制限して再生。セルごとの正解数と差、CSV記録。全24問。再生停止・再試聴・新規セッション対応。

## 検証・限界
`node test.cjs`：345ケース合格（200デッキ、144音声条件、集計1）。RMS一致、ピーク0.24以下、有限値、端点、A/B交換、出題均等性。`python browser_test.py`：Chromiumで開始、停止、再試聴、回答、CSV、リセット、390px幅、JS例外・HTTP通信なしを確認。環境のfile URL制限によりHTMLをset_contentで読み込んだ。実聴、他ブラウザ、全24問のUI通し、教育効果は未検証。RMS一致≠知覚音量一致。4問/セルの記述統計であり聴力・閾値の診断ではない。音色差の原因を単独で確定しない。

直近のPedal Window、Wire Budget、Polarity Truce、Grid Fork、Cue Gap Lab、RR Phase Map、Ring Wrapとは異なる。全専用ブランチの重複監査は未完了。
