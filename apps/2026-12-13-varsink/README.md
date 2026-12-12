# VarSink — CSS変数の使用先監査
2026-12-13 / MVP 1.0

**対象・選定理由:** フロントエンド開発者、デザインシステム担当、CSS学習者。日本語MDNが計算時無効の具体例を解説。2022 Web Almanacでは調査対象ページの43%がvar()を使用（現在の市場規模ではない）。
- 国内: [MDN](https://developer.mozilla.org/ja/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties)、[SmartPlusLab](https://smartpluslab.com/ja/tools/css-hensu-kaiseki)（宣言・参照数、未使用変数）。
- 海外: [Web Almanac 2022](https://almanac.httparchive.org/en/2022/css)、[Lee Johnson CSS Variables Analyser](https://leej.uk/tools/css-variable-graph)（依存・循環・未定義の検査）、[W3C CSS Variables §3.1](https://www.w3.org/TR/css-variables/#invalid-variables)。
- 差別化仮説: 静的参照検査ではなく、同じ変数を複数の通常プロパティで使用したときの置換値・先の宣言・両宣言・unsetを実ブラウザで比較。既存TokenScopeの継承・別名再宣言監査とは対象が異なる。642件のアプリ名一覧と関連READMEを確認。全ソース、全競合、支払意思は未検証。

**使い方:** index.htmlを開く。変数定義と「プロパティ | 先の値 | 後の値」を入力、検査、JSON保存。9プロパティ、各80件まで。外部依存・API・外部送信・永続保存なし。入力を変更すると旧結果を無効化。

**テスト:** Chromium 144.0.7559.96 / Playwright、固定7行、8値×9プロパティ=72件、入れ子・循環3件、異常入力7件すべて合格。JSONダウンロード、リセット、390px幅、JS例外・HTTP要求0件を確認。`python test_browser.py`（CHROMIUM環境変数で実行パス変更可）。file URLは環境の管理制限で開けず、HTML直接読み込みで実施。

**制限:** ASCII・限定関数・CSS全体キーワード非対応、固定親、未登録変数、同一要素の2宣言。@property、全カスケード、実ページ、他ブラウザは未対応/未検証。置換プローブとCSS.supportsは限定的診断であり、計算時無効の完全な判定器ではない。getComputedStyleの値は環境依存。市場規模・利用効果・収益性は未検証。
