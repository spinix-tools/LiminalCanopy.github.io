# SchemaFork — oneOf 反例ラボ

2026-11-30 / v1.0. `index.html` をブラウザで開く。外部ライブラリ・通信・アカウント不要。

## ターゲットと選定理由
API設計者、OpenAPI利用チーム、QA担当者。oneOf はちょうど1分岐への一致を要求し、複数一致も0一致も無効。既存の正常サンプルだけでは重複や空白が見つからないことがある。

- 国内の技術解説: https://zenn.dev/moozaru/articles/c60b53826aa3bf 、 https://qiita.com/opengl-8080/items/bb56a47de272ec16af3d
- 仕様解説: https://json-schema.org/understanding-json-schema/reference/combining
- 海外競合: https://ajv.js.org/json-schema （汎用検証）、 https://www.openworkstand.com/json-schema-validator （検証・例生成）、 https://github.com/ibm/jsonsubschema （包含関係解析）
- 差別化仮説: 手持ちのデータの検証ではなく、平坦なオブジェクトの全代表同値類を探索し、0/1/複数一致の具体的JSONと分岐単独到達性を提示する。日本語UIとローカル処理で開発時の検査に特化。市場規模・検索量・有料需要・独占性は未検証。
- 重複確認: 専用ブランチの322アプリの名称と、oneOf・schema・SchemaForkのコミット検索（各0件）。全ソースの照合は未実施。

## 実装と制限
ルートおよび分岐は type:object、required、properties、additionalProperties（boolean）、プロパティは type（string/number/integer/boolean/null）、const、enum。title/descriptionは注釈。ルートにoneOf（2〜8分岐）。未知キーワードを拒否。
明示リテラル、残りの型ごとの代表値、欠落を列挙し、各プロパティで同じ制約真偽ベクトルを持つ値を集約。未知の名前は有無だけを代表化する。ルート適合オブジェクトの一致集合を全探索する。結果は同値類の代表数であり頻度ではない。上限12名前、100,000組合せ、40,000文字。入れ子、配列値、参照、数値範囲、正規表現、OpenAPI独自キーワードは非対応。対象はJavaScript Numberで表現される有限数値（整数は安全整数）の平坦なスカラーオブジェクト。JSON.parse の丸め・重複キーの後勝ちに注意。一般のJSON Schemaの証明ではない。実データではなく合成スキーマの使用を推奨。

## 検証結果
`python test.py`（Node.js、Python jsonschema、Playwright、Chromium /usr/bin/chromium が必要）。
- 固定9/9、乱数250/250: Python Draft202012Validatorによる独立有限標本の一致集合と証拠JSONの照合。
- Chromium: 重複/修正サンプル、JSONダウンロード、入力変更で旧結果の無効化、非対応キーワード拒否、HTML文字列の非実行、390px表示、JS例外・HTTP要求各0件。環境制限でfile URLではなく同じHTMLをset_contentでロード。
- 実API・他ブラウザ・任意精度JSON数値は未検証。

保存対象: `hourly-app-lab/apps/2026-11-30-schemafork/` の新規ファイルのみ。mainへの変更なし。
