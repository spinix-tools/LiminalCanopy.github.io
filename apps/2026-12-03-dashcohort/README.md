# DashCohort / 破線の統一設計 v1.0
2026-12-03 / HTML単体・外部依存なし。index.htmlをブラウザで開く。

## 対象・選定理由
UIデザイナー、SVGアイコン制作者、フロントエンド開発者。複数の閉輪郭で同じ破線周期を使うと、周長が周期の整数倍でない場合に継ぎ目が不均一になる。日本語のSVG解説、海外のIllustratorの角・端点調整、Pixelquilの単一図形の閉じ目調整は需要の定性的傍証。市場規模、検索量、支払意思は未測定。
- 国内向け: https://developer.mozilla.org/ja/docs/Web/SVG/Reference/Attribute/stroke-dasharray
- 国内: https://shanabrian.com/web/svg/style-stroke-dasharray.php
- 海外: https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-dotted-or-dashed-lines.html
- 競合: https://pixelquil.com/svg-tools/dashed-border-path-generator/

## 差別化仮説・操作
単一輪郭の調整に加え、最大30輪郭を一括で設計。希望ダッシュ・ギャップ比率を維持し、各周長を整数周期で分割する。希望周期の指定調整範囲内で0.1刻みと両端・希望値を探索し、共通目標からの最大相対差、平均差、希望周期との距離の順に最小化（数値比較許容差1e-12）。各輪郭1〜2000周期、周長1〜100000、ダッシュ・ギャップ各0.1〜100。各輪郭のSVG属性・JSON・円模式図SVGを出力する。元希望との差も別表示。既存393ディレクトリ名、dasharray/dashed/破線のコミット検索を確認し直接重複なし。全ソースは未照合。競合の全機能は未検証。

## 検証結果・限界
node test.cjs：周期数の全探索500件、候補グリッドの独立全探索100件、7不正入力、閉じ目と比率の照合に合格。python test_browser.py：Chromium実HTML、JSON/SVGダウンロード、入力変更時の無効化、HTML非実行、許容差判定、390px横溢れなし、外部HTTP要求・JS例外0件。初期例4輪郭は希望周期12、固定時最大差4.63%、共通目標10.4で最大差1.44%。元希望周期に対する差は約12〜14%。
単一閉サブパス、butt端、変形・pathLength補正なしを想定。角との整列、実輪郭の自動測定、描画精度、他ブラウザ・file URL起動、実案件・収益性は未検証。有限候補集合内の最適化であり連続最適化ではない。入力は外部送信・永続保存しない。API・有料サービスなし。
