# RollPhase — 壁紙の柄合わせ裁断計画 (2026-12-05)

## 対象と選定理由
DIY施工者、内装業者、壁紙販売店。柄合わせでは残材の長さだけでなく先頭の柄位置が重要。国内外に数量計算需要を示す解説・競合があるが、売上や検索量は未調査。
- 日本：壁紙屋本舗 https://kabegamiyahonpo.com/blogs/yomimono/kabegami-keisan-steprepeat 、WALPA https://walpa.jp/pages/yogosyu-step
- 海外：Wallcoverings Association https://www.wallcoverings.org/page/ResUnderWallpaper 、Spoonflower https://support.spoonflower.com/hc/en-us/articles/360061068511-Wallpaper-Terms-and-FAQ
- 競合：RollDraft https://apps.apple.com/jp/app/rolldraft-wallpaper-planner/id6830047913 （ロール別裁断、直線柄のみ、最小本数保証なし）、MeasureList https://measurelist.com/wallpaper-calculator （半ステップ対象外）、sqftmath https://sqftmath.com/wallpaper-calculator/ （半ステップ数量推定）。
差別化仮説：残材の先頭位相を入力し、貼り順と裁断順を分離して購入本数を最小化。市場での独占性・購入意向は未検証。先行会話の作品とは異なる。既存専用ブランチのapps一覧取得はディレクトリ非対応。wallpaper、wallcovering、wall paper、pattern repeat、壁紙、RollPhaseのコミット検索では直接重複なし（全作品未照合）。

## 使用方法
index.html をブラウザで開く。整数cm、リピート周期と新規ロールの使用可能長・先頭柄位置を指定。巾リストを自動生成または手入力し、手持ちロールを入力して計算。緑の裁断区間と茶の端材、残り長さ・柄位置、各巾の切断位置、貼り順を表示。JSON保存可。全ロールは同じ幅・柄・色ロットを前提。サンプルは250cmの4巾、64cm周期、手持ち520cm×2本（柄位置0と32）。貼り順裁断では新規1本、最適案では0本。
最大10巾・手持ち8本。新規ロールは同一の既知位相と長さ。位相は共通基準模様から送り方向に測る。切り代込みの開始点。部分集合DPで各ロールの最早終了位置を計算し、ロール間の部分集合割当で最小新規本数を探索する。最早終了から次の必要位相へ進む写像は単調なので遅い終了状態を捨てられる。購入本数以外は最適化しない。逆貼り、窓・ドア、幅方向の割付、色差、欠陥、予備材、実物の柄照合は対象外。実際の新規ロール位相が不明なら購入本数は保証しない。

## テスト
`node test.cjs` : 独立再帰全探索150件、固定4件、不正入力6件、最大10巾・8本合格。
`python test_browser.py` : ChromiumにHTML直接読込、サンプル、JSON実保存、入力変更で無効化、在庫なし、不正入力、生成、リセット、390px幅合格。JS例外・HTTP(S)要求0件。実物施工、他ブラウザ、ファイル直接起動は未検証。外部依存なし（テストのみNode/Playwright/Chromium）。入力の外部送信・有料APIなし。
