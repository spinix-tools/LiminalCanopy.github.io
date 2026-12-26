# Ad Clock Matrix — 配信版別タイムスタンプ照合
2026-12-26 / MVP 1.0

## 対象・選定理由
ポッドキャスト制作者、編集者、配信QA担当。動的広告挿入で同じ本編でも再生時刻が異なる。国内のオトナルは2026-09-03に月間配信可能広告枠2億を発表（実配信数ではない）。RSS.comは広告でチャプター等の時刻がずれると明記。需要の存在を示すが購入意向は未検証。

## 競合・差別化仮説
LISTENは章編集、Buzzsproutは章マーカー、JforF Toolsは固定広告尺による章時刻補正を提供。本作は複数の明示的な配信版を同時比較し、リスナー報告時刻が本編・広告・終端・範囲外のどれに相当するか逆引きする。競合全機能は未調査。
- https://otonal.co.jp/?p=52824
- https://help.rss.com/en/support/solutions/articles/44002648096-why-timestamps-might-be-slightly-off-when-using-paid-ads
- https://listen.style/document/ai_processing
- https://www.buzzsprout.com/help/61
- https://tools.jforf.pro/en/tools/podcast-ad-break-offsets/

## 操作
index.htmlをブラウザで開く。JSONのduration（本編秒）、slots（昇順・重複不可の挿入位置）、chapters（title, at）、versions（name, ads）を編集し計算。報告時刻を入力して逆引きし、JSON保存。最大20枠・20版・100章。本編1〜86400秒、広告0〜3600秒/枠。開始境界を含み終了を含まない。章開始と同位置の広告は章より先に挿入。終端は別扱い。外部依存・通信・課金・個人情報収集なし。

## テスト・限界
Chromium HTML直接挿入で200シード付きケース、独立した1秒単位の展開列と8542比較すべて一致。実操作で逆引き、JSONダウンロード内容、入力変更で旧結果無効化、不正入力拒否、リセット、390px横溢れなし、JS例外・HTTP通信ゼロを確認。file://起動は管理ポリシーで拒否。他ブラウザ、最大入力、配信実データ、需要・収益性は未検証。整数秒、挿入のみ、指定版のみのモデル。実際の配信版を特定しない。既知の直近9案とは異なるが、専用ブランチのapps一覧取得失敗のため全過去案との重複は未確認。
