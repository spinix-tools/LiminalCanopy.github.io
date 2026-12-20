# SeedPair — 発芽比較・ペア試験
2026-12-20 / MVP。index.html をブラウザで開く。登録・外部API・依存ライブラリ不要。入力は端末内で処理し、CSVを明示的に保存できる。

**対象・選定理由**：家庭菜園、園芸教室、学校の自由研究。発芽条件のA/B比較では、同一トレイ内の種を独立した実験の反復として数えると過大評価につながる。サカタのタネの発芽率解説、国内の家庭発芽試験、海外の農家向けペア無作為割付解説は実務需要の手掛かり。市場規模・検索量・支払意思は未検証。

**差別化仮説**：国内の発芽率・播種量ツール、海外PlantedwellのA/Bトレイ記録、GerminaQuantの実験統計機能に対し、複数トレイのペア割付を生成し、発芽粒数でなくペアを検定単位にする小規模実験向けの厳密な割付検定に特化。既存の統計手法の応用であり、競合に同機能がないとは断定しない。

**使い方・モデル**：最大16ペア、各トレイ1〜200粒（全トレイ同数）。左右のA/Bを独立に無作為生成し、同一評価日の左・右発芽数を入力。未観察は空欄、ゼロとは区別。B−Aの発芽率差と各ペア差を表示。各ペアの差の符号反転全2^k通りの分布を整数DPで求め、絶対差が観測値以上の割付の割合を両側p値とする。事前評価日・独立等確率割付の確認がなければp値を非表示。CSVに配置と観察・確認状態を出力。架空例はA32/60、B44/60、差20pt、p=0.03125。

**テスト**：node test.cjs：生成300ケースの独立全列挙・差分照合600件、固定・異常8件の計608アサーション合格。python test_browser.py：Chromiumで架空例、確認解除、未入力拒否、CSVダウンロード、16ペア新規生成、390px幅、JS例外・外部HTTP要求0件を確認。HTML直接挿入による試験。実栽培、file URL、他ブラウザ、実市場は未検証。

**制限**：鋭い帰無仮説（個々のトレイへの処理効果なし）に対する割付検定。ペア間干渉なし、割付の独立性、評価日の事前固定、欠測なしを仮定。ランダム化の実施をアプリは証明しない。非有意は同等性の証明ではない。粒数の異なるトレイ、複数評価日、多群、観察後の試験設計変更、実験条件の安全性判定には未対応。既存747項目名および関連4件のREADMEを照合（SproutReserve、SeedMargin、SeedReserveは播種計画、GermIntervalは観察時点の比較）。全ソースの網羅比較は未実施。

**調査資料**（2026-12-20確認）
- 日本： https://sakata-tsushin.com/yomimono/howto_mitsuhashirieko/detail_349/ / https://plantersaien.com/germination-test/ / https://finitefield.org/tools/agri/seeding-rate-calculator/
- 海外： https://efao.ca/farmer-led-research/ / https://www.plantedwell.com/tools/seed-lab/ / https://cran.rstudio.com/web/packages/GerminaR/vignettes/GerminaQuant.html
