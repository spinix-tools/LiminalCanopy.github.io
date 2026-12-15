# CompostBand / コンポスト配合の幅
2026-12-15 · MVP · 日本語 · 依存ライブラリなし

## 対象と選定理由
庭型コンポスト利用者、市民農園、環境学習の参加者。墨田区の2026-06-11公表の助成利用者調査では49回答中6件がコンポスト購入。全国市場の推定ではない。米EPAの家庭向けガイドも炭素源、窒素源、水分、空気を基本条件としている。
- https://www.city.sumida.lg.jp/kurashi/kankyou_hozen/ondanka/ondanka_bousi/namagomisyorikianket.html
- https://www.epa.gov/recycle/composting-home
- https://www.city.sakai.lg.jp/kurashi/gomi/gomi_recy/recycle/taihika/ikigomiigainotaihika.html (2026-01-30更新)

## 競合と差別化仮説
Cornell の C/N 計算機（https://compost.css.cornell.edu/calc/2.html）、Wasteaware の配合計算・補正提案（https://wasteaware.org/tools/compost-calc/）が存在する。指定含水率の幅を全て満たす配合と中点のみを評価する配合の最小追加重量を比較する機能に特化。2026-12-15の検索範囲での仮説であり、独占性・市場規模・支払意思は未検証。既存700ディレクトリ名を確認、全コードは未照合。

## 使い方・仕様
index.html をブラウザで開く。基材の湿重量、追加2材料の湿重量上限、含水率上下限、乾物中のC・N質量%、目標上下限と刻みを入力。最大40,401候補を列挙し、最小追加湿重量（同点はAが少ない方）を選ぶ。JSON保存可。入力の外部送信なし。
水分は湿重量加重平均、C/Nは乾物重量で加重したC質量/N質量。各材料の含水率は独立に変動し、C・Nは固定。分母は正で各変数について線形分数関数なので極値は8頂点に存在する。最小性は指定刻みの範囲内のみ。初期値は架空で推奨配合ではない。衛生・熟成・温度・通気・容量・実地性能は判定しない。利用する方式の指示に従う。

## 検証
サンプル1,891候補：中点899件（最小340g）、全範囲387件（最小420g）。中点最小案の含水率上限62.39%は目標60%を超える。全範囲最小案は54.79〜59.79%、C/N30.92〜34.98。
- `node test.cjs`：300生成条件で中点・全範囲の独立不等式参照実装と一致（600比較）、異常6件、40,401候補境界、在庫ゼロ、サンプルに合格。
- `python test_browser.py`：Playwright + システムChromiumで同一HTMLを直接ロードし、計算・不成立・入力変更時の無効化・復帰・実JSON保存・異常入力・390px横溢れを検査。JS例外・外部HTTP要求0件。実地試験は未実施。
