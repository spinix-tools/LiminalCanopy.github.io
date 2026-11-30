# StitchShelter / 模様を守る増減目
2026-11-30 · MVP · 平編み1段の増減配置

**対象・選定理由:** 棒針編みの愛好家、編み図制作者、教室。国内にはWaridashiやKnitBuddyなど目数配分サービスがあり、海外にも多数の均等配分ツールがある。既存の需要の兆候だが、売上・利用者数・市場規模は未検証。

**差別化仮説:** 保護した縄編み・透かし模様等の元の目に触れず、増減位置を選ぶ。Stitch Authorityは通常の均等配置が模様リピートを維持しない旨を明記している。YarnCalculatorsは手順・位置図・チェックリストを提供するため、これらだけは差別化にならない。
- 国内: https://apps.apple.com/jp/app/編み物の割り出し計算-waridashi/id6790113059?platform=watch
- 国内: https://apps.apple.com/jp/app/knitbuddy-編み物-増減目計算/id6816652688
- 海外: https://stitchauthority.com/tools/increase-decrease-calculator
- 海外: https://yarncalculators.com/increase-decrease-evenly-calculator/

**使い方:** index.htmlをブラウザで開く。現在2–400目、目標1–800目、両端の保護目数、元の目番号範囲を指定。図の目を押して保護切替。増し目は隣り合う非保護目の間、減らし目は非保護の隣接2目を消費する。DPで、指定個数の順序付き位置 i_j と等間隔の理想中心 (j−0.5)n/k の二乗距離和を最小化。減らし目の重複は禁止。実行不能なら最大可能数を表示。手順チェック、JSON保存、印刷可。サンプル48→42目、位置4,15,20,25,36,44（各位置から2目一度）、最大16箇所。

**検証:** `node test.cjs`（2–9目・全保護マスク・目標1–2nの16,384ケースを独立全列挙と照合、固定6件合格）。`python test_browser.py`（Playwrightと/usr/bin/chromiumが必要）：サンプル、保護切替、増し目、チェック、JSON実ダウンロード、不能・不正入力、初期化、390px幅を確認。JS例外・HTTPリクエスト0件。環境制約によりfile URLではなく同一HTMLをインライン読み込み。

**制限:** 平編み1段、M1と2目一度の抽象操作のみ。模様リピートの位相、目の傾き、実物の編み地・寸法、輪編みは未検証。保護区間は利用者指定。実物での試編み、収益性は未検証。外部API・通信・登録・個人情報収集なし。

**重複調査:** 過去会話の実装およびリポジトリのコミット検索（knitting / stitch / 編み物 / StitchShelter）では直接の重複を発見せず。apps全ディレクトリの取得は未達のため全件非重複は未保証。
