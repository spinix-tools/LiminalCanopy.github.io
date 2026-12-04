# ServiceDay / GTFS運行日・便数チェック
2026-12-04 MVP。`index.html` をブラウザで開く。登録・外部依存・外部通信・個人情報収集・追加API課金なし。

## 対象・市場・選定理由
バス事業者、自治体の交通担当、GTFSデータ作成受託者。祝日・年末年始に通常ダイヤの削除と休日ダイヤの追加が必要な場合、片方を忘れると便数が変わる。国内外の仕様・検査ツールの存在が課題の定性的根拠。市場規模・検索数・支払意思は未測定。
- 国内: 日本バス情報協会 GTFS運行日チェッカー（運行区分別の日付表示） https://www.busdata.or.jp/tool/
- 国内: GTFS Semantic Diff（版間の路線・便数・時刻等比較、ローカルCLIもあり） https://diff.gtfs.jp/
- 国内: GTFS-JP運行日仕様 https://www.gtfs.jp/developpers-guide/format-reference.html
- 海外: MobilityData Canonical GTFS Schedule Validator（仕様適合検査） https://github.com/MobilityData/gtfs-validator
- 海外: GTFS Schedule reference https://gtfs.org/documentation/schedule/reference/

## 差別化仮説・操作
一般の仕様検査・版間差分とは別に、担当者が承認した日付×路線の最小・最大便数と実際の予定便数を照合する。通常曜日の便数、例外適用後の便数、運行区分ごとの根拠を表示する。ZIPを解凍し calendar.txt、calendar_dates.txt、trips.txt をファイル指定または貼り付け。期待値CSVは date,route_id,min,max（YYYYMMDD）。calendarとcalendar_datesの一方は空でも可。入力上限は各2百万文字、順に2000/20000/20000/500行。結果の絞り込みとJSON保存。サンプルでは4適合・1不適合・2要確認（12月31日の休日便追加のみで1便期待に対し4便）。競合に同等機能がないとは断定しない。まず架空の年末年始ダイヤで担当者による検証時間を比較する（未実施）。

## テスト
- `node test.cjs`: 固定5検証、拒否9件、300生成シナリオの独立trip行列挙との4,200日付・路線照合、20,000便境界に合格。
- `python test_browser.py`: Chromiumで同一HTMLを読み込み、サンプル、絞り込み、JSON実ダウンロード、入力変更時の結果無効化、不正日付、ファイル読込、入力HTML非実行、390px幅を確認。ページ例外・外部HTTP要求0。環境制限でfile URLは拒否されたためインライン読み込みで検証。

## 制限・重複確認
trips.txtの有効行数を数える（実運行・頻度ベース便・日付をまたぐ時刻・日本独自の休日ID推定・feed_info・stop_times等は対象外）。未知路線と観測期間外を要確認とし、ゼロ便の保証と区別する。入力範囲内でも完全性は保証しない。実GTFS・他ブラウザ・最大複合負荷・収益性は未検証。既存439ディレクトリ名、GTFS/calendar_dates/transit/ServiceDayのコミット検索（該当なし）を確認。深度合成案はFocusPatchと重複したため棄却。全ソースの照合は未実施。
