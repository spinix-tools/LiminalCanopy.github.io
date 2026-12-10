# RFPatch — 周波数差し替え検算
2026-12-11 / MVP / 日本語 / 単体HTML・通信不要

## 対象・選定理由
ライブハウス、舞台音響、機材レンタル、音響教育。日本では[Shure日本](https://www.shure.com/ja-jp/insights/how-to-choose-the-right-wireless-microphone-system)が複数波の同時運用と干渉回避を解説。海外の競合は[Shure Wireless Workbench](https://content-files.shure.com/Pubs/wireless-workbench-7/en-US/en-US/c_EC11D0BC-15D4-BE49-3F37-D469C3EE9A1F.html)、[Sennheiser WSM](https://docs.cloud.sennheiser.com/en-us/wsm/prof-coordination.html)、[RFutils](https://rfutils.stoatworks-labs.com/web-tools/rfutils/)（ブラウザ・固定波・高次積対応）など。2026-12-11確認。市場規模・支払意思は未検証。

## 差別化仮説
周波数の一括設計ではなく、指定した1波だけを交換する候補の順位付けと、既存CHのどの警戒関係が新規・解消・継続するかの検算に絞る。競合にも固定波機能があり、新規性・優位性は保証しない。専用ブランチ594項目名、直近履歴、Denpa Futaan・ProbeTraceのREADMEを確認（全ソース未比較）。検索流入と現場の再検算需要を仮説とする。

## 使用方法・モデル
index.htmlをブラウザで開く。2〜12現行波、最大80候補、交換CH、搬送波間隔、IM3警戒距離を入力し比較。MHz小数第3位までを整数kHzへ変換。2fi−fjと任意のfi+fj−fk（異なる3CH）の各積と全搬送波を照合。搬送波は間隔未満または同一周波数、IM3は警戒距離以下を検出。式と被影響CHの組を1関係と数え、同じ数値の積も式が異なれば別計数。総数・新規数・周波数で昇順。詳細・模式図・JSON保存。現行例は3関係、候補5件のうち2件がモデル上ゼロ。

## テスト・限界
`node test.cjs`：独立順序付き三項全列挙500件、固定/境界11件、12×80合格。`python test_browser.py`：Chromiumで候補選択、JSON実保存、異常入力、リセット、390px幅、JS例外・外部HTTPゼロを確認。環境のfile URL制限によりset_contentで代替。実機・他ブラウザ未検証。高次積、電力、アンテナ、受信機帯域、外来波、地域別の合法性、免許、機種固有の条件は判定しない。数値例は架空。実際の運用前には使用機器の公式ツール・現場測定・法令等の確認が必要。入力を収集・送信しない。有料APIなし。
