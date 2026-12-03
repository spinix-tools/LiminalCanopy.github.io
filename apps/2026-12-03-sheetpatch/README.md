# SheetPatch / 両面印刷の差し替え計画
2026-12-03 | MVP v1.0 | 日本語 | 外部依存なし

## ターゲット・選定理由
研修資料・手順書・教材などをバインダーで管理する小規模組織、講師、印刷担当者。日本では[印刷の杜](https://p-mori.sezax.co.jp/manual-production/userguide-rules/)（2026-09-02）が紙のマニュアル改訂の運用課題を説明。海外では[Microsoft](https://support.microsoft.com/en-us/word/print-on-both-sides-of-the-paper-duplex-printing-in-word)が両面印刷の運用を案内し、[PlicoPDF](https://plicopdf.com/)が変更・追加・削除・移動ページの比較を提供。国内の[Acrobat Pro](https://helpx.adobe.com/jp/acrobat/using/hayawakari-004.html)や[暮らしツール研究所](https://kurashi-tools.jp/tools/pdf-difference-checker/)もPDF比較を提供する。需要の間接証拠であり、利用意向・規模・収益は未検証。

## 差別化仮説・使い方
ページ差分ではなく、表裏が一致する物理シート単位で旧版在庫を再利用し、新版の最小印刷枚数と組立順・別ジョブの印刷範囲を算出。index.htmlを開き、旧版・新版のページIDを順番に空白区切りで入力。同一IDは印刷外観・内容・向き・条件が同一と利用者が確認したもののみ。白紙は `_`。再利用不可の旧版シートを指定可能。移動を許可する場合は同位置優先後、同一表裏ペアごとの残存在庫を割り当てるため最小新規枚数が保証される。移動禁止時は同位置のみ。JSON出力と計画印刷あり。

## 検証
`node test.cjs`: 独立した割当全探索との1,000ケース照合、サンプル、2不正入力、最大2,000ページ合格。サンプル新版6枚中4枚再利用、2枚新規（5–6 / 11ページ）。`python test_browser.py`: ChromiumでHTML読込、移動切替、不正・有効除外、旧結果無効化、JSONダウンロード、390px横溢れなし、JS例外・外部HTTP要求なしを確認。ブラウザ試験はHTML文字列をロード。印刷実物は未検証。

## 制限
1ページ/面の両面印刷、奇数ページ始まり、同一用紙・とじ方向、抜き差し可能な資料限定。最後の奇数ページの裏は白紙。PDF読込・画像比較・印刷制御なし、ID付与は手動。ページ番号やヘッダの変更も別IDが必要。重要な資料では現物を照合すること。英語UI・実需・競合の網羅調査は未実施。登録・API・外部送信・永続保存なし。
