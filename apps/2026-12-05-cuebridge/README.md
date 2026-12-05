# CueBridge / 二言語字幕の時間監査

2026-12-05 MVP。`index.html` をブラウザで開く（依存ライブラリ・API・サーバー不要）。架空のサンプルを初期表示。A・BのUTF-8 SRTを貼り付けるか読み込み、Bの補正msと要確認閾値msを設定し「監査する」。結果の絞り込みと時間情報のみのJSON出力が可能。

## 対象・選定理由・差別化仮説
字幕翻訳者、ローカライズ担当、動画教材制作者。日本語圏のLIBRA Worksは単一ファイルの字幕検品、TokScriptは時刻維持型の翻訳を提供。海外のLumi、UniKitは時間重複による二言語字幕の統合を提供し、字幕の分割点が翻訳で変わる課題を明示している。CueBridgeは結合ではなく監査に特化し、両トラックの区間の和集合、双方表示・片側表示時間、各キューの未被覆時間・複数対応を分離する。納品前チェックの需要を仮説とする。利用者数・支払意思・競合の全機能は未検証。
- https://tools.itlibra.com/ja/subtitle-studio
- https://tokscript.org/ja/subtitle-translator
- https://www.islumi.com/en/tools/bilingual-subtitles
- https://unikit.cc/ja/tools/subtitle-bilingual/

## 検証・制約
`node test.cjs`：固定チェック、独立した1ms刻みの参照計算500ケース、500×500の全重複ケースに合格。`python test_browser.py`：ChromiumでHTMLを直接読み込み、初期結果、絞り込み、JSON実ダウンロード、入力変更、負時刻拒否、ファイル読込、390px幅、JS例外・HTTP要求ゼロを確認。PlaywrightとChromiumはテスト用のみ。
各500キュー、1MB、厳格な番号付きSRT（位置指定・VTT非対応）。時刻は半開区間。重複時間を二重集計しない。意味の一致、翻訳の欠落、実際の映像との同期を証明しない。自動補正・字幕編集・実案件検証・他ブラウザ・file URL起動は未実施。補正と閾値は利用者が指定。入力本文を外部送信せず、永続保存しない。追加API課金なし。
重複調査：会話内の先行作品およびGitHubコミット検索（subtitle、caption、字幕）で直接一致なし。apps一覧取得不可のため全既存作品との重複は未確認。
