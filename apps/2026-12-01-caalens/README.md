# CAA Lens / 証明書更新の事前監査
2026-12-01 | MVP | 日本語 | 外部依存なし

## ターゲット・選定理由
複数ドメインを管理するWeb制作会社、SRE、ホスティング担当者。CAA変更後の証明書発行失敗や意図しない制限解除を、公開前に検出する需要を仮説とした。国内ではさくらのSSL・サイバートラストがCAA設定を案内。海外にはDNSVerdictの継承・ワイルドカード検査、TNAADOのオフライン構文検査がある。競合調査は公開機能説明に限定し、利用者数・支払意思・市場規模は未検証。
- https://help.sakura.ad.jp/ssl/2347/
- https://www.cybertrust.co.jp/ssl/support/caa.html
- https://dnsverdict.com/tools/caa-check/
- https://tools.tnaado.ca/dev/validators/caa-record-checker-generator/
- https://www.rfc-editor.org/rfc/rfc8659.html （基本ルール）

## 差別化仮説・機能
公開DNSの現状照会ではなく、変更前後の手入力スナップショットに対して複数SANを含む証明書要求を一括比較する。通常名とワイルドカードの差、最寄りのCAA応答、親への探索経路、新規不可・新規可・要確認を示す。空応答と欠落・照会失敗を区別する。既存359ディレクトリ名およびCAA/certificate authorization/DNSのコミット検索では直接重複を発見せず（全ソース未照合）。

## 使い方
index.htmlをブラウザで開く。サンプルを編集し「変更を監査」。名前 | empty / error または 名前 | flags | tag | value（引用符なし）を1行ずつ入力。CNAME追跡済みのクエリ応答を指定し、応答なしの上位名も明示する。要求はID | CA識別子 | SANリスト。各入力500行・10万文字以内、要求あたりSAN50個、画面全体500個。JSON保存可。外部通信・永続保存・登録なし。個人情報・秘密情報を入力しないこと。

## テスト（実行済み）
node test.cjs: 既知16例、不正入力5例、複数SAN1例、基本ポリシー64組合せが合格。
python test_browser.py: ChromiumへのHTMLインライン読込、サンプル（新規不可2・新規可1・要確認0）、JSONダウンロード、旧結果無効化、エラー、リセット、390px横溢れ検査、JS例外・HTTP要求0件。全合格。ブラウザテストにはPython Playwrightと/usr/bin/chromiumが必要。

## 制限
基本CAAルールの静的モデルであり発行成功を保証しない。未知タグや該当CAのパラメータ付き許可は保守的に要確認。完全なゾーン構文、DNS問い合わせ・CNAME自動解決、DNSSEC、TTL、CA固有仕様、例外、実発行は対象外。実際のCA識別子・設定は公式資料と照合すること。実ユーザー検証・市場性は未検証。
