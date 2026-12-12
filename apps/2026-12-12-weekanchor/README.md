# WeekAnchor — 定例会議の時刻固定方式
2026-12-12 / MVP / 日本語。index.html をブラウザで開くだけ。初回UTC日時、週数、会議時間、地域別勤務時間を入力し、全固定方式を比較する。JSON保存可。

## 対象・選定理由・差別化仮説
海外拠点のある日本企業、分散開発チーム、国際共同研究。ITコーディネータ協会は東京・NYの週次会議の負担を具体的に指摘。Google Calendar、Plainkit、TimeNowHub、TimeFairなど既存競合があり、単なる時差計算や複数週比較は新規性ではない。初回の実時刻を完全に固定して、UTC固定と各参加地域の現地時刻固定を比較し、地域別累計の最大値と合計、週別の変化を明示する点で差別化を仮説化。実利用・市場規模・支払意思・競合全機能は未検証。
- https://www.itc.or.jp/society/activity/mail/NewYork-03.html
- https://support.google.com/calendar/answer/37064?hl=ja
- https://tools.motty.jp/ja/overlap/
- https://timenowhub.com/tools/meeting-planner
- https://timefair.usefulweb.site/
重複確認：今回の履歴とWeekAnchor、DST、time zone、recurring meetingのコミット検索（各0件）。apps一覧取得失敗のため全作品・全コード照合は未完了。

## 仕様・制限
最大6地域、26週、1〜120分、2000〜2098年の初回。月〜金・日内勤務時間、1分単位で範囲外を計数。未成立回数、最大地域累計、合計の順で比較。夏時間で存在しない時刻は未成立、重複時刻は早いUTC（初回は指定時刻を保持）。現地時刻解決は前後36時間の6時間刻みのオフセット候補を照合するため、極端に短いオフセット状態の網羅性は未保証。ブラウザのIntlデータに依存。祝日、夜勤、個人予定、時刻の最適探索、カレンダー登録、実際の公平性は対象外。外部送信・登録・API依存なし。

## テスト
node test.cjs：固定9件、サンプル複数アサーション、異常入力6件合格。NYの春の欠落・秋の重複、Lord Howeの30分重複、Kathmanduの45分差を確認。別途最大6地域×26週×120分を実行成功。
python test_browser.py：ChromiumでHTML直接注入（file URLは管理制限で失敗）、固定方式変更、JSON実保存、入力変更・不正入力、欠落表示、リセット、390px横溢れなし、JS例外・HTTP要求0件を確認。他ブラウザ・全世界のタイムゾーン規則は未検証。
サンプル：2027-03-01 14:00 UTCから8週、東京08〜23時、NY・ロンドン09〜18時、60分。勤務外延べ分数はNY固定120、ロンドン固定240、東京・UTC固定480。すべて初回UTC同一。架空の条件であり実チームの負担削減の証拠ではない。
