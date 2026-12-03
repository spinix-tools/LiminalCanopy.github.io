# CubeWitness / 手順差分ラボ — 2026-12-03

## 対象・選定理由
3×3キューブ愛好家、手順表の作者、講師。2026年7月18–19日の日本選手権はWCA掲載138人、2025年7月3–6日の世界選手権は1,864人。競技人口の全体ではなく、活動実績の指標。日本語版の解法アプリも存在し、App Store掲載の「ルービックキューブ 解き方＆攻略」は836件の評価を表示。収益性や検索量は未検証。

## 競合・差別化仮説
- Cube Solver (https://www.cube-solver.app/ja/) : 解法と3D練習。
- TWISTER (https://www.randelshofer.ch/cube/twister/doc/description.php) : 手順の逆・鏡映・変換・3D表示（類似機能あり）。
- Magic Cube (https://twaclaw.github.io/cube/) : ステッカー番号・置換表示・ソルバー。
- CubeWitness: 2手順の固定座標での個体置換を比較し、A終了からB終了へ移す最短修復を3手まで探索。見つからなければ確実な修復（最短未証明）。誤記を含む手順表の照合に特化し、左右の途中状態を比較可能。機能の独占は未確認。

需要資料（2026-12-03確認）: https://www.worldcubeassociation.org/competitions/JapanChampionship2026 、https://www.worldcubeassociation.org/competitions/WC2025/results/all 、https://speedcubing.or.jp/ 、https://apps.apple.com/jp/app/id1462586503

## 起動・仕様
index.htmlをブラウザで開く。外部依存・登録・通信不要。A/BはU R F D L B、逆回転'、半回転2、最大200手。空欄は恒等手順。半回転も1手とする。3手以下は反復深化探索、同一面連続を除外（1手以下に統合可能）。それ以上は逆A+Bを隣接同面で整理。個体差と色差は別表示。固定向き、中心回転・ワイド・中層・括弧・全体回転は対象外。修復の追記が200手を超える場合は追記ボタンを無効化。JSON保存のみ、取込なし。

## テスト
- `node test.cjs`: 合格。方向3例、18置換、6種の4回転、乱数200ケース（逆手順・鏡映の二重適用・簡約・修復）、独立幅優先探索3,502状態との最短性120ケース、不正入力7件、境界とサンプル。
- `python test_browser.py`: 合格（Playwright、/usr/bin/chromium）。同一HTMLのset_contentで操作、54ステッカー、スライダー、JSON保存、修復追記、入力変更、逆・鏡映、エラー、リセット、390px幅。JS例外とHTTP(S)要求0件。file URLは環境管理制限で拒否されたため直接起動は未確認。実機・他ブラウザ・学習効果・英語の完全翻訳は未検証。
- 初期例: A=R U R' U'、B=R U R' U' F2。個体差20、色差16、最短修復F2（1手）。
- 重複調査: 専用ブランチ既存409ディレクトリ名、cube/rubik/キューブのコミット検索（各0件）。全ソースの網羅比較は未実施。
