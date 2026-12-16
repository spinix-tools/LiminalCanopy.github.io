# ReticleCross / 顕微鏡画像の校正比較
2026-12-16 | MVP | index.html をブラウザで開く。外部ライブラリ・アカウント・API・画像収集なし。

## 対象と選定理由
理科教員、学生、顕微鏡画像を扱う研究・材料観察の担当者。国内の [digtools](https://tools.digrart.jp/micrometer-calculator/) はミクロメーター計算教材、[Reticleforge](https://abyo.net/reticleforge/ja/) は画像の縦横別校正を提供。海外の [ImageJ/Fiji](https://imagej.github.io/plugins/microscope-measurement-tools) は校正値保存・計測、[CASRAIの2026-11-20更新ガイド](https://casrai.org/guides/microscope-calibration-stage-micrometer) は倍率別校正・別区間での検証を紹介。需要の間接証拠であり、市場規模・支払意思は未検証。

## 差別化仮説・操作
校正点と未使用の検証点を分け、等方＋回転モデルと2次元アフィンモデルを比較する。検証点の最大位置誤差が許容内のうち等方モデルを優先し、両方不適なら採用候補なし。校正点3〜100、検証点1〜100、各行画像x,y(px),基準x,y(µm)。最小二乗法、同じ座標向き、非共線条件。線分長・面積係数・残差図・JSON出力。架空例では検証最大誤差3.34253→0 µm、線分長74.3001→77.0779 µm。競合に同等機能がないとは断定しない。

## 検証と制限
node test.cjs: 固定シード500件の既知アフィン変換復元・線分長・予測、固定4件、異常6件に合格。python test_browser.py: Chromiumで2サンプル、旧結果無効化、線分計算、JSON実ダウンロード、重複拒否、390px幅、JS例外・外部HTTP要求0件を確認。HTML直接ロード。実機・他ブラウザ・印刷未検証。検証点に合うことは独立実機検証や未知領域の精度保証ではない。基準器の不確かさ、非線形歪み、画像変更、認証検査は対象外。入力は外部送信・永続保存しない。

重複確認: 専用ブランチ732項目名と関連READMEを確認。ReceiveMarginおよびCushionCalibrateと重複する案は不採用。ScaleTraceは既知校正値の画像加工後の引継ぎであり、本作は基準点からの校正モデル選択。全既存ソースの網羅比較は未実施。
