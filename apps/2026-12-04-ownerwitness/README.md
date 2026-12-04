# OwnerWitness — CODEOWNERS 変更監査 / MVP
2026-12-04 | 日本語 | 単独HTML・オフライン

## 対象・選定理由
モノリポ管理者、開発チーム、コードレビュー運用担当。国内の実務記事（2024-04-02）は担当別レビュー割当の過不足を報告。GitHub公式資料は最後の一致が優先され、複数オーナーのうちいずれかの承認で足りると説明。海外には単体テスターだけでなく差分CLIもあり、需要の間接証拠とした。市場規模・支払意思は未測定。
- 日本: https://zenn.dev/bicstone/articles/code-owners-github ; https://docs.github.com/ja/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- 海外競合: https://compiler.dev/tools/codeowners-generator ; https://stevenli-phoenix.github.io/toolbox/codeowners.html ; https://pypi.org/project/codeowners-diff/ ; https://pkg.go.dev/github.com/jordonpeterson/codeowners-tool@v1.0.1/internal/verify

## 差別化仮説
単なる担当変更の検出だけでなく、ファイルごとに許可チーム集合を指定し、許可外の代替承認候補・空の所有者・根拠ルール・一致するが採用されない規則を一画面で比較する。登録不要のブラウザ事前レビューに特化。既存CLIにも所有者差分・変更範囲の検査があり、独占性は未確認。435ディレクトリ名、関連3 README、CODEOWNERS/ownership のコミット検索で直接重複なし。IgnoreGate は gitignore の除外監査で別対象。全ソース未照合。

## 起動・仕様
index.html を開く。前後ルール、同一ファイル集合、任意のファイル別許可チームを入力し監査。差分フィルタ、前後交換、JSON保存。サンプル6ファイル中4件変更、1件新規所有者なし、3件ポリシー不適合（すべて新規）。許可集合に対して所有者が非空かつ全候補が許可内であれば適合。全員承認や実際の承認可能性を保証しない。ルール別の採用なしは入力集合内に限る。所有者不変の根拠変更はパターン文字列で比較（行番号移動を除く）。

## 検証
node test.cjs: 15パターン例、固定6アサーション、不正入力5例、独立した逆順検索との生成7200判定（300試行、ルートリテラルと*のみ）、最大100ルール×1000パスに合格。python test_browser.py: Chromiumでサンプル、絞り込み、JSON実ダウンロード、前後交換、旧結果無効化、未対応拒否、390px幅を確認。ページ例外・外部HTTP要求0件。同一HTMLをインライン読み込み。Python Playwrightと/usr/bin/chromiumが必要。

## 制約
GitHub CODEOWNERSの限定構文（画面内一覧）、ASCIIパス、各100ルール・1000ファイル、チーム記号のみ（大文字小文字を正規化）、パスは大文字小文字区別。未対応構文は全体拒否。GitHub実サービスとの照合、ユーザー・メール所有者、一般glob、権限、チーム所属、ブランチ保護、実PR、未入力パス、他ブラウザは対象外・未検証。実名・秘密情報は入力しないこと。登録・外部通信・永続保存・追加API課金なし。JSONは手動保存。
