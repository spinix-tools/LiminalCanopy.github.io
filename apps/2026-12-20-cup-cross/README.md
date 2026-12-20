# CupCross / 海外レシピ計量監査
2026-12-20 · MVP v1.0。index.html をブラウザで開く。外部依存・API・登録・外部通信・永続保存なし。個人情報は入力不要。

## 対象・選定理由・差別化仮説
海外レシピを使う家庭料理・製菓の利用者、在外邦人、和食を作る海外利用者。クックパッド公式ヘルプも国によるカップ容量の違いを明記。豪州では大さじ20mLが使われ、日本の15mLと異なる。国内のRecipe Measure、海外のConvertRecipe.com・CalculatorConvertは換算を提供。本作は出典規格が不明な場合に一つを決め打ちせず、規格ごとにレシピ全体の体積と基準材料に対する比率の歪みを検査する。検索流入を想定するが需要規模・支払意思・機能の独占性は未検証。
- 国内需要: https://www.cookpad.support/hc/ja/articles/36296185844505
- 豪州の計量: https://wealth.nna-au.com/feature/life-in-perth/98944/
- 国内競合: https://apps.apple.com/jp/app/recipe-measure/id6794355900
- 海外競合: https://www.convertrecipe.com/convert_US_to_Australian.php
- 海外競合: https://www.calculatorconvert.com/recipe-converter/

## 操作・制約
材料,数量,単位を1行ずつ入力（最大50行）。cup/tbsp/tsp/ml/go、整数・小数・分数・帯分数。元の規格4種、手持ち器具4種または実測値、倍率、基準行を設定。必要mL、換算後目盛、無換算の量差と相対比率差、規格間の範囲を表示。例えば豪州の水1cup・油2tbspは250mL・40mL、日本の器具を無換算で使うと200mL・30mL、油/水の比率は6.25%低下する。JSON出力・印刷対応。米国customaryと丸め表記240/15/5を分ける。合は180mL固定。混在規格、重量・密度、実際の丸め・計量誤差、味・品質は対象外。範囲は確率ではない。

## 検証
`node test.cjs`: 固定12件、独立式との乱数400件合格。`python test_browser.py`: Chromiumで規格変更、実測値、旧結果無効化、JSONダウンロード、無効入力、初期化、390px横溢れなし、ページエラー・外部HTTP通信0件を確認。file URLは環境で拒否されたため新規ページへのHTML挿入で検証。実調理・他ブラウザ・印刷実出力は未検証。
重複確認: 専用ブランチ746項目の名称と関連10件のREADME冒頭を照合。候補のフリッカー計算は既存FlickerWindow/ExposureWindowとの重複リスクから棄却。PanBatchは型への生地分配、BlendGridは陶芸配合、MeasureMarginは古着採寸。本作はレシピ計量規格の比較。全ソースの網羅比較は未実施。
