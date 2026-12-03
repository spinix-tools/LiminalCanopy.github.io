# SeedReserve — 残り種の発芽試験
2026-12-03 / MVP。index.htmlをブラウザで開く。外部ライブラリ・通信・登録不要。

対象：家庭菜園、種子交換会、園芸教室。余った種の発芽試験は在庫そのものを減らす。日本のJAあつぎの余り種保存解説と、米国UAFの無作為発芽試験手順が需要の手掛かり。市場規模・支払意思は未検証。

差別化仮説：発芽率計算、ISTAの信頼区間、Seed Vigorの慎重な播種計画と異なり、有限在庫から試験粒を除いた残数の片側下限を直接算出し、試験開始前に候補粒数ごとの必要発芽数を比較する。独占性は未確認。

- 日本： https://www.ja-atsugi.or.jp/learn/garden/kateisaien/2022/11.html
- 海外： https://www.uaf.edu/ces/publications/database/gardening/procedures-wet-towel-germ.php
- 競合： https://www.seedtest.org/en/services-header/tools/germination-committee/germination-toolbox.html / https://www.bioexplorer.net/seed-germination-calculator/ / https://apps.apple.com/ca/app/seed-vigor/id6834466090
- 数理： https://www.samplingbook.manitz.org/articles/samplingbook-Sprop.html

モデル：N≤500、固定nの単純無作為非復元抽出、潜在発芽状態が固定。Xの超幾何上側確率がαより大きい最小の総発芽可能数Mを整数二分探索し、M−xを残数の片側信頼下限とする。BigIntで確率比較を厳密化。試験粒は全て在庫から除く。試験数比較は事前計画専用で逐次検定ではない。生育・休眠・保存劣化・認証試験は対象外。

サンプル：60粒中10粒試験、8粒発芽。残50粒、95%片側下限23粒、目標30粒は未確認。10粒試験なら10粒発芽、20粒試験なら19粒発芽が必要。

検証：node test.cjs（独立部分集合列挙825下限、1320被覆率、1155計画閾値、6不正入力に合格）。500粒・250粒試験も処理確認。python test_browser.py（Chromium、同一HTML読み込み、編集・JSON保存・不正入力・リセット・390px・外部HTTP要求0・JS例外0）。file URL直接起動は管理制限で未確認。英語UI、実栽培、他ブラウザ未検証。
