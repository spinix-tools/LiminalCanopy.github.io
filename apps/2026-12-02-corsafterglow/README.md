# CorsAfterglow / CORS切替シミュレーター
2026-12-02 · v1.0。index.html をブラウザで開く。登録・外部API・入力送信なし。

## 対象・選定理由
フロントエンド/API開発者、SRE、QA、Web制作会社。国内のMDN日本語解説とQiitaの実践記事はプリフライトとキャッシュを扱う。海外には実通信型とローカル型のCORS診断がある。需要の間接指標であり利用者数・市場規模・課金意向は未測定。
- 日本: https://developer.mozilla.org/ja/docs/Glossary/Preflight_request
- 日本: https://qiita.com/namasa/items/36058ba16695169ebb42
- 海外競合: https://httpstatus.com/cors-tester/ （実OPTIONS検査）
- 海外競合: https://quickcoderhub.com/cors-simulator/ （ローカル設定検査）
- 仕様: https://fetch.spec.whatwg.org/#cors-preflight-fetch 、 https://fetch.spec.whatwg.org/#cors-preflight-cache 、 https://fetch.spec.whatwg.org/#cors-check

## 差別化仮説
単一リクエストの設定検査ではなく、旧設定・TTL短縮期間・新設定の時系列と独立クライアントの操作履歴を比較する。キャッシュを利用した場合と毎回新規確認した場合の送信判定差を示し、実応答の読取判定と区別する。切替前のTTL短縮時期のレビューに特化。競合の全機能・市場独占性は未確認。既存374ディレクトリ名と関連4 READMEを確認し、直接重複を発見しなかった（全ソース照合なし）。

## 操作・モデル
固定の仮想リクエスト1種、最大500操作・100 ID、同時刻は入力順。OPTIONSの許可は必要な仕様判定済みの真偽値として入力。実応答のCORS許可は別設定。各IDに独立したキャッシュ、TTLの上限・短縮期間・手動消去、期限到達時の失効、実応答拒否時の消去をモデル化。差分フィルタ、JSON出力。初期例では時刻30に旧許可が残るAのみ本リクエスト送信可・応答拒否。TTL短縮を時刻0にすると送信判定差1→0。実通信・実データ・秘密情報は不要。

## テスト
- node test.cjs: 固定14検査、独立履歴参照500シナリオ・20,000操作の送信/読取判定照合に合格。
- python test_browser.py: Chromiumで実HTMLをset_contentし、サンプル、絞り込み、JSONダウンロード、TTL変更、旧結果無効化、不正入力、390px幅を検証。JS例外・HTTP要求0。管理制限によりfile URL直接起動は未検証。

## 制限
実ブラウザのCORSネットワーク処理の再現試験ではない。固定のリクエスト形状・キャッシュキーのみ。異なるメソッド/ヘッダー/URL/資格情報モードのキャッシュ共有、早期削除、通信障害、HTTPキャッシュ、リダイレクト、個別ブラウザ差、認証認可は対象外。TTLは解釈済みの整数（省略時の標準値は5秒）。送信判定は実サーバーでの処理や副作用の発生を保証しない。CORSはサーバー認可・CSRF対策の代替ではない。
