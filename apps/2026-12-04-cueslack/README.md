# CueSlack — 字幕タイミング修復 MVP (2026-12-04)

対象：映像翻訳者、動画編集者、教育動画・字幕の制作者。字幕本文を変えずに、必要な表示時間を確保するための修正量を算出する。

## 市場・差別化仮説
- 日本：日本語字幕の4文字/秒慣行を検証した2017年の研究（https://www.jstage.jst.go.jp/article/iits/18/0/18_1802/_article/-char/ja/）。日本語対応のSonaFact（https://sonafact.com/ja/tools/subtitle-checker/）は速度等の検査、Speecho（https://speecho.app/ja/tools/subtitle-readability-checker/）は隣の字幕を動かさない範囲で修復する。
- 海外：Netflixのタイミング指針（https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide）、Subtitle Editの時間調整（https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/features/adjust-duration.md）、Subtitles.comの速度検査（https://www.subtitles.com/tools/subtitle-reading-speed-checker/）。既存の実務課題は確認できるが、市場規模・購入意欲・競合全機能は未検証。
- 仮説：隣接字幕も連動させ、固定IDと動画範囲を守りながら開始・終了時刻の最大絶対移動を全体で最小化する。検索流入を狙う無料の専用ツール。先行会話作品と異なり、字幕の時間修復を扱う。リポジトリのsubtitle/caption/SRT/retiming/CueSlackコミット検索は該当なし、apps一覧の取得は非対応で全件照合は未実施。

## 使い方・方式
index.htmlをブラウザで開く。UTF-8 SRTを入力し、最大CPS、間隔、移動上限、動画終了時刻、固定IDを指定。最大200件。計算後にSRTを保存する。外部依存・通信・登録なし。
元の表示時間と文字数/CPSから決まる必要時間の大きい方を維持。各境界の移動を上限xで制約し、最早配置を順に求める。最早配置が失敗すればそのxでの成立は不可能。成立性の単調性により整数msの二分探索で最小xを求め、後ろから元の位置に近い成立案を復元する。移動合計は最適化しない。

## 検証
- node test.cjs: 独立全列挙600ケース一致（373成立、227不成立）。うち100ケースは正の文字数でCPS制約も検証。固定ID・本文保持・境界・不正入力5件・サンプルも合格。
- python test_browser.py: ChromiumでHTML内容を直接読込、SRT入出力、固定・上限、旧結果無効化、不正入力、390px幅を確認。JS例外・HTTP要求0件。file URLは環境管理制限で拒否されたため未検証。テストにはNode.js、Python PlaywrightとChromiumが必要（ローカルパスは環境に合わせて変更）。
- サンプル：CPS上限4、間隔100msで2件の5.33 CPSを4.00に修復。最小最大移動500ms、499msでは不成立。

制限：文字数は改行を除くUnicodeコードポイント（空白・タグも含む）。SRTのみ、時刻は整数ms。映像のカット、発話、フレーム境界、最大表示時間、行長、納品規格、他ブラウザ、最大規模性能、実利用者・収益性は未検証。映像を見て修正案を確認すること。Netflixの規格適合ツールではない。SRTの改行や区切りは正規化する。
