# PawPair — 猫のおもちゃ観察ノート
2026-12-26 / MVP v1.0 · index.html を開くだけ。依存ライブラリ・登録・外部通信なし。

**対象・選定理由**：猫の飼い主、猫用品店・保護施設の観察補助。日本の2025年猫飼育頭数は約885万頭、米国の2025年猫飼育世帯は5,300万（APPA、2026-09-14発表）。国内の玩具と遊びの調査（2023年）・海外の環境エンリッチメント調査（2025年公開）も関心領域を示す。ただし本アプリの利用需要・支払意思を示す直接データではない。

- 日本市場: https://wanchan.jp/petfood-association/573 ; https://www.jstage.jst.go.jp/article/veterinarynursing/28/1/28_A7/_article/-char/en
- 海外市場: https://americanpetproducts.org/news/gen-z-and-cat-dads-are-leading-cat-ownerships-cultural-boom ; https://pubmed.ncbi.nlm.nih.gov/39791851/
- 競合: にゃんログ（日記） https://nyanlog.jp/ ; Tumble（遊び・トレーニング） https://www.tumblepetapp.com/ja/cats ; Have Toys Will Play（犬の玩具ローテーション） https://apps.apple.com/jp/app/have-toys-will-play/id6798891120

**差別化仮説**：玩具提案や日記ではなく、既存の2種類の玩具について左右の位置を各2観察で均等に予定し、最初の自発的接近を左右別に記録する。無反応・不明・中止を区別し、好みの過剰解釈を避ける。既存製品に同機能がないとは断定しない。

**操作**：異なる玩具ラベルを入力し4〜12回の偶数を選択。表示された左右配置のもと、左・右・無反応・不明・中止を記録。結果は累積集計、左右別表、履歴、取消、JSON保存、印刷。架空データで操作を試せる。安全確認済みの使い慣れた物のみ、普段の監督下で自発的な観察を行い、強制しない。データは現在のタブのみ、再読込で消失。個人情報の入力を求めず、外部送信しない。

**テスト**：`node test.cjs` で500配置ケース＋固定5ケース合格。`python test_browser.py` でChromium（HTML直接挿入、file URLは環境ポリシーで拒否）による入力拒否・6観察・取消・JSONダウンロード・架空例・390px幅・JS例外/HTTP(S)要求0件を確認。再現にはPlaywrightとChromiumが必要。

**制限・重複**：2玩具の記述的集計のみ。位置・順序・疲れ・人の誘導等の影響は排除できない。有効観察の均衡も保証しない。医学的診断、因果推論、好みの確定、実動物での効果、印刷実機、Safari、収益性は未検証。既存775項目名と関連3件のREADMEを照合。SeedPair（発芽ペア検定）等と対象・判定方法が異なるが、無作為割付の発想は共通。全コードの網羅比較は未実施。
