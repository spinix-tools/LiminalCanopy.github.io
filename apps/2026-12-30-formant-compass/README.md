# Formant Compass — 母音と移調
2026-12-30 / MVP。`index.html` をブラウザで開く。外部依存、通信、登録、録音、API不要。

## 対象・選定理由
ボーカル編集・歌声合成・シンセ音作りの学習者、DTM指導者。国内のVocalShifterとAdvPitchShift2、海外FL Studio Pitch Shifterにピッチ／フォルマント制御が存在する。独立した無料教材の検索流入を想定するが、固有需要、収益性、競合の全機能は未検証。
- 国内: https://www.vector.co.jp/soft/winnt/art/se482018.html
- 国内: https://ssw.co.jp/products/vst/advpitchshift2/index.html
- 海外: https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Pitch%20Shifter.htm
- 海外: https://quadrophone.com/effects/make-a-formant-filter/

## 差別化仮説・操作
5母音の概数プリセット、F0 100–400 Hz、移調±12半音、共鳴追従率0–100%。固定・全追従・中間案の共鳴包絡線と倍音のサンプリング点を同時比較。各共鳴中心に最も近い倍音と、個別ガウス成分の振幅半値幅内にあるかを計算する。高い音域で共鳴を固定しても、その中心を倍音が直接標本化しない場合があることを学べる。元音・3方式の合成音試聴、CSV出力。有限正弦級数(8 kHz以下)、1/nの音源傾斜、3ガウス成分の和、帯域幅も中心と同率で移動。試聴はピーク上限を揃える方式で、等ラウドネスではない。実録音の変換・母音認識・自然さの判定・実声の声道モデルではない。保護楽曲・録音・個人情報は使用しない。

## テスト・重複
`node test.cjs`: 2500条件の中心・帯域幅・最近接倍音の全列挙照合・振幅・音声係数上限、異常5件、計2505ケース合格。`python browser_test.py`: ChromiumのHTML直接挿入で入力変更、4種のAudioContext再生開始/停止、CSV実ダウンロード、リセット、390px幅、JS例外・HTTP要求0を確認。実聴、実録音、他ブラウザ、file URL直接起動、教育効果は未検証。既存873項目名および関連README5件を確認。Voice Tail Budgetは発音容量、Contour Transferは旋律聴音、Layer Guardはベロシティ層。本作は共鳴と倍音間隔に特化。全既存コードの網羅比較なし。直接GitはDNS失敗、専用ブランチへの連携保存を試行。
