# TatePolicy — 縦中横の方針比較 / v1.0
2026-12-06。index.html をブラウザで開く（依存ライブラリ・サーバー不要）。原稿を貼り、現行A・候補Bの自動縦中横の桁数を0〜4から指定。監査表でBの個別指定を変更し、差分・要確認・同じ文字列の処理混在を絞り込む。BのHTMLと監査JSONをローカル保存できる。

## 市場・差別化
対象：日本語小説・同人誌・EPUBの編集者、海外の日本語出版・ローカライズ担当者。国内ではAdobe InDesignの自動縦中横、Esolabの縦書きプレビューがある。国際的なW3Cの組版解説では数字の縦中横とCSS実装の制約が扱われる。First CH Designsには修正前後比較の直接競合もある。単なる自動修正より、二つの編集方針の影響を出現位置単位で比較し、同じ文字列への意図的・非意図的な例外を監査できる点を差別化仮説とした。市場規模、海外の支払意思、競合の全機能は未検証。
- Adobe: https://helpx.adobe.com/jp/indesign/desktop/language-and-proofing/chinese-japanese-and-korean/apply-tate-chu-yoko-in-vertical-text.html
- Esolab: https://esolab.co.jp/en/tools/tategaki/
- W3C: https://www.w3.org/International/articles/vertical-text/
- W3C JLREQ: https://www.w3.org/International/jlreq/?lang=ja
- First CH Designs: https://designs.first-ch.com/en/d/tategaki-scroll-reading

## 検証
`node test.cjs`：固定8チェック・生成500ケース合格。抽出、方針判定、混在、位置、エスケープ、上限を検査。初期例は14箇所、方針差1、要確認7、混在0。
`python test_browser.py`：Chromiumで実HTMLを直接読み込み、個別指定・絞り込み、HTML/JSON実ダウンロード、入力上限・復帰、390px表示を確認。JS例外とHTTP(S)リクエストなし。PlaywrightとChromiumが必要（テストのみ）。他ブラウザ・電子書籍端末・file URL起動・実出版工程は未検証。

## 仕様・制約
20,000 UTF-16コード単位・1,500抽出箇所まで。ASCII整数のみ自動判定し、英字、複合列、全角数字などは要確認。正負号・単位・意味・欧文文脈を完全には解析しない。Unicodeの全数字や文字種、書記素単位の列番号、ルビ・禁則・既存HTML/EPUBの読み込みは非対応。差分は処理ラベルの差で、必ずしも視覚差ではない。個別指定は原稿変更でリセット。出力はプレーンテキストをエスケープして組版用spanを付与する（LF改行、HTMLパーサーの制約あり）。原稿・監査データは外部送信せず、保存も利用者操作のみ。JSONには入力原稿を含むので共有時は注意。追加課金・有料サービスなし。

重複調査：会話中の先行作品および対象リポジトリのコミット検索（tate / 縦中横 / vertical text / typography）に直接重複なし。apps一覧の取得はディレクトリ非対応で失敗、全既存ソースの比較は未実施。
