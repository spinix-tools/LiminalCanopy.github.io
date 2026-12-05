# BlendTile — 釉薬ブレンド秤量表
2026-12-05 / MVP. index.html をブラウザで開く（外部依存なし）。

## 対象と仮説
陶芸教室・個人工房・釉薬試験担当者。固形分濃度の異なる既存の原液を乾燥重量比で混ぜる試験の秤量ミスと在庫不足を減らす。国内の陶芸手帖は記録、釉式Yushikiは釉式計算、海外のGlazyはラインブレンドを解説し、Kilnwatch Glazeはブレンド機能を持つ。固形分補正・秤の刻み・許容誤差・全試料の在庫監査を一画面に集約する仮説。市場規模・支払意思・競合の全機能は未検証。
- https://www.tougeitecho.jp/
- https://apps.apple.com/jp/app/id6787324042
- https://help.glazy.org/testing/blending
- https://play.google.com/store/apps/details?id=com.pda88f7b1.kilnwatch_glaze

## 仕様
A/Bの固形分（乾燥残分の質量%）と湿重量在庫、目標乾燥重量、Bの乾燥重量比、反復数、秤刻み、許容誤差を入力。最大21比率×20試料。理想湿重量を各原液独立に最近接刻みへ丸め、推定乾燥重量・比率・誤差・不足を計算。CSV/JSON出力、印刷。比重とは異なる。全試料を個別秤量し、均質な原液と一定の固形分を仮定。丸めは個別湿重量誤差を抑える方式で、比率の大域最適化ではない。焼成色・化学・食器安全性・秤の実精度は判定しない。外部送信・課金・個人情報収集なし。

## 検証
- node test.cjs: 固定12アサーション、生成500ケースの丸め誤差・重量・比率・集計確認。
- python test_browser.py: ChromiumでHTML直接読込、CSV/JSONダウンロード、入力変更・不正入力・リセット・390px幅・JS例外/HTTP要求ゼロを確認。file URLは環境制限で拒否され、set_contentで検証。印刷ダイアログ、他ブラウザ、実物調合は未検証。
- 重複確認: 会話内の先行作品とGitHubコミット検索 glaze / 釉薬 / ceramic / BlendTile（0件）。appsディレクトリ一覧取得不可、網羅的比較ではない。
