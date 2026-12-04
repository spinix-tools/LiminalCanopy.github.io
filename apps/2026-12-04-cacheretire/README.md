# CacheRetire / DNS切替監査
2026-12-04 · MVP。index.htmlをブラウザで開く。通信・登録・外部依存なし。

## 対象・選定理由
Web制作会社、SRE、DNS運用者。国内ではAWS日本語資料がTTL短縮とロールバックを推奨。海外にはTTL切替計画と実DNS伝播検査の専用ツールが存在する。運用課題の傍証であり市場規模・支払意思は未測定。
- https://docs.aws.amazon.com/ja_jp/Route53/latest/DeveloperGuide/best-practices-dns.html
- https://stevenli-phoenix.github.io/toolbox/dnscutover.html （切替手順）
- https://starlighttools.org/infrastructure/dns-ttl-propagation-calculator （ロールバック・期限の評価）
- https://www.nslookup.io/dns-propagation-checker/ （実DNS照会）

## 差別化仮説・操作
単一の切替期限ではなく、任意のTTL変更・切替・再切替と宛先の稼働区間を突合し、停止宛先が返り得る全区間を検出する。競合の全機能は未調査。既存434ディレクトリ名と関連5 READMEを確認。CorsAfterglowはCORS事前確認の個別操作履歴であり、本作はDNS応答の任意取得位相と宛先稼働区間の監査。全ソース未照合。
時刻,宛先ID,TTL と 宛先ID,稼働開始,稼働終了 を各最大200行入力。半開区間、整数秒、最大1000万秒。サンプルではBのTTLを早期復元してからAへ戻すため、B停止後の700〜1200秒に衝突。修正例は早期復元を除き衝突0。JSON保存可。

## モデル・制限
権威応答区間 [s,e) とTTL dから可能応答区間 [s,e+d) を構成し、同一宛先ごとに和集合を取り、稼働区間を差し引く。直接取得も含む。開始前は最初の設定が安定していたと仮定し、異なる過去のキャッシュは対象外。検査終了で打ち切る。負キャッシュ、CNAME、複数RR、serve-stale、伝播遅延、実クライアントのキャッシュ実装は対象外。衝突時間は可能性の和集合で、実停止時間・確率ではない。稼働区間の正しさは利用者が確認する。安全保証なし。実ドメイン・IP・秘密情報は不要。

## テスト（実行済み）
- node test.cjs: 固定5検査、生成500シナリオ・38,700宛先/時刻検査を独立した取得時刻列挙と照合し合格（観測刻み0.5秒、取得刻み0.25秒）。
- python test_browser.py: Chromiumで同一HTMLのインライン読込、サンプル、修正例、JSON実ダウンロード、旧結果無効化、不正入力、リセット、390px幅、JS例外・HTTP要求0件。合格。実DNS、他ブラウザ、最大負荷、実ユーザー需要は未検証。
