# GatherGuard / 折丁境界プランナー

2026-12-01 | オフライン HTML MVP

## 対象・選定理由
手製本、ZINE、同人誌、小規模出版の制作者。章を別折丁から開始し、分離したくない本文ページを維持しながら、章末白紙と折丁数を削減する。国内の冊子印刷の4ページ単位・とじ方向の制約と、海外の面付けツール群を需要の間接的な根拠とした。市場規模や支払意思は未検証。

- 日本: [ACCEA](https://ex.accea.co.jp/usersguide/about_data_nakatoji) — 中綴じの4ページ単位ととじ方向。[プリンパ](https://www.prinpa.net/print/fz/nakatoji/176) — 面付け・ページ数の注意。
- 海外: [SignaPrint](https://www.netflowers.co.jp/ios/signa-print/en-US/index.html) — PDF面付け、折丁サイズ、右左とじ。[Bookbinder's PDF Signature Maker](https://github.com/ChimeraTato/bookbinders-PDF-Signature-maker/blob/main/README.md) — 混合サイズ・白紙最適化。[Book Signature Lab](https://nrtechstudio.com/tools/book-signature-lab/) — 折丁計画と面付け。
- 差別化仮説: 混合サイズの最適化自体は既存。章境界の必須分割と特定本文境界の分割禁止を同時に扱い、固定最大サイズ案との比較・不成立診断を提供する。競合全機能を網羅的に調査したわけではない。

## 使用方法・仕様
index.html をブラウザで開く。章別ページ数、許可する折丁容量、分離禁止の本文通し番号、とじ方向を設定して計算。各章を新折丁から開始し、章末のみ白紙を許す。動的計画法で白紙総数、次いで折丁数を最小化する。同点は先に大きい容量を選ぶ。最大40章・2000本文ページ、4〜64ページ（4の倍数）。JSON出力と印刷に対応。サンプルは本文48ページ、白紙16→4、用紙16→13枚、折丁4組。分離禁止は同じ折丁に入れる条件であり見開き保証ではない。面付けは1枚を二つ折りするモデルの表裏左右番号（右とじは左右反転）。PDF処理、実印刷、プリンター反転設定、紙厚・クリープ、他の折り方は未検証・非対応。通信・入力保存・有料APIなし。

## テスト
`node test.cjs` — 全列挙参照400ケース、既知例・不成立・最大入力・左右面付け・不正入力6件に合格。`python test_browser.py` — Chromiumで初期表示、JSON実ダウンロード、旧結果無効化、不成立、右とじ、入力拒否、390px幅、JS例外・HTTP要求0件を確認（インライン読み込み）。印刷操作自体と実機製本は未検証。

重複確認: 直近の制作履歴および対象リポジトリのコミット検索（booklet, imposition, creep, 面付け）に該当なし。全ブランチの既存ソースの照合は未実施。
