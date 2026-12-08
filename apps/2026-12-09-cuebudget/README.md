# CueBudget / 字幕の余白配分
2026-12-09 | Local-only standalone HTML MVP

## 対象・選定理由 / Market
日本・海外の動画制作者、翻訳字幕担当、教育動画編集者。日本語の字幕点検ツールや海外の字幕編集ソフトに読速・時間調整機能があり、課題の実在を示す。ただし有料転換率・市場規模は未確認。
- 日本: [ロジくる](https://logikuru.com/tools/subtitle-cps-check), [知能研](https://www.chinouken.com/utilities/subtitle) — CPS点検、変換等。
- 海外: [Subtitles.com](https://www.subtitles.com/tools/subtitle-reading-speed-checker/), [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/features/adjust-duration.md), [Speecho](https://speecho.app/ja/tools/subtitle-readability-checker/) — 読速検査、延長、修正。
- [Netflix 日本語ガイド](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215767517-Japanese-Timed-Text-Style-Guide) は翻訳字幕4 CPS、SDH 7 CPSを規定。ただし独自の半角文字計数とIMSC形式があり、本MVPは準拠判定しない。

## 差別化仮説 / Approach
元の字幕区間をすべて包含し、最小間隔、片側延長上限、動画末尾、固定字幕を守る全体計画。目標CPSの可否と達成可能な最低上限を0.01 CPS刻みで厳密計算する。各字幕の必要長と開始位置の許容区間を算出し、最早開始による順方向可否検査・二分探索・後ろからの復元を行う。提案では選択上限を満たす最小の各表示長を使用。競合に類似延長機能があり、世界初・市場優位を保証しない。

## 使用 / Usage
index.html をブラウザで開き、SRT貼り付け・制約設定・計算・SRT保存。例では最大CPS 12.50→4.36、目標4は不可。500字幕・20万UTF-16コード単位まで。改行以外のUnicodeコードポイントを計数（空白含む）。プレーンSRTのみ、行末はLFに正規化。元から重複・間隔違反がある場合は拒否。音声、カット、最大表示時間、行長、書式タグ、フレーム整列は対象外。必ず動画と照合する。入力はメモリ内、通信・外部API・永続化なし。

## 検証 / Tests
- `node test.cjs`: 600件の独立全列挙照合、6不正ケース、Unicode本文往復、500字幕、合格。
- `python test_browser.py`: Playwright + /usr/bin/chromium。file URLは環境ポリシーで拒否され、同一HTML直接読み込みで操作・SRTダウンロード・固定・不正入力・初期化・390px幅を検証。JS例外・HTTP要求0件。
- 実動画・他ブラウザ・実ユーザー需要は未検証。
- 過去会話の実装と字幕関連4語のGitHubコミット検索で明白な重複なし。apps全一覧は取得不可、網羅性なし。
