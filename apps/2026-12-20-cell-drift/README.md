# CellDrift / 充電池の固定組・測定差監査
2026-12-20 · MVP v1.0。index.html をブラウザで開く。登録・外部依存・通信・課金・永続保存なし。

## 対象・選定理由・差別化仮説
ミニ四駆や撮影機材などの充電池を既存の固定組で管理し、測定記録を持つ利用者。国内の[ミニ四駆の容量・抵抗記録例](https://www.mini4wd.tech/archives/mini4wd-charger-c4.html)と[タミヤの組単位の収納用品](https://tamiya.com/japan/products/15423/index.html)は管理の実例。海外の[CellMatchKit](https://apps.apple.com/be/app/cellmatchkit-aa-capacity/id6844015006)は測定値の記録・組分け・出力、[battery-tester](https://github.com/MarkusWandel/battery-tester)は容量測定。Panasonicの[公式FAQ](https://www.panasonic.com/global/energy/products/eneloop/en/faq.html)は固定組での管理と異なる電池の混用禁止を案内する。2026-12-20調査。市場規模・検索数・支払意思は未検証。
本作は組分けを推奨せず、既存組の前回・今回の記録と測定誤差を比較。組内差および各電池の容量低下の可能範囲を厳密に求め、任意の確認基準を全範囲で超過・以内・誤差次第・未判定に区別する。競合全機能は未確認。既存749ディレクトリ名と関連READMEを確認。SkeinSwitch、SideMasterGate、CarrySubsetと重複する別案は不採用。全ソース比較は未実施。

## 操作・制限
各行 `組ID|電池ID|前回mAh|今回mAh`、2〜8本/組、計64本。未測定は空欄、ゼロと区別。整数値・対称誤差を入力し、物理量の下限を0とする独立区間モデル。組内差の下限は max(0,最大下端−最小上端)、上限は異なる2本の上端−下端の最大。低下は前回区間−今回区間。測定条件が異なるときは経時差を非表示。閾値と等しい場合は基準以内。架空例A組の今回差は100〜180mAh（基準100なら誤差次第）。JSON出力・印刷対応。数値の監査のみで、組み替え・充放電・安全・寿命・使用可否を判断しない。入力基準は安全限界ではない。メーカー説明書を優先。温度・測定相関・内部抵抗等は未評価。

## テスト
`node test.cjs`：独立整数全列挙800比較、固定8、不正入力7に合格。`python test_browser.py`：ChromiumのHTML直接挿入でサンプル、未測定、JSON実ダウンロード、比較条件解除、旧結果無効化、異常入力、初期化、390px幅、外部HTTP・JS例外0件を確認。file URL直起動・実電池・実印刷・他ブラウザ・利用者検証は未実施。
