# Band Ladder — EQ変化量の聴き分け

2026-12-29 / MVP 1.0

## 対象と選定理由
DTM・PAの初学者、ミックス制作者、音響教育者。日本ではToneQuizやEAR TRAINER、海外ではSoundGymやEarQuiz FrequenciesがEQ耳トレを提供している。周波数を当てるだけでなく「指定帯域でどの程度の変化なら識別できるか」を練習する需要を仮説とした。利用者数・売上・購入意思は未調査。

## 差別化仮説
3区間強制選択（原音2、EQ音1）と2-down/1-upの適応法を組み合わせ、RMS補正あり/なしを選択して練習する。反転履歴・上下限到達・参考値を表示し、CSVで別セッションと比較できる。比較機能の独自性は確認した競合説明の範囲に限り、世界初を主張しない。

## 使い方
index.htmlをブラウザで開き、125–8000 Hzの7帯域、ブースト/カット、RMS補正を選ぶ。低い再生音量で開始し、3音を聴いて異なる音を回答。24問、初期8 dB、0.5–16 dB、Q=1.4。反転6回以上で直近6回の幾何平均を表示。再試聴、中断、CSV出力に対応。音源は生成した着色ノイズのみ。外部通信・登録・有料APIなし。

## 検証
Node.js: 1173ケース合格（フィルタ中心利得49、信号98、適応系列1024、参考値2）。信号の有限性、RMS一致、ピーク上限、フェード端、0 dB一致を確認。Chromium: HTML直接注入で音声再生終了・回答ロック・正解・CSV内容・再生中断・390px幅・HTTP通信なし・ページ例外なしを確認。環境ポリシーでfile://遷移は拒否された。実聴、24問全完走のブラウザ試験、他ブラウザ、学習効果は未検証。テストは配布ZIP内（node test.cjs / python browser_test.py）。

## 制約
RMS一致は等ラウドネスではない。短い適応系列の参考値であり、聴力検査や厳密な心理物理閾値ではない。端末・音量・音源特性の影響が残る。帯域ごとに別セッションで練習する。既存appsの841項目の名称を照合したが全ソースの比較は未実施。

## 調査資料（2026-12-29確認）
- ToneQuiz: https://apps.apple.com/jp/app/tonequiz/id6752510280
- EAR TRAINER: https://eterna825.com/tools/ear-trainer
- SoundGym: https://www.soundgym.co/games/index
- EarQuiz: https://earquiz.org/EQ_Frequencies/
- EQ Match: https://www.composinggloves.com/app/ear-training/eq
