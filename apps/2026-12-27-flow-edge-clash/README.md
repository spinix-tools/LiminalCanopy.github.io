# Flow Edge Clash — CSS物理・論理辺の競合監査
2026-12-27 / MVP。`index.html` をブラウザで開く。登録、通信、追加API、外部依存、永続保存なし。

## ターゲット・選定理由
多言語Webサイトの制作者、CSS移行・デザインシステム担当、縦書き／RTL対応のQA。国内の日本語MDN・コリスは書字方向に依存する物理／論理指定の課題を解説。海外には変換・プレビュー専用サービスが複数あり、関連需要の定性的な兆候がある。市場規模・課金意向は未測定。
- 国内: https://coliss.com/articles/build-websites/operation/css/new-css-logical-properties.html
- 日本語資料: https://developer.mozilla.org/ja/docs/Web/CSS/Guides/Logical_properties_and_values
- 海外仕様: https://www.w3.org/TR/css-logical-1/
- 競合: https://www.cssportal.com/css-logical-properties-converter/ (変換)、https://en.ud5.com/tool/css-logical-properties-playground/features (軸プレビュー)、https://codingtool.dev/css-logical-properties-converter (変換・レビュー)。
- 差別化仮説: 変換や単一方向のプレビューではなく、既存の物理／論理宣言の競合箇所と勝者を6方向同時に表示し、意図的なフォールバックも確認できる監査。競合の全機能は未調査。

## 操作・範囲
一致済みのmargin/padding単一辺の整数px宣言を1行ずつ入力（200行まで）。horizontal-tb/vertical-rl/vertical-lr × ltr/rtlの48辺について、候補・重要度・ソース順・勝者を表示。異なる値の競合と同値競合を区別し、絞り込み・JSON保存・印刷が可能。入力変更で旧結果を破棄。同一author origin・レイヤー・詳細度・スコープを前提とする。全CSS解析、ショートハンド、相対単位、sideways、継承、実サイトの検証は対象外。競合は不具合と同義ではない。

## テストと重複確認
Chromium: 独立した実CSSのgetComputedStyleとの比較9,600/9,600（200乱数セット×6条件×8辺）、不正入力6件、200/201行境界、操作・JSONダウンロード・絞り込み・初期化、390pxで横溢れなし、JS例外・HTTP要求なし。HTML直接挿入方式。テストは値の一致を確認し、同値の勝者IDまでは実ブラウザから独立に取得していない。他ブラウザ・実サイト・印刷は未検証。`python test.py`（Playwrightと/usr/bin/chromiumが必要）。既存798項目の名称・近接12件のREADME冒頭を確認。CSSレイヤー移行案はLayerDelta/LayerPilot/LayerShiftとの重複につき不採用。TatePolicyは縦中横、LocalePathは翻訳フォールバックで本作と異なる。全既存ソースの比較は未実施。
