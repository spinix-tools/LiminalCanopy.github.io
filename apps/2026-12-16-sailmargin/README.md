# SailMargin / 修正時間順位監査
2026-12-16 · MVP v1.0

## 対象・選定理由・差別化仮説
ヨットレースの記録係、クラブ運営者、参加者。日本の[JSAF外洋計測委員会](https://jsafoffshoremc.com/racemanagement/)はIRCのTCCを所要時間に掛ける方式を説明し、2026-10-01版の集計ツールを掲載。海外の[ORC](https://orc.org/race-managment/scoring)もTime-on-Time方式を説明。[VesselSOS Racing](https://racing.vesselsos.com/tools/corrected-time-calculator/)は修正時間と順位を計算し、[Sail Race Time](https://apps.apple.com/jp/app/sail-race-time/id1202560475)は競合艇との比較を提供（日本ストア300円）。2026-12-16確認。需要の間接証拠であり売上・市場規模・支払意思は未検証。
差別化仮説：記録値の順位だけでなく、入力した計時誤差内で最良・最悪の順位と確実な上下関係を計算し、再確認すべき艇を特定する補助ツール。競合の全機能は未調査。

## 操作とモデル
index.htmlをブラウザで開く。匿名艇ID、整数所要秒、TCC（小数3桁まで）、±誤差秒を2〜60行入力。修正秒を整数演算で四捨五入し、各艇の時間誤差は互いに独立と仮定。最良順位=1+自艇下限より他艇上限が小さい艇数。最悪順位=1+自艇上限より他艇下限が小さい艇数。両端は同時に実現可能。途中の順位すべての実現性は保証しない。同着は同順位（競争順位）。図・艇別比較・JSON保存。記録値の例はC=1位、A/B=2〜3位、D=4位。TCCの誤差、共通時計誤差、ペナルティ、同着処理規定、公式認定は対象外。実レース適用は未検証。登録、通信、個人情報収集、有料APIなし。

## テスト
`node test.cjs`：500件の小規模整数時刻全列挙と順位上下限を照合、丸め・例題・最大60艇・異常入力6件に合格。`python test_browser.py`：Chromiumで解析、比較、JSON実ダウンロード、異常入力、同着、リセット、390px幅、旧結果無効化に合格。JS例外・HTTP要求0件。HTML直接ロードで検証。PlaywrightとChromiumが必要（テストのみ）。
重複確認：既存apps 728項目名、sailing/yacht/IRC TCC/ヨット/SailMarginのコミット検索各0件。音声ガイド・切手目打ち・ボウリング復元案はCueGap/PerfoTrace/BowlGapとの重複で却下。全既存ソース比較は未実施。
