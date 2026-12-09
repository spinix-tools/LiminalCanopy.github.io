# DropTrace / 捨てレース得点監査
2026-12-10 · v1.0 · `index.html` をブラウザで開く。外部依存なし。

## 対象・選定理由
セーリングクラブの成績集計担当・参加者。日本セーリング連盟は検算しやすい成績表を推奨。国内の集計ちゃん、海外のSailwave・Saildex等が成績計算とカット数設定を扱う。Sailwave公開結果一覧には2026-12-09の更新もあり、利用の傍証になる。市場規模・支払意思は未調査。
- https://www.jsaf.or.jp/race/offshore/guide/index.html
- https://ameblo.jp/popolopoint/ （集計ちゃん、2026-01-13）
- https://sailwave.com/discard-profile
- https://www.sailwave.com/results/
- https://www.rya.org.uk/network/running-racing/guidance-and-good-practice/club-racing/scoring/
- https://saildex.com/host/guides/publishing-results

## 差別化仮説・操作
通常の順計算に対し、途中公表ネット得点を逆照合して全艇・全時点に共通するカット数履歴を数え、局所候補と全履歴成立候補、最初の矛盾時点、艇別予測・実現例を表示。既知カット数も指定可。CSV風入力、JSON保存。既存の集計サービスを補完する仮説で、競合全機能の調査や唯一性の証明ではない。
最大20レース・100艇。整数得点、! は除外不可、? は公表値/カット数未確認。除外可能な最悪得点からカットし、可能数で打ち切る。カット数は非減少かつ各時点0〜レース数−1。欠測公表値は制約にしない。初期例では4履歴、既知0,0,1,1,2で1履歴、0,0,0,1,2でR3に矛盾。履歴数は確率ではない。匿名IDを使用、登録・外部送信・永続保存・有料APIなし。

## 検証
`node test.cjs`：300生成ケースを独立した履歴・除外部分集合の全列挙と照合、標本・時点間矛盾・不正入力8件・大きい累積点・100艇×20レース（6,564,120,420履歴）合格。`python test_browser.py`：Chromiumでサンプル、既知条件変更、矛盾、不正入力、再計算、リセット、JSON実ダウンロード、390px幅、JS例外・HTTP要求0件を確認。file URL拒否後に新規ページのset_contentで実HTMLを検証。

## 制約・重複
小数点、順位決定、ペナルティコード換算、遡及訂正、除外方法の異なる大会規則には非対応。実際に採用された規則・公式得点の正しさを保証しない。実大会・他ブラウザ未検証。既存570項目名と関連コミット検索、SwissRange・RoundWitness・RankClause等のREADMEを照合。最終戦順位予測案は既存案と近いため棄却し、得点履歴の逆照合に変更。全ソース比較は未実施。
