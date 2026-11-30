# ISBN Reconcile / 蔵書・入荷照合
2026-11-30 | オフラインMVP

## 対象・選定理由
古書店、小規模書店、図書室、出版物流の担当者。ISBNの新旧形式混在、同一書籍の複数冊、入力ミスをまとめて入荷予定と突合する用途。日本のJPOはチェック数字検算・10桁から13桁の変換を提供。海外ではISBN Converter、ISBN Managerが一括検証・正規化を提供している。需要の存在を示す間接証拠であり、売上・利用者数は未検証。

## 差別化仮説
単独検算ではなく、予定数量から完全一致を引いた後の不足ISBNだけを、1文字置換・隣接2文字交換の候補として提示。チェック数字が有効な余剰行も対象。人が現物確認して選択し、同じ不足冊数を超えて割り当てない。候補は自動確定しない。既存の蔵書・在庫管理システムの代替ではなく、照合前後の例外処理を短縮する補助ツール。

## 使用方法
index.htmlをブラウザで開く。各2000行まで、1行1冊の予定・実測ISBNを貼り付ける（10/13桁混在、全角数字とハイフンに対応）。同じISBNは冊数分の行で入力。照合後、現物確認した候補を選び、JSONを保存。外部API・永続保存なし。個人情報は入力しない。

## テスト
`node test.cjs`：14グループ合格（生成300件、2000行、ISBN-10/13変換、X、チェック数字、9790除外、誤入力候補、完全一致優先、割当上限）。`python test_browser.py`：Chromiumでサンプル、候補選択・解除、上限、JSON実ダウンロード、入力変更、不正入力、HTML非実行、390px表示を検証。JS例外・外部HTTP要求なし。file URLは環境で拒否されたため同一HTMLをset_contentで検証。

## 制限
ISBNの割当・実在・版の同一性は照会しない。チェック数字と接頭辞の形式のみ検査し、登録範囲は未検査。桁の挿入・欠落、複数誤り、完全一致として吸収された誤入力は検出対象外。候補は10桁数字＋末尾数字/Xまたは13桁数字の入力に限定。実務での有効性・収益性は未検証。サンプルは架空の照合結果。

## 参照（2026-11-30確認）
- JPO: https://isbn.jpo.or.jp/index.php/fix__calc_isbn/
- 国内競合: https://tools.potikatsu.com/t/resale-isbn-convert/
- 海外競合: https://isbnconverter.com/bulk-isbn-validator
- 海外競合: https://isbnmanager.com/tools/bulk-isbn-cleaner/
- 形式参考: https://commons.apache.org/proper/commons-validator/apidocs/org/apache/commons/validator/routines/ISBNValidator.html
