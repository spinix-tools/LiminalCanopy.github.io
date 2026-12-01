# UnsubStage / 配信解除経路監査 (2026-12-02)

対象: メール配信基盤・CRM・ESP移行の開発者、QA、運用担当。`index.html` をブラウザで開く（インストール不要）。工程を追加・選択・並べ替え・削除し、工程別のヘッダー状態、署名対象の変化、構造条件の劣化を調べる。JSON保存と印刷に対応。最大50工程。

## 市場・差別化仮説
- 日本: Gmailの大量送信者向け登録解除要件に対応し、HENNGEとアララは2024年に機能を追加。国内にも実装・移行時の検査需要があると推定。
- 海外: Skysnag、PureMailなどは最終メールのヘッダーを検査する。PureMailの説明は2026-11-24更新。競合の多い単一メッセージ検査ではなく、実メール不要の工程シミュレーション（署名前後の順序、重複追加、過剰署名、別々の署名の非代替性）を差別化仮説とする。需要量・利用意向・収益は未検証。
- 既存370アプリのディレクトリ名を確認。譜めくり案は既存のTurnRest/TurnMargin/TurnWindowと重複の懸念があり不採用。今回の案は直近作品・一覧で明白な重複なし。全ソースの精査は未実施。

## モデルと制限
RFC 8058の対象2ヘッダー（各1個、HTTPS、正しいPOST値、同一署名による保護）を記号化。RFC 6376 §5.4.2に基づき下から順に対象を選び、不在の対象はnullで保持。署名時と現在の対象値が等しいかだけを比較する。署名の暗号検証、正規化、本文、From、SPF/DMARC、DNS、URL/POSTの実挙動、受信側判断、実配信は対象外。構造OKは実際の規格適合や配信成功を保証しない。実アドレス・鍵・個人情報を入力する欄なし、外部通信なし。

## 検証
- `node test.cjs`: 固定17件、独立の末尾pop参照照合1000件、ランダム経路500件の整合性テストに合格。
- `python test_browser.py`: Chromiumで実HTMLをset_contentして工程追加・編集・並替・削除・JSONダウンロード内容・390px幅・JS例外とHTTP要求ゼロを確認。file URLは管理制限で起動不可のため未検証。印刷実行未検証。
- 障害例: 設定→署名→URL置換で工程3が劣化。設定→URL置換→署名では最終構造OK。

## 参照（2026-12-02確認）
- https://support.google.com/a/answer/81126?hl=ja
- https://hennge.com/jp/info/press/20240510_cmc/
- https://am.arara.com/news/one-click-unsubscribe
- https://www.skysnag.com/tools/one-click-unsubscribe-validator/
- https://puremail.ai/tools/list-unsubscribe-header-checker/
- https://www.rfc-editor.org/info/rfc8058/
- https://www.rfc-editor.org/info/rfc6376/
