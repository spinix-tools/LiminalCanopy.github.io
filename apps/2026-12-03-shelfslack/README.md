# ShelfSlack / 書架の最小移動計画

2026-12-03 · MVP · 無料・登録不要・ブラウザ内処理。`index.html` をブラウザで開く。外部ライブラリ不要。

## ターゲット・選定理由
学校・公共図書館、小規模書店、資料室の配架担当。新着資料の挿入で順序と空き容量を守るための棚移動が必要になる。日本では岐阜女子大学の棚移動実習と県立長野図書館の蔵書整理が具体例。海外では ShelfWaypoint、ToolSorcerer、UpkeepPapers が移転・容量計画を提供している。

## 差別化仮説
大規模移転よりも既存棚への小規模追加に特化。資料群の最終順序、棚幅、空き率、元の棚を入力し、棚を変える既存資料の合計幅を厳密最小化（同幅なら移動群数を最小化）。棚内での移動は数えない。競合の公開説明ではこの目的関数は確認できなかったが、独自性や購入意向・市場規模は未検証。無料検索流入と図書館研修での利用を検証候補とする。

## 使用方法・モデル
棚幅はmm、最大30棚。資料群は最大150行、`名称,幅mm,元の棚番号`（0は新規）を最終順に入力。元の棚番号は新規を除き昇順。各群は分割不可。各棚の上限は有効幅×(100−空き率)/100の切り捨て。順序付き分割を動的計画法 O(棚数×群数²) で全探索し、空棚を許容。前後の図と配置表、JSON保存、印刷を提供。新規群の配置は移動費用に含めない。距離、重量、作業時間、棚内位置、現場での移動順序、高さ・耐荷重は対象外。氏名・蔵書ID不要、通信なし。

## テスト結果
- `node test.cjs`：独立再帰列挙500/500、一致順序と容量確認、不正入力7件、配置不能、最大30棚×150群に合格。
- `python test_browser.py`：Chromium（Playwright、/usr/bin/chromium）で実HTMLをset_contentして、初期値、JSONダウンロード、入力変更時の無効化、配置不能、不正入力、HTML非実行、リセット、390px幅を確認。ページ例外・HTTP要求0件。file URL直接起動は環境の管理制限で未確認。
- サンプル：900mm×4棚、空き15%、新規250mm。既存2群、合計550mmの棚変更が最適。現場の作業負担を測定したものではない。

## 調査リンク（2026-12-03）
- 岐阜女子大学 https://gijodai.jp/jyouhou/info/2022/11/2516
- 県立長野図書館 https://www.knowledge.pref.nagano.lg.jp/info/gaiyo/bakusyo.html
- ShelfWaypoint https://apps.apple.com/my/app/shelfwaypoint/id6809995387
- ToolSorcerer https://toolsorcerer.com/library_shelf_capacity
- UpkeepPapers https://upkeeppapers.com/resources/libraries-archives-and-collections/library-collection-shift-and-move-planner/

重複確認：本会話の既存作品と、リポジトリの shelf/library/書架/book shifting のコミット検索（各0件）。apps一覧取得は非対応、全作品の照合は未実施。
