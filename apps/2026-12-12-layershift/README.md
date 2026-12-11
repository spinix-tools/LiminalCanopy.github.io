# LayerShift — CSSレイヤー移行検査 / 2026-12-12

## 対象と市場仮説
フロントエンド開発者、デザインシステム保守担当、CSS教材制作者。既存のCSSを@layerへ移行する際、優先順位の変更による回帰を事前に確認する用途。日本語の解説記事（2026-03-19、2025-05-15）が具体的な上書き問題を扱い、海外のState of CSS 2025でもCascade Layersが新機能の自由回答に66件登場した。需要の兆候であり、販売規模や支払意思の実測ではない。

- 国内: https://zenn.dev/hina_dev/articles/css-cascade-layer-basics / https://zenn.dev/hoshito/articles/c613cac2580229
- 海外: https://2025.stateofcss.com/en-US/usage/ / https://web.dev/blog/state-of-css-html-2024
- 競合: https://jvinhit.github.io/tools/css-specificity-demo/ （単一ターゲットのレイヤー可視化）、https://specifi.hipuku.dev/ （詳細度比較）、https://learn.microsoft.com/microsoft-edge/devtools/css/reference （実ページのレイヤー検査）。
- 仕様参照: https://developer.mozilla.org/ja/docs/Learn_web_development/Core/Styling_basics/Cascade_layers
- 差別化: 同じ宣言と複数の対象を固定しA/B順序を比較。色が変わらない勝者交代も分離し、Bの隣接交換候補をAからの変更数で比較する。類似機能が存在しないとは断定しない。

## 起動・操作
index.html をブラウザーで開く（依存なし）。A/Bのレイヤー順、宣言行、対象行を編集して比較。詳細で強弱順と勝者の決定軸を確認。隣接交換候補を適用でき、JSONを保存できる。初期例は5対象、色変更2・勝者交代3（同色1）。入力は架空データ推奨。入力データは外部送信・永続化しない。

## 仕様・制約
1〜6個の平坦な名前付きレイヤー（A/Bの集合同一）、最大60宣言・30対象。author stylesheetの直接指定color、6桁16進色、単一複合セレクター（タグ、*、ID、class）、normal/importantのみ。比較キーは重要度→レイヤー順位（importantで逆転）→詳細度→出現順。未指定は宣言なしであり計算色ではない。インライン、継承、属性/擬似/結合子、入れ子、@scope、revert-layer、実CSSの解析・書換えは非対応。隣接交換の局所探索であり最適順序の証明ではない。

## 検証
python test.py（Python 3 + playwright + Chromium）。Chromium実CSSの計算色との独立照合1,000/1,000（200生成条件×5対象）、異常入力8/8、初期例、候補適用、JSON実ダウンロード、リセット、60×30境界、390px横溢れ、JS例外/HTTP要求0件。HTML直接読み込みで実施。他ブラウザー・実案件・収益性は未検証。

## 重複防止
hourly-app-labのapps既存620項目の名称を確認。cascade / specificity / LayerShiftのコミット検索は該当なし。全ソースの網羅比較ではない。
