# Kifu Compass — 棋譜の方角
2026-12-26 / MVP v1.0. `index.html` を開くだけ。登録・外部通信・課金・データ収集なし。

**対象・選定理由**：将棋初心者、教室、日本語の棋譜を読む海外学習者。日本将棋連盟の棋譜表記規則と国内教室の解説が学習課題を示す。2025年世界オープンは20か国110人、2026年欧州選手権も開催。2026-10-22に棋神ラーニングが英語解説を導入。需要の間接指標であり、利用意向・支払意思は未測定。
- https://www.shogi.or.jp/faq/kihuhyouki/
- https://www.i-tsu-tsu.co.jp/blog/hajimeteshogi3-2/
- https://fesashogi.eu/esc-wosc-2025-in-wroclaw-poland/
- https://fesashogi.eu/eduard-panko-is-european-shogi-champion-2026/
- https://shogiwars.heroz.jp/topics/6ad9bfd53443ef0036ef5b93

**競合・差別化仮説**：棋神ラーニング（戦術・局面解説）、おもちととうふの将棋本暗記（棋譜・定跡の暗記、https://apps.apple.com/jp/app/id6786072389）、Lishogi（対局・棋譜研究、https://lishogi.org/features）、Learn Shogi（英語のルール学習、https://play.google.com/store/apps/details?id=com.peachstudio.learn_shogi）。今回は「右・左・直・上・寄・引」の識別に限定し、盤面回転で表記が変わらないこと、候補の増減で表記が変わることを自ら確かめられる。競合に同機能がないとは断定しない。

**操作**：練習18問（先手・後手、9場面ずつ）、ヒント、自力正解集計、再挑戦。実験モードで金・銀、手番、候補の増減を操作し全移動元の表記を比較する。盤面回転は両モード共通。再読み込みで状態消失。

**検証**：`node test.cjs` で金63・銀31の非空候補集合の符号一意性と固定10テスト合格。`python test_browser.py` でChromiumの18問操作、回転、ヒント、再開、実験モード、駒と手番変更、390px幅、JS例外・HTTP(S)要求0件を確認（HTML直接挿入、Playwrightと /usr/bin/chromium が必要）。全候補集合の公式表記との独立照合ではない。

**重複・制限**：既存776項目の名称、GobanVerdict・Furiten Replay・KazoeMatrixのREADME冒頭を照合。囲碁終局・麻雀履歴・助数詞とは対象と判定機構が異なる。全コード比較未実施、類似名のREADME取得1件失敗。局所3×3、金・銀、5五、候補は合法と仮定。王手・成不成・打・同・他駒・盤端・実棋譜読み込み・Safari・教育効果・収益性未検証。
