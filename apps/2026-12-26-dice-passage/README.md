# Dice Passage — 出目の通り道
2026-12-26 / MVP. index.html を開く。登録・外部依存・通信・データ収集・賭けなし。

対象: バックギャモン初心者・教室・日英交流。国内では2026-05-05に第54回日本選手権、2026-12-12に定石クイズが公開された。海外では2026-07-25〜08-02の世界選手権本戦に212人が登録。市場規模や支払意思の実測ではない。
- 国内大会: https://backgammon.or.jp/?page_id=68699
- 国内競合: https://www.unbalance.co.jp/service/pc/backgammon/ (対戦)、https://booth.pm/ja/items/9364748 (定石クイズ)
- 海外競合: https://backgammongalaxy-help.freshdesk.com/support/solutions/articles/158000470021-how-do-lessons-work- (最善手レッスン)
- 海外大会: https://backgammonresults.com/tournament.php?id=4400
- 規則参照: https://usbgf.org/backgammon-basics-how-to-play/ / https://backgammon.or.jp/?page_id=69051

差別化仮説: 戦略上の最善手でなく、単独では合法でも手番全体では禁止される移動を、残り出目の最大使用数と大きい目優先で説明。6局面、判定表示、取消、自作JSON。メモ化探索で各候補の最大使用数を算出。教材用の片手番モデルで、未指定駒はベアオフ済みとみなし、相手バーの初期状態・局面到達可能性・対戦・得点・勝率は扱わない。競合の全機能・利用意向・収益性は未検証。

重複: hourly-app-lab/apps の777名称と関連README 6件を確認、1件取得失敗。DiceCalibrateは確率逆設計、Kifu Compassは将棋棋譜、GobanVerdictは囲碁終局比較。全コード比較なし。

テスト: node test.cjs — 52アサーション合格。python browser-test.py — Chromiumで6局面完走、誤手拒否、判定表示、取消、初期化、JSON正常/異常、390px横溢れなし、JS例外・HTTP通信なし。file:// は環境制限で拒否されたためHTML直接挿入。全局面の独立エンジン照合、実機Safari、学習効果は未検証。
