# CaptionScrim Audit — 字幕背景の透明度監査
2026-12-21 / MVP v1.0. `index.html` をブラウザで開く。登録・外部依存・通信・追加API課金なし。

## 対象・選定理由・差別化仮説
動画編集者、教育動画・アクセシビリティ字幕の担当者。背景が場面によって変わるため、単一の背景帯の透明度を決める作業に着目。国内のBOOTH無料ツールはスクリーンショットの点を計測、国内おこ助AIは字幕編集・校正を提供。海外Market4meは単一フレームの最悪値と必要不透明度を計算、Aufzeichnaは字幕色・背景色の比較を提供。本作は複数場面から採取した色を一括評価し、観測最小値と全sRGB色モデルの最小値を分離する。需要の手掛かりであり、検索量・売上・支払意思・競合全機能は未確認。
- https://booth.pm/ja/items/8923351
- https://www.okosuke.jp/kinou
- https://market4me.ai/tools/caption-contrast-checker
- https://aufzeichna.merginit.com/ja/tools/caption-contrast-checker
- https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum

## 使い方・限界
背景色を `場面名,#RRGGBB` で最大500行入力。白文字＋黒背景帯または黒文字＋白背景帯、目標比3/4.5/7、現在の不透明度0〜100%を選ぶ。sRGBチャンネルでの合成（丸め前）と相対輝度による比を計算し、整数%を全探索。白文字では白背景、黒文字では黒背景が最悪条件。各サンプルの必要値の最大を観測最小値とする。初期例40%で4/5点合格、観測最小47%、全RGBモデル54%。JSON出力。映像・個人情報の収集なし。手入力色に限定し、縁取り・影・HDR・実際の合成実装・未観測点・WCAG適合性は検証しない。

## テスト・重複
`node test.cjs`: 無彩色の独立逆算1536件、色付き境界300件、固定8件合格。`python test_browser.py`: Chromium HTML挿入、JSON実保存、500行、入力無効化、390px、HTTP通信・JS例外0件。file://起動は環境ポリシーで拒否。他ブラウザ・実映像・実需は未検証。専用ブランチの762項目名と字幕関連README等を確認。既存CaptionMargin/Window/Bridgeは時間配置、本作は背景色と不透明度。全ソース比較は未実施。
