# CronEnvelope — バッチ負荷の変更監査
2026-11-30 / MVP / 日本語 / オフライン

## 対象・選定理由
SRE、社内IT、Web制作会社の定期バッチ保守担当。日本語の Kubernetes CronJob ガイドが同時実行制御を説明している。海外の CronKit は同時開始とずらし案、Cron Schedule Visualiser は実行時間付き重複、oh-my-utils は固定時間で容量監査を提供する。需要の兆候はあるが市場規模・収益性は未検証。
- https://v1-36.docs.kubernetes.io/ja/docs/tasks/job/automated-tasks-with-cron-jobs/
- https://cronkit.org/cron-overlap-checker
- https://github.com/therealscienta/schedule_visualizer
- https://bdyne.us/tools/cron-schedule-collision-audit/

## 差別化仮説・操作
単一の実行時間でなく最短・最長の両端を評価し、変更前後の悪化・改善区間を特定する。両端の負荷は各実行がすべて予定時刻に開始し、指定した時間内に終了するというモデルでの厳密な上下限。確実超過・可能性のみ・上限内を分ける。レビュー時の不確実性を可視化することで差別化を狙う。
index.html をブラウザで開く。各行に「名前 | 最短分 | 最長分 | 旧cron | 新cron（省略可だが区切りは必要）」を記入。最大20ジョブ・7日・各1440分。UTC固定・数値5フィールド、日/曜日OR（両方制限時）、日/曜日の*ステップは非対応。期間前に始まった実行も含む。半開区間で分単位評価。1実行1枠。JSONには全分の上下限と全変化区間を収録。遅延、排他、リトライ、DST、実測負荷は扱わない。入力送信・外部API・有料サービスなし。秘密情報・個人情報は入力不要。

## 検証
`node test.cjs`: 固定17件、独立逐次計算300ケース合格（最大20ジョブ・7日も確認）。サンプルは可能性のみ240→0分、確実超過0→0分、最大同時実行2→1、改善24区間。`python test_browser.py`: Chromiumで入力、結果、JSON実ダウンロード、不正入力、結果無効化、HTML非実行、390px表示、JS例外/外部HTTP要求なしを確認。ブラウザはHTMLインライン読み込み。実運用との照合は未実施。

## 重複確認
専用ブランチの333アプリ名とコミット検索 cron / CronEnvelope / scheduled job（各0件）を確認。確認範囲で直接重複なし。全アプリ本文の精査は未実施。
