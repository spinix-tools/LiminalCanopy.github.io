# Pitch Parallax — 音高と音色の逆行耳トレ
2027-01-02 / MVP 1.0. `index.html` をWeb Audio対応ブラウザで開く。外部依存・録音・通信・登録なし。

## 対象・選定理由・差別化仮説
耳コピを学ぶ演奏者、合唱・吹奏楽・音楽学生、指導者。日本のHarmonize（国内App Store 2,460件評価、4.5/5）やTONARIO、海外のMyEarTraining（Google Play 50万+ダウンロード）、Intonic（音高上下の適応練習）に関連需要がある。表示値は2027-01-02確認、固有需要・収益性は未検証。音高とスペクトル重心の相互干渉は研究でも報告されている。仮説：基音の変化と倍音構成の変化を切り分け、同型・順行・逆行で同一の8音高対を比較する練習が、一般的音程識別を補完する。
- https://apps.apple.com/jp/app/id965614965
- https://code-and-design.jp/apps/tonario.html
- https://play.google.com/store/apps/details?id=com.myrapps.eartraining
- https://intonic.app/
- https://pubmed.ncbi.nlm.nih.gov/24606275/ （抄録）
- https://pubmed.ncbi.nlm.nih.gov/36495710/ （抄録）

## 操作・モデル
音量を低く設定し、例を試聴、新規開始。24問、25/50・50/100・100/200 centの3難度。8音高対を3条件に共通使用し、正負・差の大きさを均衡化してシャッフル。6倍音の加算合成、0.55秒、25msフェード、対内RMS一致・共通ピーク0.5上限、音量初期25%。A→B終了後に回答、条件・基音差・振幅重み付き重心の図を表示。中断、再聴、条件別正答率、CSV保存。重心は明るさの指標で知覚そのものではない。同型でも重心は基音と共に変化。逆行の誤答は重心方向と一致するが、原因を確定しない。RMS一致は等ラウドネスを保証しない。同じ音高対の反復・即時フィードバックによる学習や順序効果あり。少数試行で聴力・能力・閾値を診断しない。保護楽曲・録音、個人情報、有料APIなし。

## 検証・重複
`node test.cjs`: 300デッキの均衡・重心方向・音高対照合、24合成音対のRMS・ピーク・端点、固定2検査、計326合格。`python browser_test.py`: Chromium/Playwright、HTML直接注入、例と本問の音声終了、停止、回答ロック、図、24問UI遷移（残り23問は聴取フラグを注入）、CSV25行、初期化、390px幅、JS例外・HTTPなしを確認。実聴・他ブラウザ・全問通常再生・学習効果は未検証。専用ブランチ947項目名と関連README9件を確認。Attack Transferはアタック識別、Contour Transferは旋律移調、Band LadderはEQ識別、Beat Compassはうなり方向、Pitch Bridgeは純正律計画。本作は音高方向と重心方向の競合。全ソース・競合全機能の比較は未実施。直接Git通信はDNS失敗、GitHub連携で保存を試行。
