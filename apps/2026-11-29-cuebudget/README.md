# CueBudget — 字幕時間配分ラボ

2026-11-29 / MVP v1.0

## 対象・選定理由
日本・海外の動画編集者、字幕翻訳者、教育動画制作者。文字数を減らす前に、許容されるタイミング移動の範囲で読速を改善できるか判定する。日本語の字幕制作には言語別の文字・時間制約があり、海外では読速検査と空白への延長機能が既に提供されている。需要の存在を示す間接証拠であり、利用者数や収益性は未検証。

## 競合・差別化仮説（2026-11-29確認）
- 日本語の制作要件: [Netflix Japanese Timed Text Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215767517-Japanese-Timed-Text-Style-Guide)、[国内制作事例](https://note.com/vision_structure/n/n81f6b1b4e7b7)。
- 海外: [Subtailor](https://subtailor.com/subtitle-line-breaker/) は読速検査・次字幕までの延長、[Subtidy](https://subtidy.io/guides/overlapping-subtitles) は重複解消と読速補正、[CueCheck](https://cuecheck.dpdns.org/) は検査・レポート、[Netflix timing guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines) は同期・場面境界の重要性を説明。
- 仮説: 固定字幕・場面境界・移動上限を同時に扱い、全字幕の目標読速の実現可否と、不能時の最小の最大読速上限（0.1文字/秒刻み）を示す点に価値がある。競合の全機能は未検証。
- 重複確認: 直近の制作履歴とリポジトリのコミット検索（subtitle, caption, reading speed、各0件）。全ソースは未照合。

## 使用方法・仕様
index.htmlをブラウザで開き、UTF-8 SRTを貼り付けるか選択。動画終端、移動上限、空白、最短/最長表示、固定する字幕の行番号、場面境界を指定。計算後、前後の時間軸と読速を確認しSRT/JSONを保存する。単一トラック、500件まで。テキストはUnicodeコードポイントで計数（改行・外側空白除外、タグも文字扱い）。整数msの制約を後方から伝播し、前方で可能な配置を構築。目標不能時は0.1 CPS刻みで二分探索。移動総量の最小化は保証しない。元SRTの番号は再採番、改行は正規化。音声・映像、同時字幕、書式タグ、文字幅、フレーム精度、実際の視聴理解や納品規格は未検証。個人情報の収集・外部通信・有料APIなし。

## 検証
- `node test.cjs`: 小規模端点全列挙との照合500ケース、固定アサーション9件合格。
- `python test_browser.py`: Chromiumでサンプル、SRT/JSONダウンロード、結果無効化、目標不能、場面境界横断拒否、HTML非実行、390px表示を検証。JS例外・HTTP要求0件。環境のfile://制限により同じHTMLをインライン読み込み。要Playwrightと/usr/bin/chromium。
- サンプル: 最大読速11.67→5.40 CPS、目標5.0 CPSは不能（2件超過）。これは合成データの結果で、実視聴品質ではない。
