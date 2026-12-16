# RoastGuard / 焙煎前ブレンド設計 v1.0
2026-12-16。index.html をブラウザで開く。登録・外部通信・依存ライブラリなし。

## 対象・選定理由・差別化仮説
自家焙煎愛好家、小規模ロースター。国内の富士珈機は焙煎による重量減を説明し、ブレンドノートは配合・在庫計算を提供。海外ではToolSorcererが豆別の減量を考慮した焙煎後配合、Ambexが焙煎前/後配合、CoffeeHQが重量減と秤誤差の範囲、Cropsterが業務用ブレンド管理を提供する。需要の手掛かりだが市場規模・支払意思は未検証。本作は焙煎前の固定総重量で、豆別の歩留まりの範囲を考慮し、最悪の焙煎後比率誤差を最小化する。日本語検索流入を想定。競合に同等機能がないとは断定しない。
- 国内: https://fuji-royal.jp/faq/1542/ ; https://apps.apple.com/jp/app/id6767263768
- 海外: https://www.toolsorcerer.com/coffee_roast_blend_planner ; https://www.ambexroaster.com/tools/blend ; https://coffeehq.app/tools/roast-loss-calculator ; https://help.cropster.com/using-roasting-intelligence/how-to-create-blends-in-roasting-intelligence (2026-02-24更新)
- 既存730ディレクトリ名と関連READMEを調査。陶芸配合・フィルム収納案は先行作品との近接から不採用。BlendTile/BlendGridは陶芸試験の秤量。本作のcoffee/roast/焙煎/ブレンドのコミット検索は0件。全ソースの意味的比較は未実施。

## 操作・モデル
2〜4種類、各豆1刻み以上、総重量÷刻みは最大100。目標比率、歩留まり下限・上限、在庫、最低焙煎後重量を入力。全整数配合を列挙し、在庫と最低重量を満たす候補から、各豆の最悪比率誤差（ポイント）の最大値を最小化する。同値なら最低重量の大きい案を選ぶ（浮動小数点許容差あり）。豆iの比率下限は自身の歩留まり下限、他豆の上限で計算し、上限は逆。単純生豆比率案と比較。JSON・印刷。初期例：250/150/100g → 240/160/100g、最大誤差3.14 → 1.78pt。入力範囲は独立に変動可能と仮定。範囲は信頼区間でなく、実混合焙煎の歩留まり・味・品質・機器容量・安全を保証しない。実機・印刷実出力未検証。サンプルは架空。

## テスト
node test.cjs：独立した整数配合および全歩留まり端点列挙300件（成立207、不成立93）、最大156849候補、異常入力8件、合格。python test_browser.py：Chromium/PlaywrightのHTML直接ロード（file URLは環境制限）で初期表示、結果無効化、許容誤差超過、在庫不足、異常入力、リセット、JSON実保存、390px幅、JS例外・外部HTTPなしを確認。
