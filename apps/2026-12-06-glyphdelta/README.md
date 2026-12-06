# GlyphDelta / フォント更新監査
2026-12-06 | MVP | 登録不要・オフライン

## 対象・選定理由
Web制作、ゲーム翻訳、DTP担当者。フォント置換やサブセット更新で、以前表示できた文字が欠落したり代替書体に移ったりする問題を扱う。国内外に収録文字確認製品が存在するが、利用者数・売上・支払意思は未調査。
- 国内: [LIBRA Works](https://tools.itlibra.com/ja/font-studio)、[青猫TOOLS](https://aoneko-tools.com/font-file-preview/)
- 海外: [Sobolsoft Font Glyph Coverage Checker](https://www.sobolsoft.com/fontglyphcoverage/)、[GlyphProof](https://quietbyte-lab.itch.io/glyphproof)（掲載価格$4.99以上）
- 差別化仮説: 単一構成の収録率でなく、更新前後の主・代替書体の順位を比較し、新規欠落・代替移行・回復を区別する。競合全機能は未比較。既存作との重複は会話内の作品およびGitHubコミット検索（font / glyph / フォント、各0件）を確認した範囲のみ。

## 操作
index.htmlをブラウザで開く。架空サンプルで試すか、前後の主書体（必須）、代替書体（任意）を選び、対象文を入力して比較する。変更のみ・欠落等の絞込、全結果のCSV保存が可能。CSVの順位0は主、1は代替、-1は欠落。データ送信・永続保存・外部APIなし。

## 制限
TTF/OTF（単一sfnt、各30MB）、Unicode cmap 4/12を一つ選択（12優先、同形式はWindows優先）。glyph ID 0およびmaxpの範囲外を未収録扱い。仕様: https://learn.microsoft.com/en-us/typography/opentype/spec/cmap 。結合文字・制御文字・異体字セレクタ等は要確認として別分類。文字の実描画、字形、合字、IVS、CSS unicode-range、TTC/WOFF、フォントライセンスは判定しない。異体字セレクタの警告はコードポイント単位であり、組合せの成立判定ではない。フォント自体は同梱しない。

## テスト
`python test_fonts.py`（Node.js、fontTools、指定のローカルフォント3種）: 固定10検査と独立fontTools照合11,258件に合格。`python test_browser.py`（Playwright、システムChromium）: 実HTMLの架空例、フィルタ、CSV実保存、編集時無効化、ファイル未選択、実TTF/OTF、不正フォント、リセット、390px幅、外部HTTP要求/JS例外0件に合格。HTMLはset_contentで読み込んだ。実際の和文フォント、file URL、他ブラウザ、最大入力負荷、全形式の不正フォントは未検証。
