# ReceiveMargin / レシーブ位置の余裕
2026-12-09 | MVP | `index.html` をブラウザで開く。依存関係・登録・課金・入力の外部送信なし。

## 対象と選定理由
6人制バレーボールの指導者・部活動・選手。国内のローテーション表示アプリはGoogle Playで1万以上のダウンロード表示。海外にも配置チェック製品があり、練習支援への需要の手掛かりがある。調査日2026-12-09。市場規模・購入意思は未測定。
- 国内: [バレーボールローテーション](https://play.google.com/store/apps/details?hl=ja&id=com.mechengjp.volleyballposition)（位置表示）、[RallyBoard](https://apps.apple.com/jp/app/id6797665874)（作戦ボード・自動整列）。
- 海外: [Serve Receive](https://apps.apple.com/jp/app/serve-receive/id6812967147)（6ローテ・反則チェック）、[Rotaboard](https://apps.apple.com/jp/app/id6830718951)（配置チェック・最小限の修正）。
- 差別化仮説: 単純な適否判定ではなく、足の接地端と独立した位置ずれを入力し、関係ごとの最悪・最良余裕と全条件の最大許容ずれを提示する。無料・ブラウザ完結。競合の全機能・市場での独自性は未確認。

## 機能とモデル
9m四方のコート、6ポジションの矩形端入力・ドラッグ、誤差スライダー、9関係＋6境界の監査、JSON保存、印刷。左右と前後の関係余裕は対応する極値の差。独立した各軸±eの平行移動に対して関係余裕は±2e、境界は最悪−e、最良は対向境界も考慮。全条件維持の最大ずれは関係余裕の半分と境界余裕の最小値。元の条件不成立なら「なし」。初期例: +20cm、±15cmで最悪−10cm、全条件維持の最大±10cm。
[FIVB 2025–2028 規則7.4.3](https://www.fivb.com/volleyball/the-game/official-volleyball-rules/)を参考にした静的な練習モデル。矩形全体をコート内に置く保守的条件であり、公式判定ではない。[FIVB 2026年試験運用](https://www.fivb.com/fivb-board-of-administration-approves-rule-tests-for-2026-competitions/)や[JVA 2026年取扱い](https://www.jva.or.jp/wp-content/uploads/2026/04/judgment_rule6_2026.pdf)では判定時点が異なる。適用大会の規則を確認すること。離地・身体衝突・動作時点・リベロ・サービス順・矩形変形は未対応。各関係の最良値が同時に実現できるとは限らない。

## 検証
`node test.cjs`: 乱数300ケース×15範囲を独立列挙と照合、固定6件、不正入力6件、全合格。`python test_browser.py`: ChromiumにHTMLを直接読み込み、入力、スライダー、初期化、標準隊形、ドラッグ、JSONダウンロード、390px横溢れ検査合格。JS例外・外部HTTP要求0件。実地練習・印刷実行・他ブラウザ・file URL起動は未検証。
重複検査: 専用ブランチappsの547項目名と会話履歴を確認。直接的な名称重複なし、全ソースの比較は未実施。
