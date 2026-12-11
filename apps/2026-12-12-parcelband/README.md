# ParcelBand / 発送サイズ境界チェック
2026-12-12 / MVP v1.0 / `index.html` をブラウザで開く。依存ライブラリなし。

## 対象・選定理由・差別化仮説
小規模EC・フリマ発送者、出荷QA担当。国内ではヤマト運輸が寸法と重量の両方でサイズ区分を定め、日本郵便も3辺計と重量の上限を設ける。海外ではDHLが集荷後に再計測・再計量する旨を説明。測り直しによる区分変更を発送前に検査する用途を想定した。
- 国内公式: https://www.kuronekoyamato.co.jp/ytc/customer/send/search/payment/size/ / https://www.post.japanpost.jp/service/send/domestic/delivery/yu-pack/
- 海外公式: https://express-resources.dhl.com/jp-dhlexpress_FAQ_shipping.html / https://www.dhlexpress.nl/en/faq/shipping/how-do-i-calculate-volumetric-weight
- 国内競合: https://shibahub.jp/tools/parcel-size-calculator / https://itembox.jp/convert/fleamarket （単一荷物のサイズ判定・送料等）
- 海外競合: https://www.tcs-i.com/dim-weight-calculator/ （複数社・箱サイズ別の容積重量比較）
差別化仮説：箱選びや公称値の計算ではなく、梱包済みの荷物最大200件の測定誤差を一括検査し、国内サイズ・容積重量モデルの上下限、公称宅急便区分を維持するための残余を明示。市場規模、支払意思、同等機能の不存在は未検証。既存614アプリの名称と関連9件のREADMEを確認。ハコ境界・ハコ余白・箱たしかめ・箱あわせは箱選定・配置計画が中心。全ソース比較は未実施。

## 使い方・仕様
1行に長さmm, 幅mm, 高さmm, 重量g（梱包込み）の正整数を入力。各辺±mm・重量±g、容積重量係数、切上げ刻みを設定し検査。各変数を独立な確定範囲として下限（最低1）と上限を評価。単調性により両端での区分が一致すれば範囲内も同じ。容積重量[g]=外寸mmの積/係数。実重量と大きい方を指定刻みに切上げ。初期5件では4件で少なくとも1指標が変動、1件はゆうパックの上限を超え得る。JSON保存・印刷対応。入力の外部送信・永続保存・個人情報収集・追加API・課金なし。住所等は入力しないこと。

## テスト・制限
`node test.cjs`：独立BigInt参照計算と500生成ケース・8,000端点組合せを照合、固定サンプル、200行境界、異常7件に合格。`python test_browser.py`：Chromiumで初期結果、JSON実ダウンロード、入力変更時無効化、誤差ゼロ、不正入力、リセット、390px横溢れなし、JS例外・外部HTTP要求0件を確認。file URLは管理者制限で拒否されたため同一HTML直接読み込みで代替。
宅急便は通常荷物のサイズ表・最長辺170cm、ゆうパックは通常サイズと25kg上限のみ。天地指定・地域・契約・取扱品・現物形状・運賃・実受付・実測・実印刷・他ブラウザは未検証。容積重量はDHLの係数を初期値にした独立参考モデルで、特定社の請求額や全重量帯の丸めを再現しない。誤差は統計的信頼区間でなくユーザー指定上限。
