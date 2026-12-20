# ReleaseRelay / 発売延期ストレステスト
2026-12-20 · MVP v1.0 · index.html をブラウザで開く。登録・外部API・依存ライブラリなし。

## 対象・選定理由・差別化仮説
国内外のフィギュア・模型・グッズ予約購入者。あみあみ国内本店は同月予約の同梱と延期時の注文分割を明記。海外向けAmiAmiは異なる発売月の同梱不可、予約品の送料見積不可を案内。HLJは異なる月も保管・同梱できる別方式。タクログ（国内向け）、Archive 8、MyFigureListなどは予約・発売月・費用管理を提供。海外MFCの2026年の公開スレッドにも月別予算の手作業管理が見られる。登録不要で、延期による同梱分割と月別支払額の同時変化を全探索することを差別化仮説とする。需要規模、支払意思、競合全機能は未検証。
- https://www.amiami.jp/top/page/t/faq.html
- https://support.amiami.com/hc/en-us/articles/360004652192-Can-I-combine-split-my-orders
- https://support.amiami.com/hc/en-us/articles/360032895231-How-to-Obtain-a-Shipping-Estimate (2026-09-29更新)
- https://support.hlj.com/hc/en-us/articles/115002359693-Private-Warehouse
- https://play.google.com/store/apps/details?hl=ja&id=kr.nocodefactory.takulog
- https://apps.apple.com/jp/app/archive-8-figure-tracker/id6829593099
- https://myfigurelist.com/app
- https://myfigurecollection.net/thread/23128

## 操作・仕様
店舗名|固定送料、商品名|店舗|発売月|未払い額|延期可0/1 を入力。最大16店舗・16商品、24か月、JPY整数。延期可の商品は予定月か翌月の二択、同店舗同月につき1発送として全2^kシナリオを計算。予定総額、最大総額、最大送料増、予算超過シナリオ数、月別最大額とその延期例、JSON出力。月別最大値は別々のシナリオであり合算不可。サンプル: 8通り、予定42,800円、最大43,600円、2月最大42,000円、予算超過4通り。入力はメモリ内のみ。実送料、保管型店舗、決済日、税・為替、確率、発売情報の自動取得は対象外。

## 検証・重複
- node test.cjs: 固定例、異常入力7件、独立再帰列挙との300入力照合、16商品65,536シナリオ境界合格。
- python test_browser.py: Chromiumで初期表示、入力再計算、異常入力、リセット、JSON実ダウンロード、390px幅、JS例外・HTTP要求0件。file URLは環境制限で拒否され、HTML直接挿入に代替。他ブラウザ、実注文は未検証。
- 専用ブランチapps 741項目の名称と関連5件のREADMEを確認。字幕案は既存作と競合するため棄却。全ソースの重複検査は未実施。
