# CueBudget — 字幕の尺配分 / Subtitle timing budget

2026-12-03 MVP。index.html をブラウザで開く（外部依存なし）。SRTを貼り付け、文字量/秒、移動上限、最短・最長表示、固定境界を設定して計算。SRTと本文なしのJSONを保存可能。日本語UI。

**対象・選定理由:** 映像翻訳者、動画制作者、字幕校正担当。国内の日本翻訳センターは尺内の文字量制約を明示。Netflixの日本語字幕ガイドは全角換算4文字/秒を上限とする。海外にはCPS検査や自動尺調整製品がある。需要の兆候であり市場規模・有料転換率は未検証。

**競合・差別化仮説:** Flunoは文字量から尺を計算、CueCheckは超過検査、Subtidyは空き時間を利用した自動修正。本作は元の字幕間隔、場面両端、指定境界を保存し、場面全体で必要な文字量削減の総量を最小化する。調査範囲での差別化仮説であり独占性は未確認。

**方法:** 各境界の移動候補を±上限・100ms刻みで列挙。動的計画法で、半文字単位の超過合計→境界移動絶対値合計の辞書順最小化。開始・終了の移動は隣接字幕で共有し、元の隙間を保持する。計算不能なら通知。テキストの自動削除はしない。

**検証:** node test.cjs: 独立全列挙300例、SRT往復、間隔・端点、文字量、4不正入力、100件処理合格。python test_browser.py: Chromiumで同一HTMLの操作・SRT/JSONダウンロード・固定境界・入力変更・不正入力・390px幅・JS例外0・外部HTTP要求0を確認。file URLは実行環境の管理制限で未確認。サンプル超過量7→3、境界移動合計1100ms。

**制限:** 連番・非重複・標準時刻のSRTのみ、最大100件/10万文字。簡易文字量はASCII/半角カナ0.5、その他コードポイント1、改行除外。結合文字・特殊タグ・実際の規格判定、音声・映像同期は対象外。改行コード・連番は正規化。音声やショットに合うか人が確認すること。API、外部送信、登録、課金なし。個人情報を含まない素材を使用。

**調査資料（2026-12-03確認）:**
- https://www.jtc.co.jp/subtitling/
- https://partnerhelp.netflixstudios.com/hc/en-us/articles/215767517-Japanese-Timed-Text-Style-Guide
- https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines
- https://fluno.arclair.com/ja/tools/caption-timing-calculator/
- https://cuecheck.app/subtitle-reading-speed-checker
- https://subtidy.io/guides/subtitle-reading-speed

**重複確認:** 本会話の既存案と比較、GitHubでsubtitle/caption/line breakのコミット検索は一致なし。apps一覧の取得は非対応で全作品の照合は未実施。
