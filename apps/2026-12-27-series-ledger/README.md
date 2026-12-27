# Series Ledger — 定例予定の版間監査
2026-12-27 / MVP 1.0 / 単一HTML。index.htmlをブラウザで開く。

対象：学校・教室の予定表管理者、イベント運営、カレンダー移行QA。国内の繰り返しICS生成ツール ainew.jp と Garoon の過去の書出し不具合、海外の Recurrence Validator、Sobolsoft のインポート前プレビューから関連課題を確認。市場規模・購入意向は未測定。
- https://ainew.jp/ics-recurring
- https://kb.cybozu.support/article/30692/
- https://calendr.events/tools/fix/recurrence-validator
- https://www.sobolsoft.com/preview-repeating-calendar-invitations-before-importing/
- https://icalendar.org/iCalendar-RFC-5545/3-8-4-4-recurrence-id.html

差別化仮説：単体の生成・検証ではなく、同一UIDの2版で元の発生日を鍵に、移動・取消・復活・枠追加/消失を区別し、新版で異なる枠が同日に集まる箇所を可視化。専用ブランチ806項目の名称と関連7 README冒頭を確認。WeekAnchor（定例会議の時差比較）、ServiceDay（GTFS便数）、RepeatProof（編み図）とは異なる。全コード・競合全機能は未照合。

操作：旧新版のICSを貼り付け比較、変更/同日重複で絞り込み、JSON保存。初期例は5枠、移動・復活・取消各1枠、同日重複1日。データはブラウザ内のみ、保存は明示操作のみ。外部通信・依存・課金なし。

制約：単一UIDの終日開始日、DAILY/WEEKLY（DTSTARTと同じ曜日）、COUNT 1〜366、INTERVAL 1〜52、EXDATEと単発RECURRENCE-ID。1900〜2200年。DTEND、日時、BYDAY、UNTIL、RDATE、RANGE、複数系列、EXDATEと例外の重複等は非対応。完全なRFCバリデータではなく、入力の構造・メタデータの一部は検査しない。期間・リソースの競合や実カレンダーへの登録は対象外。同日重複は不具合とは限らない。

テスト：Node.js 375 assertions（COUNT 1〜366と固定・拒否9件）合格。ChromiumのHTML直接読み込み（file://は環境ポリシーで拒否）、初期例、2種フィルタ、JSON実ダウンロード、入力変更による結果無効化、不正入力、例の再読込、390px横溢れなし、HTTP通信・JS例外なしを確認。他ブラウザ・実際のカレンダー出力は未検証。
