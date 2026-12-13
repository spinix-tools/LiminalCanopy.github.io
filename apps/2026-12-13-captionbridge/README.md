# CaptionBridge / 字幕の時間余裕診断 (2026-12-13)

## Target & hypothesis
日本の字幕制作者、翻訳者、動画編集者、海外のローカライズ担当者。字幕の読み速度・間隔と音声に合わせる時刻は競合し得る。既存のタイミング調整を置換せず、本文と固定字幕を保持したまま「実行可能か」「最小何msの一律許容ずれが必要か」を診断する補助ツールとして試す。需要・支払意思は未検証。

- 日本: MOJIOKO https://brightryo.github.io/mojioko/ （字幕制作・SRT書き出し）、Nifkit https://nifkit.com/ja/subtitle-editor/ （ブラウザ内字幕編集）
- 海外: Subtitle Edit https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/features/beautify-time-codes.md （最短時間・間隔・ショット等の調整）。Netflix https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394 （タイミング指針）、https://partnerhelp.netflixstudios.com/hc/en-us/articles/215767517 （日本語指針）。既存製品の全機能は未調査、差別化は仮説。
- 既存案との比較: この会話の既出案とは別。GitHubコミット検索 subtitle / caption / CaptionBridge は各0件、全apps一覧の取得には失敗。全ソース比較なし。

## Use
index.htmlをブラウザで開き、SRTを貼り付け、文字/秒・最短表示時間・字幕間隔・許容ずれ・固定字幕番号を設定し診断。最小の一律許容ずれを適用でき、可能時だけSRTを保存。最大300件、入力順を維持、時刻は整数ms、99:59:59,999まで。固定番号はSRT IDでなく表示順。空白を除くUnicodeコードポイント数を用い、タグは拒否。SRT番号は振り直す。元の開始・終了それぞれに同じ許容ずれを適用。最早終了を貪欲に構成し、各字幕の許容上限を検査する。最早終了より後に終える案は後続の可能性を広げないため、失敗ならその制約下で解なし。単調性を使い0〜60000msを二分探索。総変更量の最小化ではない。音声、ショット境界、フレーム単位、動画終端、言語固有の文字数規則は対象外。特定規格への適合を保証しない。外部通信・アカウント・入力データ収集なし。

## Tests
- `node test.cjs`: 独立全列挙との1200件の実行可能性照合、最小許容値の境界確認、4件の異常SRT、Unicode・出力再読込に合格。
- `python test_browser.py`: システムChromiumとPlaywrightでHTMLをset_contentして、矛盾、最小値適用、実SRTダウンロード、固定による実行不能、入力無効化、390px幅、JS例外と外部HTTP要求0件を確認。file:// は実行環境のポリシーでブロックされたため未検証。
- 初期例: ±300msでは実行不能、最小±408msで実行可能。字幕2固定では60秒以内に解なし。
