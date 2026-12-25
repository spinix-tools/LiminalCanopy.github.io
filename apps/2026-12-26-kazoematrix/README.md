# KazoeMatrix / 助数詞の対照マトリクス
2026-12-26 · MVP v1.0 · index.html をブラウザで開く。登録・外部API・通信・永続保存なし。

**対象・選定理由:** 国内の日本語学校・初級日本語教師、海外の日本語学習者。外務省は2024年度に海外143か国・地域で400万人以上の日本語学習者を報告。国内向けにも助数詞クイズが存在する。競合は Nihongo.games（ゲーム）、HiKana（参照・音変化クイズ）、Kaunta（間隔反復）。市場規模・支払意思・学習効果は未検証。
- https://www.mofa.go.jp/mofaj/gaiko/culture/koryu/edu/
- https://nihongo.games/ja/ryou-counter/
- https://hikana.chat/tools/counters/
- https://play.google.com/store/apps/details?id=com.prpldevelopment.kaunta
- 読みの照合: https://www.laits.utexas.edu/japanese/joshu/counters/counters_english.php ; https://accent.u-biq.org/counter1.html

**差別化仮説:** 1/2/3/6/8/10 × 本・匹・冊・枚の24問で、同じ数字の助数詞間の正誤の混在を可視化。初回の記録を残して未解消誤答のみ再出題する。問題・解答の印刷も可能。混在は誤答パターンの観察であり原因・定着を証明しない。読みは代表的な形と一部異形のみ。発音・聴解・助数詞選択の能力は測らない。既存アプリ一覧と関連READMEを確認し、重複していたCSV往復監査案は不採用。全ソースの照合・競合の独占性確認は未実施。

**テスト:** `node test.cjs` 固定14アサーション＋シャッフル100回（各2アサーション）合格。`python test_browser.py` Chromium 390pxで24問、誤答復習、初回得点保存、問題・解答生成、再開始、横はみ出しなし、JS例外・ネットワーク要求ゼロを確認。印刷ダイアログはスタブ化、実印刷・他ブラウザ・教師による教材評価は未検証。Playwrightはテストのみ使用（アプリには不要）。

**次の検証:** 日本語教師5人に通常の助数詞表との比較を依頼し、誤答箇所を特定する時間と教材再利用意向を確認する。学習者の個人情報は収集しない。
