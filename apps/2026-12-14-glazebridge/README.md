# GlazeBridge / 焼成比較の試験片計画
2026-12-14 | MVP | Japanese UI

## ターゲット・選定理由
陶芸工房、陶芸教室、釉薬の試験片を継続的に作る個人。国内には陶芸手帖や窯ノート、海外にはGlaze Test TilesやGlazimoがあり、試験片の記録・比較・計画への需要の手掛かりになる。ただし市場規模・支払意思・利用者調査は未検証。

- 国内: https://www.tougeitecho.jp/ （工程・釉薬・焼成記録）
- 国内: https://apps.apple.com/jp/app/id6763672639 （窯ノート、試験片比較）
- 海外: https://play.google.com/store/apps/details?id=nl.oomny.glazimo （Glazimo、試験マトリクス・焼成記録）
- 海外: https://apps.apple.com/jp/app/glaze-test-tiles/id6837682714 （Glaze Test Tiles、記録・比較）

## 差別化仮説
記録や全組合せの生成ではなく、次回の焼成で何を再試験すれば予算内で最も多くの過去の焼成と直接比較できるかを求める。条件IDを固定し、利用不可条件も指定可能。既存サービスに同じ最適化がないとは断定しない。直近作品とは用途が異なる。GitHubコミット検索（glaze、陶芸、test tile、GlazeBridge、kiln）は各0件、apps一覧取得は失敗したため全件の重複確認は未完了。

## 使い方・実装
index.htmlをブラウザで開く。タブ区切りの焼成ID・試験条件IDを入力し、枚数と除外条件を指定。最大300行、12焼成、80条件、12枚。ビットマスクDPで被覆数最大・同数なら枚数最少の厳密解を計算し、全焼成を被覆する最少枚数も表示。JSON保存・印刷対応。外部API、通信、自動保存、登録なし。

## テスト
- `node test.cjs`：サンプル6 assertions、独立全列挙500ケース、異常入力8ケース、12焼成/80条件境界、合格。
- `python test_browser.py`：ChromiumでHTML直接読込、予算変更、旧結果無効化、JSONダウンロード、除外、不正入力、HTML文字列の非実行、390px幅、合格。JS例外・HTTP要求0件。Python Playwrightと/usr/bin/chromiumが必要。
- サンプル：2枚で4/5焼成、3枚で5/5焼成。透明1を除外すると全被覆不可。

## 制約
同一条件IDが実際に同じ試験条件を表すことが前提。各条件は1枚、コストは等しい。被覆は比較候補であり、因果推定・発色予測・安全性・窯の運転を保証しない。反復数、窯内位置、測定誤差、材料の適合性、実地試験は対象外。同率解は一つのみ出力。

English: An offline planner for choosing repeat glaze test tiles that maximize direct coverage of past firings under a fixed tile budget. It does not predict glaze outcomes.
