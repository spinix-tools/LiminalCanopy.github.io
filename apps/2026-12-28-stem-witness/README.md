# Stem Witness — ステム差分診断
2026-12-28 / MVP 1.0. index.html をブラウザで開く。依存・登録・外部送信・追加APIなし。自作または許諾済み音声だけを使う。

## 対象・市場・差別化仮説
DTM制作者、ミックス担当、ライブ同期・ゲーム音楽の納品担当。日本のMIT STUDIOはステムの開始位置・余韻の確認を案内し、Utawaveは同範囲での書き出しとPre/Postを区別。海外のStem Checker 3.0（2026-10-13報道）はステム合算のヌルテストと原因候補、ParaMixはブラウザ内の形式・ピーク等の検査を提供。差別化仮説は、単独のステムを0/-1/2/0.5倍にする有限の仮説を全列挙し、変更なしを含めて差分エネルギーの減少量を明示すること。既存競合の同等機能の不存在、需要規模・売上・支払意思は未確認。
- https://mit-studio.com/archives/12457
- https://utawave.com/guide/mix-prep.html
- https://stemchecker.io/ ; https://www.kvraudio.com/news/stem-checker-updated-to-v3-0---adds-audio-statistics-delivery-reports-null-test-beta-and-more-69079
- https://paramix.space/pages/stem-checker

## 操作・モデル
PCM16/24（通常RIFF PCM、拡張形式非対応）WAV、1〜12本、同一開始位置・サンプル数・ch・レート、1/2ch、8〜96kHz、各60秒、入力合計100MiB以下。基準Rとステム合計Sの差D=R-Sを計算。各ステムxに倍率gを適用する候補の二乗和は E=||D||²−2(g−1)<D,x>+(g−1)²||x||²。変更なしも比較し、最良改善候補の二乗和を直接再計算。差分/基準RMSのdB、エネルギー削減率、0.5秒窓の差分RMS、共通安全減衰での5モード試聴、JSON出力。合成デモはBass極性反転、元の差分+3.19dB、候補-1倍で差分ゼロ。物理的原因や音質・可聴性の判定ではない。相関した素材、欠落、マスターバス処理、丸め、遅延、複数誤り等は識別不能の場合がある。自動整列、リサンプル、複数操作同時探索、修正WAV出力なし。音声の権利確認は利用者側。

## 検証・重複
ローカル付属の node test.cjs: 2612チェック合格（200ケースの全候補を直接合算と比較、PCM16/24・不正入力・デモ）。python test_browser.py: ChromiumでHTML直接読込、デモ、再生状態・停止、JSON実ダウンロード、実WAV入力・長さ不一致、390px、JS例外・HTTP通信なし。実聴、実音源、最大負荷、他ブラウザは未検証。専用ブランチのapps一覧831項目と関連READMEを照合、既存StemCheckは同期ループ検品、MonoMarginは左右配合。本作はステム合算差分の単独操作比較。全ソース網羅比較ではない。
