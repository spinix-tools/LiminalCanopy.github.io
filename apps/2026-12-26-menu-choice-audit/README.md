# Menu Choice Audit / 注文条件の差分監査 — 2026-12-26

対象: 小規模飲食店、翻訳メニュー制作・POS導入担当。紙・翻訳メニューとPOSの選択条件（必須／任意、選択数、固定追加額）の不一致を、注文可能な具体例と金額で検出する。`index.html` をブラウザで開き、サンプルを編集して比較。各行は `group|min|max|option:delta,option:delta`、同じグループ・選択肢IDを両側で使用。金額は同一通貨の最小単位の整数。全差分・全一致を表示しTSV出力可能。

## 市場・差別化仮説（2026-12-26確認）
- 日本: 京都新聞2026-09-09報道の京都の英語ツアー参加者調査では約6割が写真付きまたは英語メニューで十分と回答。JNTOも英語メニューは全店にあるわけではないと案内。Lingualn Menuは多言語QRメニュー、価格・品切れ更新。Square日本は選択数・追加額を設定可能。
- 海外: Toastの2026-09-17更新文書は最小・最大選択数や重複選択を設定可能と説明。価格監査用CSV出力も既存。Square米国も選択規則を提供。
- 差別化仮説: メニュー作成・POS置換ではなく、独立した二つの表現を全組合せで比較し、片側だけ注文できるケースや同一注文の合計額差を示す。競合全機能、実需、ヒット率、支払意思は未検証。既存773ディレクトリ名と関連13 README冒頭を確認。値札差分はSKU価格・印刷、LabelRelayは展示ラベルの寸法監査、今回は注文集合・価格の比較。全コード比較なし。

資料:
- https://www.kyoto-np.com/en/articles/-/1491
- https://www.japan.travel/en/gastronomy-tourism/faq/
- https://lingualn.com/
- https://squareup.com/help/jp/ja/article/5119-create-and-manage-item-modifiers
- https://support.toasttab.com/en/article/Multiple-Modifiers
- https://doc.toasttab.com/doc/platformguide/platformMenuManagerExport.html
- https://squareup.com/help/us/en/article/5119-create-and-manage-item-modifiers

## 検証・制約
`node test.cjs`: 15アサーション合格（集合差、価格差、並び替え、負の追加額、4096組、異常入力）。`python browser_test.py`: Chromium 390px、サンプル、フィルタ、TSV、編集後の結果無効化、不正入力、復元、横幅、JS例外・外部HTTP通信なしを確認。環境でfile://がブロックされたためHTMLを直接読み込んで検証。実機・他ブラウザ・利用者検証なし。最大12選択肢/側、各1回、グループ独立、固定追加額。同一通貨・税条件の比較に限定し、税・割引・在庫・数量・翻訳・POS連携は対象外。入力は端末内で処理し自動保存しない。依存API・有料サービス・個人情報の収集なし。
