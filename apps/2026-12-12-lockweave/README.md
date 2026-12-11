# LockWeave / ロック順序検算 v1.0
2026-12-12。`index.html` をブラウザで開く。登録・外部API・通信・課金・入力の永続保存なし。

## 対象・選定理由
日本・海外のDB開発者、コードレビュー担当、技術研修。国内のMySQLバッチ障害記事（2026-04-09）や日本語公式資料、PostgreSQLの公式資料はロック順序・競合の実務上の問題を示す。市場規模や支払意思の証明ではない。
- https://zenn.dev/kyamadee/articles/1e7c67f9ed9fb3
- https://dev.mysql.com/doc/refman/8.0/ja/innodb-deadlocks-handling.html
- https://www.postgresql.org/docs/current/explicit-locking.html

## 競合・差別化仮説
Culprit Explain（https://explain.culpritsql.com/ja/deadlock/）とDataHacks（https://datahacks.dev/tools/database-deadlock-explainer）はログ解析、Optimal Lab（https://www.optimallab.dev/tracks/databases/db-deadlocks）は対話型教材。任意の抽象取得順を入力し、到達可能な状態の網羅探索と最短の循環待ち証拠の再生、ID昇順案の再検査に絞る。単一の実行例だけでは安全性を示せないこと、順序の静的な循環が共通先行ロックで到達不能になることを区別する。競合全機能・市場規模・支払意思は未検証。専用ブランチ618項目名、関連7 README、deadlock/デッドロック/LockWeaveのコミット検索を確認。PatchHandoffはDMX移行で対象が異なる。全ソース比較は未実施。

## 操作・モデル
1行1トランザクション、空白区切り資源ID。2〜5行、各1〜6個の異なる資源。排他・固定順・コミットまで全保持。BFSで取得済み接頭辞と完了状態を探索。待ち辺が循環する状態で停止し最短の成功操作列を復元（実際の待機要求は続けて発行可能）。循環がない場合は全探索を完了。ID昇順は仮想案で業務上の妥当性は未判定。共有、昇格、範囲、暗黙ロック、実SQL、タイムアウト、実DBの実行計画は対象外。実データは入力しない。JSON出力。安全側でも実DBの保証ではない。

## 検証
`node test.cjs`：独立再帰探索729ケース、最短証拠と再生・昇順案、固定2件、異常6件、最大32768状態を合格。`python test_browser.py`：Chromium（HTML直接読み込み）、再生・3者循環・共通ゲート・昇順・JSON実保存・入力変更時の無効化・不正入力・390px幅を合格、JS例外/HTTP要求各0。実DB・他ブラウザ・印刷・利用者評価は未実施。次はコードレビューでの検出時間と誤解の有無を検証する。
