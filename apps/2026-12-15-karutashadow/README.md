# KarutaShadow / 空札の影 (2026-12-15)
競技かるたの事前練習用。`index.html` をブラウザで開く。外部通信・依存ライブラリ・登録・保存サーバーなし。

## 市場・対象・差別化仮説
対象：競技かるた初心者、かるた部、日本語・古典学習者。全日本かるた協会は決まり字が読了ごとに変わると説明。国内の競技かるたONLINEはGoogle Playで5万以上のDLを表示。海外向け英語版Wasuramotiは10万以上（世界全体の累計で海外単独ではない）、Recite Karutaは決まり字の変化履歴も提供。英語圏向けの供給は確認できるが国別需要・支払意思は未検証。場札だけでの最短識別と、空札を含む全未読札での最短識別を並べ、早取りの原因となる競合空札を明示する学習用途を差別化仮説とする。
- https://www.karuta.or.jp/karuta/first-time/
- https://play.google.com/store/apps/details?gl=jp&hl=ja&id=jp.co.betacomputing.karuta
- https://play.google.com/store/apps/details?hl=en_US&id=karuta.hpnpwd.wasuramoti (2026-08-14更新)
- https://karuta.betacomputing.co.jp/recite/en-index.html
- https://potamo.net/kimariji （決まり字変化の既存Webツール）

## 使用法・モデル
場札番号を指定（1〜100、重複なし）し、読み終えた札を空札も含め順に記録。未読全体と場札のみの最短一意接頭辞、競合空札、短縮履歴、注意札絞込、クイズ、取消、50枚ランダム配置、JSON保存に対応。初期例は8枚中7枚注意、67番読了で2番が「はるす」から「はる」へ短縮。初期100首の決まり字・番号は https://hyakunin-issyu.com/kimariji の事実データと照合し、同ページの表記を採用（例：よを、かぜを）。全文は収録しない。接頭辞の文字モデルであり実音、札の位置・送り札・お手つき判定・競技効果・全競合機能は未検証。クイズは出題中に一覧を隠すが厳密な試験モードではない。英語UIは未実装。

## テスト・重複確認
`node test.cjs`: 100首の初期決まり字、字数分布、独立した最長共通接頭辞計算との500生成状態照合、固定例、異常入力6件に合格。`python test_browser.py`: システムChromiumでHTML直接読込、読了・取消・空札詳細・絞込・クイズ・JSON実ダウンロード・異常入力・ランダム配置・リセット・390px横溢れなし、JS例外/HTTP要求0件。実競技・他ブラウザ未検証。
専用ブランチ696項目名、関連README、karuta/決まり字/百人一首のコミット検索（各0件）を確認。全ソース網羅比較ではない。当初の冊子面付け案は既存FoldRescue等との重複を避けて不採用。直接Git通信はDNSエラー、連携経由で保存を試行。
