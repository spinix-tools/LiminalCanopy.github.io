# RolloutRange / タイヤ周長検算
2026-12-11 | MVP | 日本語 | index.html をブラウザで開く。登録・依存ライブラリ・外部通信なし。

**対象・選定理由:** 自転車店、サイクルコンピューター利用者、タイヤ交換後に距離表示を調整したい人。国内のCATEYEはmm単位の周長入力を案内。海外のGarmin・Wahooも手動校正を提供する。既存の利用行動に接続しやすいが、市場規模・検索数・支払意思は未検証。
- 国内: https://cateye.com/manual/jp/CC-PA500B_v3/faq_tire-setting.html
- 海外: https://support.garmin.com/en-IE/?faq=aXLw3909O4031Yv7zjcw47
- 海外: https://support.wahoofitness.com/hc/en-us/articles/26243161988882-Tire-Size-Wheel-Circumference-Chart
- 競合: https://pedaltoolbox.com/calculators/wheel-circumference （タイヤ寸法・複数回転の実測値・設定誤差）; https://feutex.com/tools/cycling-wheel-rollout-calibration/ （実測値・比較・保存）

**差別化仮説:** 単発測定の周長計算ではなく、複数測定の誤差区間の共通部分、矛盾時の1件除外候補、設定刻みごとの最悪相対誤差・許容候補数を一括表示する。自転車店での設定前の再測定判断に特化する。競合全機能・実店舗での効果は未確認。専用ブランチ603項目の名称と関連10件のREADMEを照合（全ソース比較ではない）。GearFlowはギア比、SpokeMarginはスポーク長が対象。

**使用:** 1〜60行の「整数回転数,距離mm,距離の絶対誤差上限mm」を入力。設定刻み1/10mm、範囲100〜3999mm、許容誤差0〜10%を指定して検算。JSON保存可。既定例の共通範囲2129.667〜2130.600mm、最良設定2130mm、最悪表示誤差0.0282%、許容0.1%の候補3件。矛盾例では第4測定の除外で共通範囲が復活するが、誤測定とは断定しない。

**モデル:** 各測定の範囲[(d-e)/n,(d+e)/n]を交差。共通範囲[L,H]に対し表示誤差100(s/C-1)%の両端を評価。許容候補数は整数の交差積で判定し、最悪誤差順位は浮動小数点で全設定を列挙。誤差範囲は信頼区間ではない。同一荷重・空気圧・タイヤ、滑りなし、正確な回転数を仮定。機種固有の設定範囲、GPS、実走行・安全性、計器丸めは未検証。走行中に操作しない。

**テスト:** node test.cjs — 独立参照列挙300/300、初期例、矛盾、異常7件、60行・粗い刻み境界に合格。python test_browser.py — Chromium直接HTML読み込み、矛盾例、リセット、刻み切替、旧結果無効化、JSON保存内容、不正入力、390px幅、JS例外・外部HTTP要求0件。file URLは環境の管理者制限で拒否。実機・他ブラウザ未検証。ブラウザテストはPython Playwrightと/usr/bin/chromiumが必要（アプリ自体は不要）。
