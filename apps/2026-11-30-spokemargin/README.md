# SpokeMargin / スポーク長・リム交換の余裕監査
2026-11-30 · MVP · 日本語 · 単独HTML（登録・依存・外部通信なし）

## 対象・選定理由
手組みホイールの工房・愛好家。リム交換時に、測定ERDの誤差まで考慮して候補スポーク長を比較する。国内向けのスポーク長計算機・測定解説、海外のメーカー・専門学校・工房の計算機は実務需要の間接証拠。利用者数・市場規模・支払意思は未検証。
- 日本: [無題のホイール](https://sqm.jp/Spokes.html)（左右長・重量）、[自転車探検](https://jitetan.com/spoke-length.html)（計算・測定方法）、[DT Swiss 日本語](https://www.dtswiss.com/ja/components/spokes-and-nipples/spokes/dt-complite)（公式計算・交換案内）。
- 海外: [UBI](https://bikeschool.com/resources/spoke-calculator/)（測定精度と長さ計算）、[Outset](https://outset.bike/spoke-length-calculator/)（部品データ・ニップル補正）、[BikeRatio](https://bikeratio.com/calculators/spoke-length/)（長さ・角度・張力比）。2026-11-30確認。

## 差別化仮説・使い方
index.htmlを開く。旧・新ERD、測定誤差、左右ハブ寸法、候補長、短過ぎ・長過ぎの許容差を入力し、監査する。必要長の区間が許容区間に完全包含・部分交差・不交差かを可視化。左右別の旧新差、候補との差、JSON保存・印刷。単一の推奨長でなく測定余裕を検査する点に価値を仮定。競合の全機能は未確認。専用ブランチ325アプリ名、関連3語のコミット検索、関連README、直近履歴を確認。DMX案は既存PatchAnchorに近いため不採用。自転車関連ShiftWeaveは変速比較で別用途。全ソース未照合。

## 計算モデル・制限
L = hypot(R-r*cos(a), r*sin(a), d) - h/2、a=4π*cross/総穴数。R=ERD/2、r=PCD/2、d=フランジ中心距離にリム穴オフセットを反映、h=フランジ穴径。ERD>PCDの入力範囲ではERDに対して単調増加するので端点で必要長の上下限が求まる。その他の寸法、穴数、クロス、オフセット、ニップル条件は旧新で共通。等間隔・左右同数のJベンドのみ。許容差は架空のサンプルであり推奨値ではない。中古スポークの再使用、疲労、張力、実走安全、干渉、ねじ掛かり、その他測定誤差は判定しない。実機・メーカー計算との照合は未実施。

## テスト結果
- `node test.cjs`: 500生成ケース（左右の独立余弦式・各21点の区間包含・分類）、固定14アサーション合格。
- `python test_browser.py`: Chromium（同一HTMLインライン読み込み）、初期表示・入力変更・旧結果無効化・再計算・実JSON保存・不正入力・リセット・390px幅、外部HTTP要求/JS例外なし。PlaywrightとChromiumはテスト時のみ必要。
- 初期例: 左必要長292.14–293.12mm、候補291mmは範囲外。右290.73–291.72mm、候補290mmは一部のみ許容内。
