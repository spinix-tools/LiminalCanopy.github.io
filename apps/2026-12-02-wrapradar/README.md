# WrapRadar / 改行差分レーダー v1.0
2026-12-02。`index.html` を最新のブラウザで開く。インストール・外部API・有料サービス不要。

## 対象・選定理由・競合
Web制作、フロントエンド、デザインシステム、ローカライズQA。日本語・英語の混在する画面で書体変更時の意図しない改行や高さ変化を発見したい利用者向け。
- 日本語圏: [KumiFont](https://www.kumifont.com/) はフォント組み合わせの比較、[Jikurabe](https://mytkymt.github.io/jikurabe/) は字形の重ね合わせ、[web.dev日本語版](https://web.dev/articles/optimize-webfont-loading?hl=ja) はフォント読込問題を解説。
- 海外: [Capsize](https://github.com/seek-oss/capsize) はメトリクス調整、[Fallback Font Check](https://debugswift.com/tools/fallback-font-check) は実サイトの文字幅・補正、[Font Fallback Metrics Calculator](https://leej.uk/tools/font-fallback-metrics) は補正CSSとプレビュー。[web.dev](https://web.dev/articles/optimize-cls) はフォント切替によるレイアウトシフトを説明。
- 差別化仮説: 平均文字幅や単一のプレビューだけではなく、複数の文例×幅を実DOMで走査し、同じ行数でも異なる改行位置を検出、具体的な幅と組版を提示する。既存ツールを補完するQA用途。市場規模・収益性・独占性は未検証。
- 重複確認: 専用ブランチapps一覧385件と関連3作品のREADMEを確認。GlyphDeltaは収録文字、GlyphRouteは割当経路、ThreadGlyphは刺繍記号。本作は実組版の幅別比較。全ソースは未照合。

## 操作
A/Bに端末で利用できるCSS font-family、検査文を1行ずつ入力（最大8件、各160書記素・1000 UTF-16単位）。40〜1200pxの範囲から最大40幅、文字8〜64px。走査し、各幅の差分・詳細プレビューを確認。JSON保存、A/B交換、初期化が可能。固定行高1.5倍、pre-wrap、line-break:strict。幅の最大端も含む。

## テスト
`python test_browser.py`（Python Playwright、Chromium。CHROMIUM環境変数で実行ファイル指定可）。Chromiumで同じHTMLをインライン読込: 初期16幅×3文例=48比較、16幅・32組合せに差、最大高さ差30px（実行環境依存）。同一フォント48比較の一致、別DOMで高さ・はみ出し96件照合、幅端点、無効入力、長語のはみ出し、前後交換、初期化、詳細切替、JSON保存、HTML非実行、390px幅を検証。JS例外・外部HTTP要求0件。file URLは実行環境の管理制限で未検証。

## 制限・プライバシー
Range矩形による改行位置は推定。RTL・縦書き・複雑な混植、全上限同時の性能、他ブラウザ、実サイトCLSは未検証。端末にないフォントはブラウザが代替し、実際の選択書体は特定しない。外部フォント読込、フォントファイル解析、補正CSS生成なし。刻み間は未計測。架空の文例を使用し、秘密情報・個人情報の入力不要。通信・永続保存なし（JSONは利用者操作で端末へ保存）。
