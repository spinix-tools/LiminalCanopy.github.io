# SortWave — 活字の組版バッチ計画 / Letterpress batch planner
2026-12-10 / MVP

## 対象・選定理由
活版印刷工房、教育施設、ワークショップ運営者。実物の活字は有限で、同じ文字を複数原稿で同時に使うと不足する。日本の市谷の杜 本と活字館では2026年にも文選・植字の体験を開催。海外のLetterpress CommonsとBaylor大学の資料も事前の文字別在庫確認を推奨する。
- 日本: https://ichigaya-letterpress.jp/contact/event/detail?event_seq=1733
- 海外: https://letterpresscommons.org/setting-type-by-hand/
- 海外: https://libguides.baylor.edu/c.php?g=1413486&p=10469972
- 競合: https://www.mischiefepress.co.uk/Letterpress_Resources.html （Casting Off Calculator: 活字見積もりと版の区切り）
- 競合: https://www.editions.studio/sorts （文字頻度）
- 競合: https://bill.welliver.org/letterpress/sortcount.pike （文字頻度）
差別化仮説：文字数の集計や連続原稿の版分割ではなく、独立した複数原稿を順不同でまとめ、既に組まれて返却できない活字を差し引いた上で、同時組版バッチ数を厳密に最小化する。工房の準備・片付けサイクルを減らす用途。需要の規模・支払意思・競合の全機能は未検証。

## 起動・仕様
index.html をブラウザで開く。依存ライブラリ・通信なし。原稿1行=1件（最大12件）、保持文字、総在庫（文字,個数）、バッチ上限を入力して計算。各バッチを終えて活字をすべて返却してから次へ。未計数はゼロと区別し、単独不足と保持超過を表示。JSON保存・印刷用表示あり。サンプルは4原稿を2バッチ（#1+#3、#2+#4）に分割。
全部分集合の在庫適合性を計算し、部分集合DPで分割数を最小化。文字はUnicodeコードポイント単位（空白無視、正規化なし）。同一書体・サイズのみ、合字・結合文字・異体字セレクタ、行長、込め物、面付け、順序依存、部分返却、作業時間は未モデル化。個別作業数そのものを最小化するものではない。

## 検証
node test.cjs: 独立した逐次箱割当の全探索300ケースと固定・境界9チェック合格。12原稿境界、未計数、単独不足、保持超過、重複入力、大小文字、補助平面文字を確認。
python test_browser.py: Chromiumで初期計画、上限変更、旧結果無効化、未計数、リセット、JSON実保存、文字エスケープ、390px幅の横溢れなしを確認。JS例外・外部HTTP要求0件。HTML直接読み込み。実機組版、通常file URL起動、印刷実行、他ブラウザ未検証。
重複確認: 専用ブランチappsの572項目の名称と関連コミット検索。両面印刷案は既存DuplexGauge/Delta/Driftと重なるため棄却。全既存ソースの比較は未実施。
