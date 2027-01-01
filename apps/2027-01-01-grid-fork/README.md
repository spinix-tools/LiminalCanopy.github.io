# Grid Fork — リズム解釈比較 / MVP 1.0
2027-01-01。index.html をブラウザで開く。登録・外部依存・通信なし。

## 対象・選定理由・差別化仮説
採譜者、DTM制作者、リズム指導者。日本では毎日リズム練習やPULSE LABが連符の練習・編集を提供。海外のComplete Rhythm TrainerはGoogle Playで50万+ダウンロード（調査時表示）、Cubase・Ableton Liveは通常/連符グリッドの量子化を提供する。関連市場の需要の傍証であり、本作の需要・収益性は未検証。差別化は、二つの固定グリッドへの平均絶対距離の差を、測定誤差込みで厳密に評価し、優劣が反転し得る場合に判定を保留すること。既存製品の全機能は未調査。
- 国内: https://apps.apple.com/jp/app/id6832241980
- 国内: https://apps.apple.com/jp/app/id6828924019
- 海外: https://play.google.com/store/apps/details?gl=us&hl=en&id=com.binaryguilt.completerhythmtrainer
- 海外: https://www.steinberg.help/r/cubase-pro/cubaseplugref/16.0/en/_shared/topics/plug_ref/quantizer_r.html
- 海外: https://www.ableton.com/en/manual/audio-clips-tempo-and-warping/

## 使用方法・モデル
最大128発音、0〜32拍、40〜240 BPM、異なる2〜7等分、各発音独立の±0〜100ms誤差。最近接グリッド距離の差は区分線形なので、誤差区間の端点・両グリッドの点と中点で厳密な最小/最大を求め、その平均で判定。初期例（120 BPM）はA=4、B=3、観測平均誤差25.00/1.33ms。±10msで差+13〜+25ms（B優位）、±50msで−25〜+25ms（保留）。合成クリック3種、CSV、発音別の寄与。固定テンポ・既知拍位置、誤差独立、無限グリッドを仮定。グリッド密度による有利不利、同一位置への丸め、音価・音高・音楽的意図、共通遅延やテンポ推定は未評価。重複クリックは試聴で一つに統合。実測誤差の自動推定なし。保護楽曲・録音を使用しない。

## 検証・重複確認
node test.cjs：409件合格（400生成区間を独立最近接距離・2001点刻み探索と照合、固定4・異常5）。python test_browser.py：ChromiumでHTML直接読込、誤差変更、判定保留、旧結果無効化、合成音スケジューリングと停止、CSV実ダウンロード、異常入力、390px幅、JS例外・外部HTTP要求なし。実聴、他ブラウザ、教育効果は未検証。専用ブランチ917項目名、関連README10件を確認。Tuplet Budgetは許容差内の順序保存割当・分割費用最適化、Tap Verdictは目標音との対応の曖昧性、本作は固定グリッド間の観測誤差に対する優劣の頑健性。全既存ソースの網羅比較なし。追加課金・個人情報収集なし。
