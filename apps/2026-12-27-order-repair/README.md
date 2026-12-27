# Order Repair / 順序バランス監査
2026-12-27 · MVP。index.htmlをブラウザで開く。外部API・依存・登録・通信なし。条件記号と集計人数だけを入力し、個人情報・回答内容は不要。

## 対象・選定理由
UXリサーチャー、心理学・HCIの学生、官能評価担当者。国内のPsynautはラテン方格による提示順制御、海外のConductExperience、HCI User Studies Toolkitは均衡順序の生成、Crossover Design Plannerは均衡検証も提供する。実験設計ツールの存在は需要の定性的な傍証。市場規模・支払意思・競合全機能は未検証。
- 国内 https://psynaut.app/
- 海外 https://conductscience.com/experience/counterbalancing
- 海外 https://hci-studies.org/balanced-latin-square/
- 海外 https://web-apps.thecoatlessprofessor.com/experimental-design/crossover-design-planner.html

## 差別化仮説・操作
事前の均衡順生成ではなく、中断された接頭列も含む実施実績を集計し、位置別と直前直後の偏りを可視化。次の完全順序を全列挙し、位置ごとの条件数と全非対角遷移数の各平均からの二乗偏差合計を最小化する。候補上位5件・最良同点数・仮追加・JSON保存。最大7条件、5040順序、200集計行、100万人。初期例12人（完了10、中断2）、最良 D A C B、偏り12.67→5.92。既存797項目の名称と関連7 READMEを確認し直接重複なし（全ソース未照合）。

## 検証・制限
node test.cjs：独立参照250ケース、不正入力8、7条件・100万人境界、固定例合格。python test_browser.py：ChromiumでHTML直接挿入、初期表示、仮追加、JSONダウンロード、不正入力・旧結果無効化、初期化、390px幅、JS例外・HTTP(S)要求ゼロを検証。file URLは環境ポリシーで拒否。実験現場・他ブラウザは未検証。
次の1人の完全順序のみの最適化。無作為割付、欠測補正、長期持越し、研究結果の妥当性、臨床用途は対象外。仮追加は実績と混同しないこと。ゼロ条件完了の中断は入力対象外。偏り指標は設計上の尺度で統計的検定ではない。
