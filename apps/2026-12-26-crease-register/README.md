# Crease Register — 表裏折り位置監査
2026-12-26 / MVP。index.htmlをブラウザで開く。通信・登録・外部依存なし。

## 対象・選定理由
小規模印刷所、DTP担当、パンフレット自作者。松尾印刷は巻三つ折りを最多注文と説明し、ラクスルは折位置・面付け誤りの防止を案内。海外Hopkins Printingも折り幅テンプレートを提供。Made Good Designsとvstd.ioはブラウザで折り幅・余白ガイドを作成する。市場規模・支払意思は未検証。
- 国内: https://www.matsuo-print.com/products/pamphlet/hold3/ ; https://raksul.com/guide/create-data/item/pamphlet/guide/
- 海外: https://www.hopkinsprinting.com/folding/ ; https://madegooddesigns.com/tools/brochure-maker/ ; https://vstd.io/tools/brochure-template
差別化仮説: 既存テンプレートの生成ではなく、任意の表裏指示マークと重要要素の距離を同一物理座標で照合し、共通安全区間・不成立理由を提示する。競合の全機能は未調査。

## 操作・モデル
幅、基準位置、表裏マーク、各許容差、重要要素の横区間を入力し照合。裏は天地を保った左右反転（x→幅−x）。0.1mm格子で基準・表・裏の許容範囲を交差させ、重要要素内部または指定距離未満の点を除外。境界は許可。候補の中で基準に最も近い点を推奨（同点なら左）。基準許容範囲が重なる場合は拒否。最大8折り線・100要素。JSON出力は整数0.1mm単位、印刷機能付き。初期例は第1折り線11/21点、第2折り線11/11点が安全。候補率は実際の成功確率ではない。紙厚・実際の機械誤差・天地反転・PDF読込・折り順・規格適合は非対応。印刷会社の指定と実際の試し折りを優先。

## テスト・重複監査
node test.cjs: 独立した全座標列挙500件、固定6・異常入力6合格。python test_browser.py: Chromiumで同一HTML直接読込、初期表示、JSONダウンロード、旧結果無効化、矛盾、異常値、復元、390px幅、外部HTTP通信・JS例外0を確認。実機印刷・他ブラウザ未検証。専用ブランチ786ディレクトリ名、関連README13件と直近案を確認。中綴じ余白・表裏印刷位置補正とは異なる。全既存ソースの網羅照合なし。追加API・有料サービス・個人情報収集なし。
