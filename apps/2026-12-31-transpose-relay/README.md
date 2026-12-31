# Transpose Relay — 移調リレー
2026-12-31 / MVP。吹奏楽・ジャズ・編曲・楽典学習向け。index.htmlをブラウザで開く。登録・外部依存・外部通信・録音なし。

## 選定理由・差別化仮説
国内のTranspose Perfectorは単音の実音・記譜音読み替えを、Harmo Lensは移調楽器の合音確認を提供。海外のteoriaは旋律の移調練習、OpenScores Hubは楽器間の変換を提供する。本案は楽器間の全有向ペアを均等に練習し、オクターブを含む回答と複数の誤答計算候補を可視化する。需要の傍証であり、利用者数・収益性・競合全機能は未検証。
- https://play.google.com/store/apps/details?id=jp.co.sky.azure.TransposeTraining
- https://harmo-lens.shotaste.com/about
- https://teoria.com/en/help/exercises/trw.php
- https://www.openscoreshub.com/transposition.html

## 操作とモデル
C実音、B♭クラリネット、E♭アルトサックス、Fホルン、B♭テナーサックスから2〜5種を選択。各有向ペア2問（1オクターブ違う入力）で4〜40問、順序を乱択。実音=記譜音+移調差、先の記譜音=実音−先の移調差。異名同音は同一視。音名・オクターブを回答し、採点、方向別成績、誤答と整合する計算、復習、CSVを利用できる。誤答分類は原因の確定ではなく重複計上あり。音域、運指、調号、綴り、実演能力は評価しない。生成単音のみで保護楽曲・録音を使用しない。

## テスト・重複確認
node test.cjs：526ケース合格（全楽器部分集合の出題均衡、オクターブ対、実音一致、採点、CSV、異常条件）。python browser_test.py：Chromium直接HTML注入で40問通し、20正答、CSV41行、選択不足、中止、390px幅、JS例外・HTTP通信なしを確認。file URL・実機・他ブラウザ・学習効果は未検証。専用ブランチ897項目名と関連README12件を確認。Part Witnessは配布譜の照合、RangeAccord/Key Truceは音域制約、SignatureRouteは調号、Clef Shift Labは音部記号切替。全既存ソースの網羅比較は未実施。直接Git通信はDNSエラー、GitHub連携で保存を試みる。
