# FM Fingerprint — 倍音からFM音色を逆設計
2026-12-31 / MVP。index.html をブラウザで開く。依存・通信・登録不要。オリジナル合成音のみ。

## 対象・選定理由・差別化仮説
DTM制作者、シンセ音色設計者、音響教育者。国内ではヤマハのFM音源・音色編集、海外ではReytoolやAmasynthの比率・指数・スペクトル可視化が隣接需要の手掛かり。通常の順方向の試行錯誤に対し、指定した8次までの倍音振幅から、9次以上の不要成分も含めて候補を逆探索し、比較試聴・CSV出力する。市場規模、利用者数、支払意思、競合の全機能は未検証。
- https://jp.yamaha.com/products/contents/music_production/synth_50th/anecdotes/004.html
- https://manual.yamaha.com/mi/synth/montage_m/ja/om01basicoperation0350.html
- https://reytool.com/fm-synthesis-ratio-calculator/
- https://amasynth.com/en/lab/sintesis-fm/
- https://www.cs.cmu.edu/~music/icm-online/readings/fm-synthesis/

## 操作・モデル
8本のスライダーまたはプリセット→計算→上位5候補を選択→試聴/CSV。sin(c*t+I*sin(m*t)) の定常PM。c,mは各1〜6の整数、Iは0〜8の0.1刻み（2916設定）。ベッセル係数の±32次を符号付き合成（負周波数は符号反転、DCはゼロ）。全198次の振幅絶対値ベクトルと目標のコサイン類似度を最大化。9次以上は目標ゼロ。初期例1:1、I=0.7、98.8372%。これは聴感の一致率ではない。位相、音量、包絡、非整数比、フィードバック、実機の指数変換、連続最適解は対象外。試聴は端末Nyquist未満の成分だけを合成し、ピークを制限する（等ラウドネスではない）。

## 検証・重複
node test.cjs: 180条件×198倍音（35640係数）を独立した直接波形の数値積分と照合、順位・正弦・異常入力等の確認に合格。python browser_test.py: ChromiumでHTML直接注入、順位選択、CSV199行、試聴開始/停止/終了、プリセット、入力変更、全ゼロ拒否、390px幅、JS例外・HTTP要求なしを確認。実聴、他ブラウザ、実機への移植、利用者評価は未検証。専用ブランチ890項目名と関連READMEを確認し、Pedal Cartographerとの重複を避けペダル案を棄却。Alias Ledgerはサンプリング折返し監査、本作はFMの逆設計。全ソースの網羅比較は未実施。直接Git通信はDNSエラー、GitHub連携で保存を試行。
