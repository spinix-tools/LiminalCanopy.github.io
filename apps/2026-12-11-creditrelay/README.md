# CreditRelay / クレジット継承監査
2026-12-11 · v1.0 · 単体HTML。index.html をブラウザで開く。登録・外部API・有料サービス不要。

## 対象・市場・差別化仮説
教材制作者、編集者、デザイン制作会社、公開データ活用担当者。日本のCC Japanはクレジット表示を解説し、ジャパンサーチは二次利用条件を明示。海外のCreative CommonsはTASLを推奨。Wikimedia Attribution Generatorは表示文の生成、Typora Openverse Imagesは挿入時の表示行生成を提供する。需要の間接証拠であり、市場規模・支払意思は未検証。
- https://creativecommons.jp/faq/detail/
- https://jpsearch.go.jp/policy/available-rights-statements
- https://creativecommons.org/reusing-cc-licensed-content/
- https://lizenzhinweisgenerator.wikimedia.de/?lang=en
- https://extensions.typora.io/typora.openverse/

表示文を生成するのでなく、Web・印刷・スライド等の複数配布版について、素材ごとの必要項目が確認済みブロックから到達するかを検査。共通クレジット削除の影響と既存の補完候補を提示する。専用ブランチ597項目の名称と関連READMEを調査。CSV往復監査案、顕微鏡尺度監査案、時計姿勢計画案は既存作と重複していたため棄却。LicenseForkはOSSポリシー選択、CreditRelayは配布版別の表示記録監査。全ソースや競合全機能の比較は未実施。

## 使用方法・モデル
匿名の素材ID、必要項目(T題名/A作者/S出典/Lライセンス/M改変/Nその他)、表示ブロック、配布版ごとの使用素材と確認済み到達ブロックを空白区切りで入力。項目なしは -、未確認経路は ?。必要項目の和集合との差をビットマスクで計算。欠落、未確認、記録上充足を分け、削除により新たに失われる確認済み項目と個別補完候補を表示。最大100素材、100ブロック・1000登録行、50配布版・5000組。JSON保存。初期例は充足3、欠落2、未確認1、shared削除で新規欠落候補2組。

実名・URL・原稿・個人情報を入力しない。通信・永続保存なし。必要項目はユーザーが判断する。表示内容・正当性・実際のリンク到達・法的適合は検証しない。CC 4.0では題名が必須でない等の版差があるため、TASLは固定の法的ルールではない。候補は一つずつの補完可能性であり最小組合せではない。

## テスト
- `node test.cjs`: 固定例、異常8例、独立集合計算500例、5000組境界に合格。
- `python test_browser.py`: ChromiumでHTML直接読み込み、削除、フィルタ、JSON実ダウンロード、入力変更時無効化、異常入力、復元、390px幅を確認。JS例外・HTTP要求0件。file URLは環境管理者制限で拒否され未検証。実際の公開物、他ブラウザ、利用者評価は未検証。
