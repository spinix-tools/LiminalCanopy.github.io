# Icon Cohort / アイコン共通倍率監査
2026-12-27 · MVP · `index.html` をブラウザで開く（登録・外部依存なし）。

## 対象・選定理由
PWA開発者、複数ブランド・製品のアイコンを管理するデザインシステム担当。日本ではxtools.jpとネコノテツールズがmaskable生成・安全域プレビューを提供。海外のweb.devは中央80%直径の安全円を解説し、Maskable.appは複数形状プレビュー、InstallKiteは前景の自動縮小を提供する。需要の間接証拠であり市場規模、支払意思、ヒット確率は未測定。
- https://xtools.jp/tools/pwa-manifest/
- https://nekonotetools.com/tools/pwa-icon-generator/
- https://web.dev/learn/pwa/web-app-manifest
- https://maskable.app/editor
- https://kwy404.github.io/installkite/generator.html

## 差別化仮説・操作
単一素材ごとの自動余白調整ではなく、最大8素材の長辺基準の共通倍率を計算し、最も制約の強い素材と個別倍率を可視化。シリーズ内の意図しない倍率差を避ける補助。競合全機能・独占性は未確認。透明前景PNG（長辺1024px以下、4MB以下）を追加し、倍率・背景を変更、推奨倍率を適用、各512px PNGまたは監査JSONを保存。公開素材のみ使用。α>0の全画素四隅と安全円を比較し、出力1px分の余裕を入れた最大の0.1%刻み共通倍率を算出。PNG出力直前に実際のラスタ前景も再検査し、不適合または消失なら出力拒否。画像・ファイル名は端末内のみ、永続保存・外部通信・有料APIなし。意味的な重要度、光学的サイズ統一、実端末マスク、アニメーションPNGの全フレームは対象外。

## 検証・重複
`node test.cjs`: 300生成マスク、6,000件の独立四隅全列挙による画素数照合、300最大倍率検査、空集合に合格。`python test_browser.py`（Playwright、Chromium、Pillow）: 初期3素材、共通61.0%で危険3→0、PNG実ダウンロード・512px不透明、JSON照合、正常PNG、不透明・偽PNG拒否、削除、初期化、390px横溢れなし、JS例外・HTTP通信0。環境のfile://制限のためHTML直接挿入で実施。最大8枚の負荷、他ブラウザ、実端末、実ユーザーは未検証。専用ブランチ788項目名と関連14件のREADME冒頭を確認。CropAnchorは複数比率のクロップ監査、GlyphRoute/GlyphDeltaはフォント監査。CSSレイヤー案は既存LayerPilot等との重複により不採用。全ソース網羅比較なし。
