# CueFence — 字幕の時間再配分 / Subtitle retiming
2026-12-06 | MVP | 日本語UI・単体HTML

## 対象と選定理由
動画編集者、字幕翻訳者、教材・講座制作者。国内には日本語SRT点検の有料商品（BOOTH掲載400円）や無料チェックがあり、海外には字幕QCと修正ツールがある。課題の存在は確認したが、販売数や市場規模、支払意思は未調査。
- 国内: https://booth.pm/ja/items/9198218 、 https://www.chinouken.com/utilities/subtitle
- 海外: https://speecho.app/ja/tools/subtitle-readability-checker/ 、 https://cuecheck.app/ 、 https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/features/adjust-duration.md
- 参考: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215767517-Japanese-Timed-Text-Style-Guide 、 https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines

## 差別化仮説と使い方
SRTを貼付または読み込み、CPS・最短表示・間隔・端点移動上限・映像終了・固定字幕番号を指定。前後の字幕も再配置し、固定字幕の両端を保存して全制約を満たす最小の最大端点移動量を求める。成立不能なら保存を無効化。前後比較図と修正SRT出力、印刷。index.htmlをブラウザで開く。外部API、通信、アカウント不要。
整数msの連鎖制約について最早時刻を伝播、許容移動幅を二分探索し、後方調整で元の時刻へ近づける。総移動量最小化は保証しない。500字幕、入力1 Mi UTF-16コード単位、読込1 MiB。SRT基本形式のみ。改行コード・BOM・番号の表記は正規化。文字数は空白とタグを除くUnicodeコードポイントで、全半角・書記素の差は未対応。CPSは任意設定で公式規格への適合判定ではない。音声・カットとの同期、最大表示時間、改行、翻訳、実映像の検証は対象外。機密・個人情報の送信不要。

## テスト
`node test.cjs`: 独立整数列挙500件との成立・最小最大移動の一致、固定字幕、入力異常、SRT再読込を確認。作例は最大900msの移動で成立（字幕1,2が7文字/1.75秒、字幕3固定）。
`python test_browser.py`: Chromium実HTML読込、SRT実ダウンロード・再読込、不成立、不正入力、旧結果無効化、リセット、390px幅、JS例外とHTTP要求0件を確認。環境管理制限でfile URL起動不可のためHTML直接読込で検証。実映像・他ブラウザ・印刷ダイアログは未検証。
重複確認: 会話内先行案、およびGitHubコミットのsubtitle・字幕・CueFence検索で該当なし。全既存appsの網羅比較は未実施。
