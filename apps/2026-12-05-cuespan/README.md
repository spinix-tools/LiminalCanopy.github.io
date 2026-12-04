# CueSpan — 字幕表示区間の比較 / Subtitle occupancy audit
2026-12-05 / MVP v1.0

## 対象・選定理由
動画編集者、翻訳字幕制作者、納品検品担当者。字幕の分割・結合で番号がずれても、表示される時間帯の差を直接検出する。国内では [字幕セーフ](https://booth.pm/ja/items/9291618) が本文脱落比較を、[サクプラ](https://www.norops.jp/tools/subtitle-timing-fixer) が時刻検査を提供。海外では [SubtitleWise](https://www.subtitlewise.com/subtitle-diff) が番号順、[CompareTexts](https://comparetexts.net/tools/subtitle-compare/) が時刻順のキュー対応を提供。[Netflix timing guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines) も再分割・結合に言及する（本作はNetflix納品規格の検証器ではない）。調査日 2026-12-05。需要は間接証拠、売上・市場規模は未検証。

## 差別化仮説・使い方
index.htmlをブラウザで開き、UTF-8 SRTを2本読み込みまたは貼り付け、比較。任意のB時刻移動と確認閾値を設定し、全差分をCSVに保存できる。キュー対応ではなく半開区間の和集合を掃引し、共通・片方のみ・各トラック内の重複時間を算出。閾値未満も保存。本文は比較・出力しない。Aのみは翻訳欠落の確定ではなく、両方表示も翻訳一致を意味しない。サンプル：共通8.8秒、Aのみ1.2秒、Bのみ1.0秒、250ms以上の差分2件。最大各5,000キュー、99:59:59.999まで、標準的な番号付きSRTのみ。非標準時刻、VTT、動画・音声同期、字幕位置、意味の検証は対象外。外部依存・通信・保存用サーバーなし。個人情報を含まないデータを使用すること。

## 検証
`node test.cjs`：500生成ケースを独立1ms刻み参照実装と照合、固定・異常・上限12検証合格。`python test_browser.py`：システムChromiumでサンプル、CSV実保存、入力変更、異常入力、ファイル読込、390px表示を検査。JS例外・HTTP要求0件。file URLは環境管理制限で拒否されたためset_contentで検証。他ブラウザ・実業務・市場受容は未検証。既存作品は会話履歴とGitHubコミット検索（subtitle, caption, 字幕, cue overlap, SRT）で照合、apps全一覧はディレクトリ取得非対応につき未確認。
