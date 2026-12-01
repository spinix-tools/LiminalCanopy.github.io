# OrderWitness — 照合順序の移行監査 (2026-12-01)

`index.html` をブラウザで開くだけ。登録・外部通信・ライブラリ不要。架空の商品名や識別子を入力し、旧・新の照合設定を選んで監査する。最大400行（各256 UTF-16単位）、79,800ペア。逆転・新規同順位・同順位の分離を分類し、安定ソート順位差と全変更ペアのJSONを出力する。表は最大500ペアを表示。空行は除外し、空白と重複行は保持する。

## ターゲット・需要・差別化仮説
ECの多言語商品一覧、フロントエンド開発者、移行QA担当者。日本語圏ではかな・全半角・数字付き商品名、海外ではアクセントや大小文字による順序差が課題になる。国内の PostgreSQL 日本語文書、海外の PostgreSQL 文書・CYBERTEC の解説は照合規則の変化が順序やインデックスに影響することを示す。Nears.me は1設定とコード単位順の比較、ToolsFYI は2文字列の比較を提供。任意の2設定で全ペアの関係変化を分類し、順位変動では見落とす同順位化を報告する点を差別化仮説とする。市場規模、利用者数、支払意思は未検証。

- 国内: https://www.postgresql.jp/document/17/html/collation.html
- 海外: https://www.postgresql.org/docs/18/collation.html
- https://www.cybertec-postgresql.com/en/icu-collations-against-postgresql-data-corruption/
- https://tools.nears.me/locale-sort-tester/
- https://www.toolsfyi.com/tools/developer-tools/locale-string-order-comparator

重複調査: 専用ブランチの357ディレクトリ名と collation / collator / 照合順序 / sort order のコミット検索（各0件）。直接の重複は確認されなかったが全ソース比較は未実施。

## テスト結果
- `node test.cjs`: 350生成ケースで localeCompare と順位の直接計数による照合、11境界・既知例検査、全合格。最大400行・79,800ペアを確認。比較エンジン自体の独立検証ではない。
- `python test_browser.py`: Chromium (Playwright、環境の /usr/bin/chromium)、HTMLインライン読込でサンプル、フィルタ、JSONダウンロード、入力変更時の無効化、HTML非実行、未対応ロケール、390px幅、JS例外・外部HTTP要求0件を確認。初回の横溢れを修正後に再試験合格。
- サンプル10行: 45ペア中逆転4、新規同順位9、分離0、変化なし32、順位変動8行（Node実測）。

## 制限
実行環境の Intl.Collator に依存し、DBの照合や別ICU版の完全再現ではない。同順位は文字列同一性やDBの一意制約違反を証明しない。順位は同順位を入力行順で解決する。実データを送信・保存するサービスはなく、JSONは端末内にのみ保存。個人情報を入力しないこと。追加有料APIなし。
