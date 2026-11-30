# LayerPilot — CSSカスケードレイヤー変更監査
2026-11-30 / MVP / 追加依存なし

## 対象と選定理由
フロントエンド開発者、制作会社、デザインシステム保守担当。既存CSSのレイヤー化や順序変更で意図しない上書きが起きる課題に対応する。日本ではエビスコムの導入事例、Zennの移植記事があり、海外にも可視化・詳細度計算ツールがある。需要の存在を示す定性的な材料であり、市場規模や支払意思は未検証。
- 国内: https://www.ebisu.com/note/css-cascade-layers/ ; https://zenn.dev/ynghal/articles/c03e704e3cbd62
- 仕様解説: https://developer.mozilla.org/ja/docs/Learn_web_development/Core/Styling_basics/Cascade_layers
- 海外競合: https://bytemasher.org/css/specificity ; https://devtooleasy.com/css/cascade-layer-visualizer ; https://tools.devbrickstech.com/tools/css-cascade-layer-inventory

## 差別化仮説
単一順序の勝者表示や構造一覧に対して、変更前後の値/勝者差分と、目的値を満たす全順序の探索を一体化。目標未達、目標外の値変化、元順序からの逆転数の辞書式最小化により変更案の比較を支援する。競合全体に同種機能がないという主張ではない。既存332ディレクトリ名、cascade/specificity/CSS layerのコミット検索で直接重複なし（検索範囲内）。

## 使い方
index.html をブラウザで開く。前後のレイヤー名をカンマ区切りで同じ集合にする。宣言は `対象/プロパティ | レイヤー | normal/important | 0,1,0 | 値`、目標は `対象/プロパティ | 希望値` の1行1件。レイヤー外は `-`。比較を実行し、推奨順序の適用またはJSON保存を選択する。6レイヤー/720順序、300宣言まで。サンプルでは元の3値変化・2目標外変化を、推奨案で1値変化・0目標外変化に減らし目標を達成。

## テスト
`node test.cjs` 16/16合格（優先順位、同値勝者差、入力エラー、上限）。`python test_browser.py` Chromiumの実CSSと300ケース照合、UI操作、JSON取得、入力変更で結果無効化、HTML文字列非実行、390px横溢れなし、JS例外・外部HTTP要求0。環境のfile URL制限のため同一HTMLをset_contentで読み込んだ。Playwrightと/usr/bin/chromiumはテスト時のみ必要。実案件・別ブラウザは未検証。

## 制約・プライバシー
入力は既に一致する有効な宣言という前提。単一オリジン、平坦なレイヤー、固定ソース順のみ。生CSSやDOM解析、ネスト、インライン、@scope、継承、revert-layer、変数、アニメーション、実際の値の意味的同値判定は非対応。値は完全な文字列一致。個人情報や秘密情報は入力不要。送信・永続保存・外部APIなし。JSONは利用者が明示保存する。
