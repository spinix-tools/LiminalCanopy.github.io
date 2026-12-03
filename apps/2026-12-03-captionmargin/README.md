# CaptionMargin — 字幕の余白設計 / 2026-12-03

## 対象・需要
字幕翻訳者、動画制作者、教育動画の編集者。日本語字幕の速度・表示時間の制約はNetflixの日本語ガイドにも明記され、国内ではサクプラが字幕の時刻チェック・修正、おこ助Pro3が字幕制作を提供。海外のSubtitle Editは同期・音声ベースのタイムコード補正、Flunoは読み取り速度計算を提供する。制作工程の実在を示すが市場規模・支払意思は未調査。
- https://partnerhelp.netflixstudios.com/hc/en-us/articles/215767517-Japanese-Timed-Text-Style-Guide
- https://www.norops.jp/tools/subtitle-timing-fixer
- https://www.okosuke.jp/wokosuke
- https://subtitleedit.github.io/subtitleedit/features/improve-time-codes.html
- https://fluno.arclair.com/ja/tools/caption-timing-calculator/

## 差別化仮説
本文・順序・指定固定字幕を保存し、動画終了、CPS上限、最短表示時間、間隔を同時に満たす開始/終了時刻の最大絶対変更量（L∞）を整数msで最小化する。許容幅を超える場合は参考案のみ、固定条件でも不可能なら不成立を表示する。既存競合に同機能がないとは断定しない。字幕を直す前に必要変更量を見積もる用途を狙う。

## 操作・モデル
index.htmlをブラウザで開き、SRT貼付またはUTF-8ファイル読込。動画終了ms、整数CPS（1〜40）、最短時間、間隔、固定字幕の先頭からの番号、許容幅を入力して計算しSRT保存。最大500字幕・50万UTF-16単位、ファイル2MB。後ろから各字幕の最遅開始を求め、前から成立する時刻を復元。許容幅に関する成立性の単調性を利用して二分探索する。最小化するのは最大変化のみ（合計変化は最適化しない）。登録、外部通信、API、永続保存なし。

## テスト
- node test.cjs: 独立した全時刻列挙400/400一致。制約・固定・本文保持、サンプル450ms、成立不能2件、SRT往復、不正4件、500字幕合格。
- python test_browser.py: Chromium/Playwrightのset_contentで操作、SRT保存・再読込、許容幅超過、固定不成立、入力変更時無効化、リセット、390px横溢れなし。JS例外・外部HTTP要求0。直接file URL・他ブラウザは未検証。
- サンプル：6文字の字幕2件を各1秒→1.5秒へ延長、固定した3番目は不変。必要最小幅450ms。

## 制限・重複
字幕本文の改行以外のUnicodeコードポイント（空白・句読点を含む）を一律1とする簡易モデル。正式な配信規格に非準拠。プレーンSRTのみ、山括弧・書式タグ・タイムコードの追加設定は非対応。連番と改行は正規化する。音声・カット・読みやすさ・実利用・収益性は未検証。既存会話の案およびsubtitle/字幕/captionコミット検索に直接重複なし（検索結果各0件、appsディレクトリ一覧取得は非対応）。全履歴の網羅比較は未実施。
