# FontBudget / フォント構成の容量最適化
2026-12-04 | MVP | 日本語UI

## 対象・選定理由
ゲームのローカライズ担当、小規模Web制作者、電子出版の制作者。実際に使用する文字を収録するフォントの組合せを選び、同梱するファイル容量または本数を抑える。日本語の異体字・欧文記号などの不足を別途発見できる。需要の規模、購入意欲は未測定。

## 市場と差別化仮説
- 国内: [LIBRA Works](https://tools.itlibra.com/ja/font-studio) は収録文字の比較・サブセット化、[青猫TOOLS](https://aoneko-tools.com/font-file-preview/) は文字の欠落検査。
- 海外: [GlyphProof](https://quietbyte-lab.itch.io/glyphproof) は複数フォントのフォールバック検査（掲載価格 $4.99〜）、[Sobolsoft](https://www.sobolsoft.com/fontglyphcoverage/) は割当レポートを提供。直接競合があり、独占性は未確認。
- 本作は主フォントを固定し、全候補の収録可能文字の和集合を維持する最小容量（または最少本数）の部分集合を厳密に選ぶ。候補の比較だけでなく不要ファイルの選定に特化する。検索需要と実利用価値は今後検証。
- 仕様参照: [OpenType cmap](https://learn.microsoft.com/ja-jp/typography/opentype/spec/cmap)。
- 重複確認: 対話内の既存案とGitHubコミット検索（font/glyph/fallback）で直接重複なし。apps一覧はディレクトリ取得非対応につき全件照合していない。

## 使用法
index.html をブラウザで開く。初期値は架空のデータ。TTF/OTF を選択（最大12ファイル・合計64 MiB）、文章を入力（最大50,000 UTF-16コード単位・4,096種類）、主フォントと優先順位を指定して計算。文字ごとの担当・未収録・容量を確認し、JSONを保存。ネットワーク・API・登録・永続保存なし。

## 検証
- node test.cjs: 独立再帰列挙との500例照合、3不正入力チェック合格。
- python test_browser.py（Playwright, Chromium, fontTools が必要）: 合成TTF 2本の cmap を fontTools と458件照合。実ファイル選択、優先順位変更、結果無効化、JSON保存と内容確認、破損ファイル拒否、390px幅、JS例外・外部HTTP要求ゼロ。file URLは環境管理制限で失敗したため、同一HTMLを set_content で読み込んで検証。
- 架空例: 全候補1,230 KiB、容量優先330 KiB（3本）、本数優先1,000 KiB（2本）。いずれも12種類中11種類を収録、絵文字1種類は全候補に未収録。

## 制限
cmap 4/12のうち優先順位で選択したUnicodeサブテーブル1つを検査。空白（Unicode whitespace）、制御/書式文字、異体字セレクタを除外。合字、結合字形、絵文字シーケンス、字形品質、ライセンス、フォントの完全な妥当性は検証しない。TTC/WOFF/WOFF2非対応。容量はファイル全体であり圧縮配信・サブセット後のサイズではない。OTF実標本、最大規模、他ブラウザ、実ユーザー評価は未検証。実際の描画品質・配信サイズを保証しない。
