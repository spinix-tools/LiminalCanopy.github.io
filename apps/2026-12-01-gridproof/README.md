# GridProof / 印刷歪み診断 v1.0

2026-12-01。`index.html` をブラウザで開くだけ（依存ライブラリ・通信・アカウントなし）。A4基準SVGを100%で普通紙に印刷し、紙の左上から測った5点の基準との差をmmで入力。診断後、補正SVGとJSONを保存できる。架空例を同梱。

## 市場・選定理由
対象：小規模印刷所、工作・型紙・ラベル制作のユーザー。印刷の位置・倍率・斜行の問題は材料の無駄や手戻りにつながる。
- 日本：キヤノン公式マニュアルは斜行、直角、台形、倍率、位置を個別に調整する機能を説明：https://oip.manual.canon/USRMA-0055-zz-PS-jaJP/contents/PS800_yokutukau810_gazouitiwotyouseisuru.html
- 海外：Printsheet.io は実寸テスト：https://printsheet.io/calibration/ 、Sew Measure は一様倍率補正：https://sewmeasure.com/tools/pattern-print-scale/ 、Chisloria は複数点のアフィン補正：https://chisloria.com/en/calc/printer-label-alignment-calculator/ 。
- 差別化仮説：4点で平行移動・縦横倍率・アフィンを同時推定し、推定に使わない第5点と最大残差で、許容値を満たす最も単純なモデルを選ぶ。逆変換済みの検証格子をSVGで出力。不適合なら補正を出力しない。既存のアフィン補正そのものは新規ではない。需要規模、支払意思、独自性の完全性は未検証。

## 方法・制限
A〜Dの長方形の四隅から最小二乗推定、Eは適合確認専用。判定はユーザー指定のユークリッド距離閾値と、逆変換後の格子外枠が仮定した紙端10mmの内側に入ること。実機の印刷可能領域とは異なる。ラベル文字は位置のみ補正。補正対象は生成格子のみ（任意PDF/SVGの補正なし）。非線形歪み、測定誤差、再現性は保証しない。同じ設定の普通紙で再測定必須。実機は未検証。

## テスト
`node test.cjs`：既知アフィン300ケースの係数回復・逆変換、モデル選択3種、検証点不適合、入力拒否3種、SVG形式2項目、すべて合格。
`python test_browser.py`（Playwrightと/usr/bin/chromiumが必要）：HTMLインライン読込で初期選択、SVG2種・JSON実ダウンロード、旧結果無効化、検証点外れ、空欄拒否、ゼロ入力、390px幅、外部HTTP要求・JS例外0件を確認。実印刷なし。
重複調査：直近の制作履歴、リポジトリのコミット検索（calibration/affine/printer/registration/PaperAffine）で直接の重複は見つからず。全既存ソースは未照合。
