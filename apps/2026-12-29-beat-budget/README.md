# Beat Budget — うなりの時間設計
2026-12-29 / MVP 1.0

## 対象・選定理由 / Audience & rationale
吹奏楽・合唱・弦楽の奏者、指導者、音律学習者。純正音程の同じ偏差でも、基準音が1オクターブ上がるとうなり周波数が2倍になる。練習時間を計画し、同じ偏差を異なる音域で試聴する。

## 市場・差別化仮説 / Market hypothesis
- 日本: [Harmo Lens](https://harmo-lens.shotaste.com/about) は和音解析・純正律・チューナー。[Tonica](https://apps.apple.com/jp/app/tonica-%E3%83%8F%E3%83%BC%E3%83%A2%E3%83%8B%E3%83%BC%E3%81%AE%E3%83%88%E3%83%AC%E3%83%BC%E3%83%8B%E3%83%B3%E3%82%B0/id1003005644?platform=ipad) は調律・持続音（調査時79評価）。
- 海外: [Intonalogy](https://intonalogy.com/) は音程修正・フィードバック。[Beat-Less Tuningのデモ](https://www.youtube.com/watch?v=El4SwqdXyRs) は倍音のうなりを聴く練習。
- 本作は、音域別のうなり周期数・指定周期までの時間を比較する練習設計に特化。競合の存在は需要の間接証拠であり、独占的機能・市場規模・売上・学習効果は未検証。検索日2026-12-29。

## 使い方 / Use
index.htmlをブラウザで開く。基準音、音程、純正比からの偏差、発音秒数、目標周期数を設定し、3音域を比較する。平均律・純正ボタン、倍音ペア/8倍音の2音試聴、CSV出力あり。小音量で試聴すること。外部ライブラリ、マイク、通信、アカウント不要。素材は合成正弦波のみ。

## 計算モデル / Model
既約比p:qの上声をf*p/q*2^(c/1200)とし、下声の第p倍音と上声の第q倍音の周波数差b=|pf-qf_upper|を計算。T秒内の周期数はb*T、N周期までの秒数はN/b（b=0なら定義上到達不能）。対象は最初の一致倍音ペア。周期数は聴覚識別閾値ではなく、実音の非整数倍音、マスキング、倍音振幅、他の倍音対を評価しない。

## テスト / Tests
`node test.cjs`：6音程×24基準音×9偏差×3音域=3,888計算を直接周波数差と照合。平均律、倍音振幅、周期数、境界、CSV、6不正入力も検査し合格。
`python browser_test.py`（Python Playwright、Chromiumが必要）：390px幅、純正/平均律切替、不正入力、リセット、CSV実ダウンロード、倍音ペアの自然終了、2音の停止、ページ例外/外部HTTPなしを確認。HTML直接注入方式、実聴・他ブラウザ未検証。

## 重複・制約
直近のPivot Handoff、Loop Seam、Switch Roster、Layer Guard、Switch Window、Bend Census、Comb Compass、Band Ladder、Join Circuitとは対象・機構が異なる。GitHub専用ブランチの存在確認済み、ディレクトリ一覧取得失敗。既定ブランチのキーワード検索は該当なしだったが全件の重複監査ではない。
