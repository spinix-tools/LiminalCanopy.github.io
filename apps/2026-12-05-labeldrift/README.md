# LabelDrift / 印刷ずれ診断 v1.0 (2026-12-05)

## 対象・市場・差別化仮説
小規模EC、ハンドメイド作家、店舗・工房のラベル印刷担当。国内のエーワンは位置ずれ・倍率・紙送りの問題を案内し、海外のAvery・OnlineLabelsも位置補正や試し刷りを案内する。Paperbenchは縦横の倍率測定、Printer Vitalsは写真による幾何診断を提供。既存の具体的な課題は確認できるが、検索数・販売数・支払意思は未検証。
- 国内: https://www.a-one.co.jp/product/support/detail.php?id=1422
- 国内: https://www.a-one.co.jp/product/support/detail.php?id=1413
- 海外: https://www.avery.com/help/article/make-a-printer-adjustment
- 海外: https://www.onlinelabels.com/articles/printer-alignment-guide
- 海外: https://paperbench.org/tools/print-check/
- 海外: https://printervitals.com/printer-alignment-test/

差別化仮説: 5点の定規測定から平行移動のみと軸別倍率＋位置の残差を比較し、逆変換した確認用SVG・任意のラベル枠SVGまで出力する。競合の全機能は未調査。既存445ディレクトリ名と関連5 READMEを確認。PrintFitは倍率の許容範囲、LabelEnvelopeは複数観測の共通平行移動と余白を計算するため、本作は用紙内の位置依存の倍率ずれ・逆変換の枠出力に限定した。近接領域であり、全既存ソースは未照合。

## 操作・モデル
index.html をブラウザで開く。A4/Letter、5点の原寸テストSVGを普通紙に原寸印刷。左端・上端から測定した座標を入力し診断。初期値は架空。軸別に最小二乗 y=s*x+b を推定し、平行移動のみ（平均差）と倍率＋位置の各軸最大絶対残差を比較。残差が指定許容値以下かつ倍率0.9〜1.1なら逆変換 (x-b)/s を用いた確認SVGを出力（用紙境界も検査）。ラベル枠は最大300、左上・寸法・ピッチ・行列数を指定。補正候補は測定点での近似であり最悪誤差最小化ではない。回転・せん断・非線形変形・紙送り再現性・印刷可能範囲・実物ラベル・既存PDF加工は対象外。実機で必ず再測定。外部API・通信・登録なし。

## テスト
- `node test.cjs`: 400生成シナリオの既知変換・逆変換・枠位置照合、固定/異常/上限検査8件合格。
- `python test_browser.py`: Chromium（Playwright、実HTMLをset_content）でSVG3種類/JSONの実ダウンロード、入力変更時の無効化、補正保留、枠入力拒否、Letter、390px表示を確認。JS例外・HTTP要求なし。物理印刷・他ブラウザ未検証。
