# InkSpan — 筆記線の実測比較
2026-12-14 / MVP / index.html をブラウザで開く。依存ライブラリ、登録、外部通信なし。

## 対象・選定理由・差別化仮説
万年筆愛好家、文具店、紙・インクのレビュー制作者。国内では字幅の比較記事や試筆写真・紙との相性を記録するInkLog、海外では相性評価のInkSpotと計測データを公開するPen Paper & Inkが存在する。ImageJは汎用の尺度校正と画像計測が可能。本作は同一画像内の2本の試験線を尺度校正し、列ごとの外縁幅と検出画素幅の分布を即座に比較する専用ワークフローに絞る。市場規模、利用意向、支払意思、競合の全機能は未検証。
- 国内: https://dig-it.media/digit/article/750328/ / https://play.google.com/store/apps/details?id=com.gaibako.inklog
- 海外: https://apps.apple.com/us/app/inkspot-for-fountain-pens/id6772433210 / https://penpaperandink.app/datasets / https://imagej.github.io/imaging/annotating-images
- 重複確認: 専用ブランチの683項目名と関連README 5件を確認。InkFoldは印刷面付け、ScaleWitnessは印刷倍率。全ソース比較は未実施、ScanProofのREADMEは404。

## 操作・モデル
無地の紙上の横向き直線2本と定規を同一平面・真上から撮影。画像を選び、定規の2点・実長mm・線A/Bの矩形を指定。輝度閾値を動かして検出マスクを確認。各列の最上〜最下検出画素の間隔（両端込み）を尺度換算し、中央値・P90・差・検出画素数由来の幅中央値、端接触・分断・空列数を表示。空列は分布から除外。幅プロファイルとJSON出力。サンプルは人工線で、A/Bの中央値とも0.500mm、P90は0.500/1.000mm。

## テスト・限界
node test.cjs: 既知幅と尺度100組、異常入力4組、端接触・分断・空列・透明画素・分位点検査合格。python test_browser.py: Playwright/ChromiumでHTML直接読込、サンプル、JSON実保存、尺度不正・閾値変更、リセット、390px表示、PNG読込・6点指定・再計算合格。JS例外・外部HTTP要求0件。実物試筆、実カメラ・印刷精度、他ブラウザ、JPEG/WebPの実操作は未検証。最大長辺2000pxへ縮小、25MB以下、正方画素・同一尺度・直線を前提。傾き・歪み・光・紙色・圧力・解像度に依存。P90−中央値は幅変動であり、にじみ自体の識別ではない。個人情報のない試験画像のみ使用。画像・結果は端末内、明示操作時のみJSON保存、API課金なし。
