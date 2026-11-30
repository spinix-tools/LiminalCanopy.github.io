# CueBudget / 字幕タイミング修復 v1.0

2026-11-30 | `index.html` をブラウザで開く。依存ライブラリ・外部API・登録不要。サンプル入り。

## ターゲット・選定理由
国内の映像翻訳者、動画制作者、海外のローカライズQA。字幕の読み速度とタイミングの両立は実務課題。Netflixの日本語ガイドには言語固有の条件があり、国内向けの制作記事でも文字数/秒が論じられている。競合は CueCheck（検査・報告）、Subtailor（空き時間への延長）、Subtitle Edit（時間調整・映像同期）。

- 日本語仕様: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215767517-Japanese-Timed-Text-Style-Guide
- 国内記事: https://note.com/vision_structure/n/n81f6b1b4e7b7
- 海外競合: https://cuecheck.app/ / https://subtailor.com/subtitle-line-breaker/ / https://subtitleedit.github.io/subtitleedit/features/list-errors.html
- Subtitle Edit 時間調整: https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/features/adjust-duration.md

## 差別化仮説・機能
字幕本文・順序・固定字幕を維持し、読み速度、最短表示、最小間隔、動画終端を満たす最小の最大時刻変更量（開始・終了両方）を求める。局所延長で解けない場合も隣接字幕を同時調整できる。各変更量上限で最早配置を貪欲に求めると後続への下限制約が最小になるため、実行可能性を判定できる。整数msで二分探索。タイムライン比較、SRT/JSON保存、失敗時の停止字幕表示。最大300字幕・20万UTF-16コード単位。既存チャットの直近案とは異なる。リポジトリの関連4語のコミット検索は0件、全ディレクトリは取得不可のため全件非重複は未保証。

## 検証結果
`node test.cjs` : 800件の独立全列挙比較、境界/固定/Unicode/SRT往復/300字幕の検査に合格。
`python test_browser.py` : Chromium・Playwright（環境制限により同一HTMLのインライン読み込み）で初期表示、SRT/JSON実ダウンロード、入力変更時の無効化、不正入力・修復不能、390px幅、JS例外・HTTP要求0件を確認。サンプルは800msの最小最大変更で、速度超過2件→0件、固定字幕1件不変。

## 制限
プレーンSRTのみ、改行/BOMを正規化。文字数は改行を除くUnicodeコードポイント、空白・句読点込み。タグや山括弧を含む本文は非対応。最大表示時間・行幅・音声/カット同期・翻訳品質・規格適合は未検査。最小総変更量は最適化しない。市場規模・支払意向・実映像での効果は未検証。入力は外部送信・永続化しない。機密・個人情報を収集しない。SRT/JSONは利用者の端末へ保存する。
