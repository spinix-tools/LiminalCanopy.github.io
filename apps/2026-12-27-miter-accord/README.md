# Miter Accord — SVG共通マイター制限の逆算
2026-12-27 · MVP v1.0 · index.htmlをブラウザで開く。依存・登録・通信なし。

## 対象・選定理由・市場
SVGアイコン制作者、デザインシステム担当者、フロントエンド開発者。日本語のMDNとInkscape解説では鋭角の突出とベベルへの切替を扱う。海外のVector Corner and Join Inspectorは単一形状の角を計測し、複数接合をプレビューする。機能需要の間接証拠であって、市場規模・利用者数・支払意思は未測定。
- 日本語: https://developer.mozilla.org/ja/docs/Web/SVG/Reference/Attribute/stroke-miterlimit
- 国内の解説: https://note.com/inkscape_memo/n/na0f4b4f05aac
- 海外競合: https://www.toolsorcerer.com/vector_corner_and_join_inspector
- 仕様: https://www.w3.org/TR/SVG/latest/painting.html

## 差別化仮説・操作
単一パスの検査ではなく、異なる角・線幅・維持/切落し要件から共通トークンの許容範囲を逆算し、矛盾時は上下限を決める角を提示する。競合の全機能は未確認。1行1角（名称,内角,線幅,keep/bevel/any,最大マイター先端距離または-）、最大200行。現在値に最も近い成立値を1〜100、0.01刻みで選ぶ。比率R=1/sin(θ/2)、先端距離=線幅×R/2。上限を超えるマイターは禁止。ベベル自体の外接寸法は制約しない。境界の浮動小数点誤差に対しceil前に1e-8 tick、距離比較に1e-9の許容を採用。SVGプレビューは先頭6件の対称V字、全角の判定・CSS・JSONを出力。初期例: 共通2.00〜2.61、提案2.61、現在4.00。矛盾例あり。

## 検証・限界・重複
Nodeで300生成データセットを独立した全9,901候補探索と照合、サンプル・矛盾・7不正入力・200/201行境界に合格。ChromiumでHTML直接読込、SVG属性、JSON実保存、入力変更時の無効化、不正入力、HTML文字列非実行、390px幅、JS例外/外部HTTP要求0を確認。file URLは環境制限で起動できず。実描画の画素比較、他ブラウザ、実務利用は未検証。SVGファイル自動解析、曲線、変形、隣接線との干渉、クリッピング、知覚評価は対象外。専用ブランチ799項目名と関連READMEを確認。FoldTrace/MonoMargin/RadiusGuard等と重なる候補は不採用、DashCohortは破線、RadiusGuardは角丸縮小、Icon Cohortはアイコン安全域。本作はマイター制限の共通範囲。全既存ソースは未比較。追加API課金、有料サービス、個人情報収集なし。
