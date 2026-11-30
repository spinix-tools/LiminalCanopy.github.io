# SrcsetDiet — 画像配信候補の最適化 (2026-12-01)

## 対象・選定理由
EC、CMS、Web制作の開発者。複数サイズの画像は転送量を抑える一方、生成・管理する候補数が増える。日本語圏の技術資料と海外の競合が示す実務課題であり、需要規模・支払意思は未検証。
- 国内向け資料: https://web.dev/articles/serve-responsive-images?hl=ja
- 海外の選択予測: https://toolsorcerer.com/responsive_image_sizes_tester
- 海外の直接競合: https://cloudinary.com/documentation/responsive_html （Responsive Breakpoint Generator）

## 差別化仮説
Cloudinary等の画像生成・バイト差ベースの候補選定に対し、既存画像の幅と実測bytes、表示幅×DPR×閲覧重みを入力し、候補数制約と全条件の最低解像度比を満たす加重平均転送量の最小集合を厳密に探索する。候補数別の最適値を比較でき、画像そのものやアクセスログの提出は不要。独自性・市場性は仮説。

## 使い方・仕様
index.html をブラウザで開く。画像候補は「幅px,bytes」、シナリオは「CSS表示幅px,DPR,重み」の1行1組。最大16候補・40条件。候補集合を全列挙し、必要幅以上の最小幅、なければ最大幅を選ぶモデル。加重総bytesを最小化し、同値なら候補数を最小化。最低解像度比は全条件に適用。JSON保存・印刷に対応。

## 検証
- `node test.cjs`: 独立再帰列挙との500ケース比較、6固定検査（最大16候補・40条件含む）合格。サンプルの旧55.35 KB、3候補最適62.10 KB（960/1280/1600px）、5候補で55.35 KB。候補削減に伴う転送量増加を可視化。
- `python test_browser.py`: Chromiumで編集・再計算・JSONダウンロード・エラー・実行不能・390px表示、JS例外・外部HTTP要求0を確認。環境制限でfile://が拒否されたため同じHTMLをset_contentで読み込んだ。
- 既存346アプリのディレクトリ名、srcset / responsive image / breakpoint のコミット検索を確認。直接の重複なし（全README未照合）。

## 限界
実ブラウザ選択、キャッシュ、通信、画像圧縮、視覚品質、実利用者の分布、採算性は未検証。KB=1000 bytes。入力は端末内だけで処理し、外部API、課金、追跡、個人情報収集なし。
