# LicenseFork / ライセンス選択監査
2026-12-11 · MVP · 日本語UI · 外部依存なし

## 対象と選定理由
小規模開発チーム、OSS管理担当、調達QA。経産省のSBOM手引改訂（2024-08-29）とIPAのOSS評価資料は管理需要の傍証。PythonパッケージのLicense-ExpressionもSPDX式を採用。市場規模や支払意思は未検証。
- 国内: https://www.meti.go.jp/press/2024/08/20240829001/20240829001.html
- 国内: https://www.ipa.go.jp/digital/kaihatsu/oss/learn/guidebook-biases-to-oss/quality.html
- 海外: https://packaging.python.org/en/latest/specifications/license-expression/
- 競合: https://oss-review-toolkit.org/ort/docs/configuration/ort-yml （ORTは既にライセンス選択・ポリシー管理を提供）
- 競合: https://tools.spdx.org/app/check_license/ （条文照合）、https://interoperable-europe.ec.europa.eu/collection/eupl/solution/licensing-assistant （ライセンス比較・互換性検査）
- 構文参考: https://github.com/spdx/spdx-spec/blob/develop/docs/annexes/spdx-license-expressions.md
差別化仮説: スキャンや法的判断ではなく、既存の式と二つの許可表を貼るだけで、総合判定が同じでも失う選択肢を列挙する独立検算。英語化やCI連携は将来仮説。既存専用ブランチ593項目の名称を確認したが、全ソース比較は未実施。

## 使い方
index.htmlをブラウザで開く。部品IDと式をタブ区切りで入力し、現行・改定ポリシーを各行 `allow MIT` / `deny GPL-3.0-only` などで記入。比較、フィルタ、詳細展開、JSON保存。サンプル5部品ではB許可案あり2件、許可案喪失2件、総合判定変化1件。

## モデルと限界
大文字AND/OR/WITH、括弧、識別子、+の部分構文。AND優先。選択肢は異なる識別単位の集合として重複排除（論理的に冗長な上位集合は残す）。WITH付きと+付きは別の完全一致キー。未登録、NONE、NOASSERTIONは要確認。全識別子許可の案が一つでもあれば許可案あり、なければ拒否を含まない案があると要確認、その他は全案拒否。100部品・式150トークン・中間展開1024案・合計20000案まで。SPDX登録リスト、完全な規格構文、実際の選択権、法的互換性、配布義務、依存関係、SBOM取込は検証対象外。秘密情報を入力しないこと。外部通信・入力の永続保存なし。

## テスト
`node test.cjs`: 固定・不正入力・100部品・1024案・独立論理評価1000件に合格。`python test_browser.py`: Chromiumでサンプル、絞り込み、詳細、JSON保存、入力変更、リセット、390px幅、例外・HTTP要求ゼロを確認。file URLは環境ポリシーで拒否されHTML直接読込で代替。他ブラウザ・実SBOM・利用者検証は未実施。
