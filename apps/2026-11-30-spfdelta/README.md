# SPFDelta / SPF変更影響ラボ

2026-11-30 · MVP · IPv4静的スナップショット専用

## ターゲット・選定理由
メール基盤の運用担当者、DNS管理者、制作会社。SPFの変更で許可IPや参照予算が意図せず変化する問題を、公開前に検査する。国内ではIIJが10項目制限を案内。海外ではRFC 7208、Cloudflareの管理機能、SimpleVerifierなどが参照制限への需要を示す。市場規模・検索量・売上は未検証。

## 競合・差別化仮説
- IIJ FAQ: https://manual.iij.jp/dpf/help/102302518.html
- RFC 7208 (§4.6, §5.2, §6.1): https://datatracker.ietf.org/doc/rfc7208/
- Cloudflare: https://developers.cloudflare.com/dmarc-management/dns-lookup-limits/
- ipnawa（日本語、静的検証と公開DNS）: https://ipnawa.com/ja/spf/
- SimpleVerifier（公開DNSの参照カウンター）: https://simpleverifier.com/tools/spf-lookup-counter

既存の検証・カウンターに対し、対応部分集合内で変更前後の全IPv4アドレスをCIDR境界で分割し、passの増減、予算超過、個別の評価経路を比較する。静的検証自体は既存機能。差別化は比較と反例の提示に置く。2026-11-30調査。専用ブランチの既存ディレクトリ名、SPF/DNS/sender policyのコミット検索では直接の重複を確認できなかった（全ソースの精査は未実施）。

## 使い方
index.htmlを保存しブラウザで開く。初期サンプルまたはドメインと各レコードを変更し「全IPv4範囲を比較」。個別IPの経路とJSONを確認できる。依存ライブラリ、外部API、登録、通信、永続保存なし。入力を送信しない。

## 制限
各スナップショット100レコード、500項目、60,000文字。ip4/include/redirect/all、4種の修飾子のみ。参照先の全レコードを明示する。実DNSの状態・エラー・void lookup、IPv6、a/mx/ptr/exists、マクロ、exp、DMARC、SMTP配送は未対応。参照項目数は実DNSパケット数ではない。11項目目で停止。ループも予算で停止する。未対応は拒否。予約IPを含むアドレス数でありメール数ではない。運用変更の安全性は保証しない。

## テスト
- `node test.cjs`: 固定16件、生成200件合格。生成ケースは独立した256アドレス逐次評価と照合。全IPv4被覆、/0、CIDR境界、修飾子、include/redirect、10/11項目境界を確認。
- `python test_browser.py`: Chromiumで初期値（新規pass 256、喪失384）、個別経路、JSON実ダウンロード、フィルター、入力変更時無効化、未対応拒否、ループ、リセット、390px横溢れなしを確認。JS例外・外部HTTP要求0件。環境のfile://制限により同一HTMLをインライン読み込み。PlaywrightとChromiumが必要。
