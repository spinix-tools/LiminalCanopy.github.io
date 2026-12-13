# PurgeWitness / 豆の切替・残留監査
2026-12-14 · MVP · index.html をブラウザで開く。登録・外部依存・外部送信・自動保存なし。

## 対象・選定理由・競合
家庭のエスプレッソ愛好家、コーヒー教室、グラインダーを比較する小規模店舗。日本の2025年コーヒー消費量は397,272トン（全日本コーヒー協会、2026-12-10需給表更新）。米国NCAの2026年6月調査では成人の48%が前日にスペシャルティコーヒーを飲用（9月15日発表）。広い市場の指標で、アプリの直接需要・課金意欲ではない。
- https://coffee.ajca.or.jp/data/
- https://www.prnewswire.com/news-releases/nca-coffee-tops-beverage-charts-again-specialty-coffee-hits-new-high-302878684.html
- 国内向け競合: https://www.gamebob.dev/ja/utilities/categories/coffee/coffee-grinder-dose-retention-calculator/ （投入・回収差、コスト）
- 海外: https://feutex.com/tools/coffee-grinder-retention-test/ （重量差・パージ量）、https://burrscout.com/tools/coffee-grinder-bean-switch-carryover-planner/ （完全混合仮定による残留推定）
- 課題の根拠: https://www.baratza.com/en-us/blog/product-guides/switching-grind-settings-with-confidence 、https://pmc.ncbi.nlm.nih.gov/articles/PMC11402325/
差別化仮説：完全混合を仮定せず、質量だけから識別可能な旧豆量の上下限を表示し、独立の組成観測を追加すると範囲がどこまで狭まるか検査する。競合全機能、需要規模、支払意思、実機は未検証。既存668項目の名称と関連4件のREADMEを点検（全ソース比較ではない）。BAISAは焙煎、PurgePathは3D印刷。

## 操作・モデル
開始時の旧豆残量、各回の新豆投入量・回収量、任意の独立した旧豆回収量区間、比較用割合上限を入力する（最大80行、重量は0〜100g、1mg刻み）。初期残量は全て旧豆、以後は新豆のみ、回収以外の質量移動なし。残留旧豆量の区間を前進・後退伝播し、各回の可能な旧豆回収量の上下限を算出。矛盾を拒否し、JSON・印刷出力。全行の端点が同時に実現するとは限らない。架空例：初期1g、2gを2回パージ、18g回収。重量のみでは最後の旧豆割合0〜5.556%、最初2回の旧豆量下限が0.6g/0.3gなら0〜0.556%。観測値を重量差から推定しない。計量誤差・飛散・水分・実測組成・味は対象外。健康上の安全確認には使用不可。

## 検証
node test.cjs：独立した履歴全列挙2000件（成立658件）、不正8件、サンプル・80行境界に合格。python test_browser.py：環境内ChromiumでHTML直接読込、サンプル切替、JSONダウンロード、入力変更時の無効化、矛盾・HTML文字列拒否、390px横溢れ検査。JS例外・外部HTTP要求0件。実機・他ブラウザ・印刷実行は未検証。
