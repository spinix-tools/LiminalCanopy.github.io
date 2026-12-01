# CookieScope / Cookie設定差分監査

2026-12-01 / v1.0。`index.html` をブラウザで開く（登録・外部ライブラリ不要）。

## ターゲットと市場
Web制作会社、認証基盤・複数サブドメインの移行担当、QAエンジニア。国内向けのMDNはDomain/Pathの送信範囲を説明し、海外の実務記事は同名Cookieが複数存在し得る問題を取り上げている。既存ツールの存在は需要の間接指標であり、利用者数・市場規模・有料需要は未測定。
- 国内資料: https://developer.mozilla.org/ja/docs/Web/HTTP/Reference/Headers/Set-Cookie
- 海外実務: https://maxgerber.com/blog/cookie-shadowing
- 競合: https://sokutools.com/en/tools/cookie-domain-path-matcher/ （単一リクエストとCookieの照合）、 https://tools.shiklo.com/cookie-analyzer/ （ヘッダー属性検査）、 https://developer.chrome.com/docs/devtools/application/cookies/ （実環境のCookie確認）
- 仕様参考: https://www.rfc-editor.org/info/rfc6265/ §5.1.3, §5.1.4, §5.4。

## 差別化仮説・機能
変更前後の仮想Cookie集合と複数リクエストを突き合わせ、新規衝突・解消・候補消失・追加・変更を表示。入力したリクエストにない範囲も、同名ペアのDomain/Pathの共通部分を計算して成立例を生成する。値や実通信を必要としない移行レビューに特化。競合の全機能は未調査。

最大100 Cookie/版、100リクエスト。行形式は `名前 | domain | host/domain | path | secure/any`、リクエストは `https/http | host | path`。架空の.testホストと限定ASCIIパスのみ。既に有効に保存されたCookieを想定し、同名・同ドメイン・同パスの重複は拒否。JSON保存。SameSite・Partitioned・期限・受理・接頭辞・送信順・サーバーの採用・実ブラウザ例外は対象外。実際のCookie値、個人情報、秘密情報は入力しない。通信・保存の自動実行なし。衝突は障害や脆弱性を確定しない。

## 検証
- `node test.cjs`: 独立参照計算との7,200送信判定、有限代表集合による14,400衝突判定、固定9アサーションに合格。
- `python test_browser.py`: Chromiumでサンプル、JSON実ダウンロード、再計算、不正入力、旧結果無効化、リセット、390px幅を確認。JS例外・外部HTTP要求0件。同一HTMLのインライン読み込み。実Cookieの送信、他ブラウザ、最大100件の性能は未検証。
- サンプルでは同名衝突ペア0→1、指定4リクエスト中1件で新規衝突。
- 重複調査: 専用ブランチ361ディレクトリ名、Cookie関連3語のコミット検索（0件）。全ソース未照合。当初のカードスリーブ案はSleevePool/SleeveBlendと重複するため棄却。
