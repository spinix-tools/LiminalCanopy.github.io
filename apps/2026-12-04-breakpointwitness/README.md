# BreakpointWitness / ブレークポイント境界監査
2026-12-04 · v1.0 · 単独HTML、外部依存なし

## 対象と選定理由
Web制作会社、デザインシステム担当、フロントエンドQA。排他的な表示モードを設計する際、整数幅の実機検査では見逃し得る小数幅の穴や境界点の重複を監査する。国内のベクトル製品の2026-08-20の変更事例と、海外のCSS仕様が問題を明示する。市場規模・利用意向・収益性は未測定。
- 日本: https://www.vektor-inc.co.jp/product-update/change-break-point/
- 日本語仕様解説: https://developer.mozilla.org/ja/docs/Web/CSS/Guides/Media_queries/Using
- 海外仕様: https://drafts.csswg.org/mediaqueries-4/
- 海外競合: https://www.responsive-tester.app/ （複数ビューポートの実表示・検査）
- 海外競合: https://g3n-data.com/tools/viewport-size-checker/ （現在幅・クエリ生成）

## 差別化仮説・操作
index.htmlを開く。変更前後のルールを「名前,下限px,上限px,境界記号」で入力（* は無制限、[] は両端を含む、[) は上端を除く等）。各版60行、幅0〜10000px、小数3桁まで。全境界点と隣接する開区間に分割し、適用ルール集合を厳密比較する。幅は0.001pxの整数、確認幅は0.0005px単位で表現。全セルの表、穴/重複の絞り込み、帯図、JSON保存を実装。初期例では (767,768) の穴と {1024} の重複を検出し、変更後は両方0件。競合の全機能・独占性は未検証。

## テスト
node test.cjs: 500組の生成ケース・20,500確認幅を独立集合計算と照合、6不正入力、固定例、60+60行上限に合格。python test_browser.py: ChromiumでHTMLを直接読み込ませ、サンプル、フィルター、JSON実ダウンロード、旧結果無効化、異常入力、ラベルの非実行、390px幅、JS例外・HTTP要求0件を確認。file URLは管理環境の制限があるためset_contentを使用。

## 重複・制限
専用ブランチ430ディレクトリ名、LayerDelta・RangeRelay・VariantFence・SrcsetDietなどのREADMEを確認。壁紙裁断案はPhaseCut等と重なったため棄却し、破線案もDashCohortとの重複で棄却した。全ソース未照合。排他的な幅条件のみのモデルで、意図的な重複も表示する。CSS全文解析、カスケード、em/rem、他のメディア特性、描画・実機再現性、他ブラウザは対象外。登録、外部送信、永続保存、有料APIなし。
