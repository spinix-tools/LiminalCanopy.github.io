# Contour Transfer — 旋律の移調耳トレ
2026-12-28 / MVP。index.html をブラウザで開く。登録・録音・外部通信・API不要。

## 対象・選定理由
耳コピや即興、聴音を学ぶ演奏者・音楽学生・指導者。国内では2026年8月にTONARIOが提供開始され、Harmonize日本のApp Storeでは数千件の評価がある。海外ではEarMasterが旋律聴音や歌唱、音程比較を提供。関連市場の傍証であり、固有需要・支払意思は未検証。
- 日本: https://code-and-design.jp/blog/tonario-launch.html / https://code-and-design.jp/apps/tonario.html / https://futarine.jp/
- 海外: https://www.earmaster.com/component/content/article/earmaster-for-all-musicians.html?Itemid=114&catid=8 / https://toneseed.app/ja
- 差別化仮説: 5音の合成旋律を用い、開始音同一／移調ありと音程列同一／変化の4条件を均衡化。変化は内側1音の±1半音で上行・下行を維持。開始音を揃えた音高線を回答後に示す。条件別の均衡正答率を比較する。既存製品の全機能は未調査。

## 使用法・限界
16または32問を選び、新規開始。A→Bを聴いて、全体移調を除いた音程列の同一性を回答。再生完了後に回答可能。再聴回数も結果JSONに記録。音量は小さく開始。移調幅は±3/5半音、等時価、正弦波。独立生成した問題を用い、難度を厳密に一致させた実験ではない。条件差を能力や原因の診断に使わない。保護楽曲・録音は使用しない。

## 検証・重複
Node.js: 500セッション、12,000生成問題について条件均衡、音程列、輪郭、移調、変化位置、音域、集計、入力境界を検査し合格。Chromium: 2問回答、停止・再聴、ボタン状態、SVG、JSON実ダウンロード、幅390px、例外・HTTP通信ゼロを確認。実聴、学習効果、他ブラウザは未検証。
GitHub apps 832名称と関連READMEを確認。RangeAccord（合奏移調の音域検査）との重複を避け、聴覚課題を採択。全コードの網羅比較は未実施。
