# PluralCover — 多言語数値テスト設計 / 2026-11-30

## 対象・選定理由
日本の海外展開EC・SaaS・翻訳QA、海外のi18n開発者。言語ごとに基数・序数カテゴリが異なるため、英語の1/2だけでは分岐テストを網羅できない。実需の手掛かりは以下。市場規模・支払意思・検索量は未検証。
- 国内向け資料: [MDN 日本語 Intl.PluralRules](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Global_Objects/Intl/PluralRules)
- 海外: [i18next Plurals](https://www.i18next.com/translation-function/plurals)、[Unicode CLDR](https://cldr.unicode.org/index/cldr-spec/plural-rules)
- 競合: [BQTools](https://www.bqtools.com/specialist/icu-plural-rule-preview/) は指定値の分岐プレビュー、[KivTools](https://kivtools.com/i18nchecker/) はICU構造比較、[ICU Syntax](https://icusyntax.com/) はメッセージ編集・プレビュー。

## 差別化仮説・使い方
index.html をモダンブラウザで開く。最大8ロケール、整数0〜1500、追加値500件、基数/序数、最大小数桁を指定。ブラウザのIntl.PluralRulesで各数値の分岐を算出し、候補集合中の観測カテゴリを全て覆う共通テスト値の最小集合を探索する。貪欲法の実行可能解を上界、各ロケールの残りカテゴリ数の最大を下界とする分枝限定。20,000ノード上限に達した場合は暫定解と明記。未観測カテゴリ・実行ロケール・JSON出力あり。登録、通信、外部API、永続保存なし。過去340ディレクトリ名およびplural/i18n/PluralCoverのコミット検索で直接重複を発見せず（内容全件の確認ではない）。

## 検証結果
Node 22.16.0: 500生成集合の独立全列挙との最小性・網羅性照合、サンプルと6境界/入力検査に合格。初期35候補から7値（0, 0.5, 1, 2, 3, 21, 1000000）で5言語16カテゴリを網羅、最小性確認。Chromium: 同一HTMLをインラインロード（file URLは環境で拒否）、JSONダウンロード、入力変更、未観測表示、エラー、リセット、390px横溢れなし、JS例外・外部HTTP要求0件。`node test.cjs`、`python test_browser.py`（Playwright/Chromium導入済み環境）で再現。

## 制限
有限候補集合と実行環境のIntl/CLDRに限定。末尾ゼロの文字列表現、翻訳文の品質、ICUメッセージの明示値分岐、i18next独自分岐、実際のアプリの動作は対象外。海外UIの全面翻訳と利用者調査は未実施。追加課金なし。
