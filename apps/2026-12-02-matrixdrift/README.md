# MatrixDrift / CI構成差分ラボ v1.0
2026-12-02。index.html をブラウザで開く（依存・外部API・登録なし）。

## 対象・選定理由・差別化仮説
CIを管理する開発者、QA、OSSメンテナー。GitHub Actionsのmatrix変更では総ジョブ数が同じでも必要なOS/バージョンの組が消えたり、追加パラメータが変わったりする。国内需要の間接証拠は[日本語公式解説](https://docs.github.com/ja/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations)。海外競合は[compiler.dev](https://compiler.dev/tools/github-actions-matrix-expander)（展開・件数・時間推定）、[Yoryantra](https://yoryantra.com/tools/github-actions-matrix-builder)（構成生成）、[Happytails](https://happytails.ai/en/developer-tools/ci-matrix-expander/)（展開・由来追跡）。本作は旧新の展開結果を任意の識別軸で比較し、消失・追加・同軸構成変更を区別する。件数が同じ変更のレビューを支援。競合の全機能・市場規模・検索量・支払意思は未検証。380アプリ名と関連5 READMEを確認し直接の重複なし（全ソース未照合）。

## 操作・制限
matrixの中身をJSONで2つ入力、比較軸をカンマで指定、計算。絞り込み、前後交換、JSON出力。基底直積→exclude→includeの順。includeは残存する元の基底値と矛盾しない組に適用し、追加値は後勝ち。独立追加行は後続includeで拡張しない。比較は型付き完全一致、欠落とnullを区別、完全一致行の多重集合差を取る（変更行の個別対応は仮定しない）。初期例は4→4ジョブ、消失1・追加1・同軸変更2・一致1。最大12軸・4096基底行・各128規則・入力10万文字。256ジョブ超を警告。静的なスカラーのみ、型付き完全一致モデル。YAML・動的式・オブジェクト値・実GitHubの全挙動・CI実行は対象外。JSON.parseの重複キー後勝ち・数値丸めに注意。秘密情報や個人情報を入力しないこと。参照仕様: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax

## 検証
- `node test.cjs`: 独立参照との比較500ケース、展開300ケース、固定展開5例（公式fruit例を含む）、不正matrix7例、重複・欠落/null・型差を検証し合格。
- `python test_browser.py`: Playwright/Chromiumで初期結果、JSON実ダウンロード、絞込、交換、不正入力、旧結果無効化、HTML非実行、390px幅を検証し合格。JS例外・HTTP(S)要求0件。HTMLインライン読込で検証、実GitHub Actionsは未実行。
