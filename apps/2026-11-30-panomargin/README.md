# PanoMargin — パノラマ撮影計画 / Panorama detent planner
2026-11-30 · MVP · index.html をブラウザで開くだけ。外部ライブラリ、API、登録不要。

## ターゲット・選定理由
風景・建築・360°パノラマの撮影者。撮り直しが難しい場所で、雲台の刻みと角度誤差の予算を事前に確認する。日本では Adobe の撮影解説が重なりを推奨し、Leofoto Japan がクリック式雲台を販売。海外では PTGui の FAQ が重複と視差を扱い、既存計算機も複数ある。需要の定性シグナルであり、市場規模・支払い意向は未調査。
- https://www.adobe.com/jp/creativecloud/roc/blog/photography/panorama.html
- https://leofoto.co.jp/item/item-2750/
- https://ptgui.com/faq
- https://www.legview.com/panorama-overlap-calculator/
- https://photocalcs.uk/composition/panorama-calculator/ （追加バッファ枚数あり）
- https://www.captd.app/tools/composition-planning/panorama-overlap-calculator

## 差別化仮説
理想的な回転角だけでなく、手持ちの雲台の固定刻みを比較し、各撮影の最大角度誤差を含めた最低角度重複率を検査する。360°の継ぎ目も検査。公称と誤差込みの最少枚数を比較し、現場用チェックリストとJSONを生成する。競合全製品の機能調査は未実施。集客は「パノラマ 雲台 刻み」「panorama detent overlap」等の検索を想定。実需要は写真家の試用と再利用率で検証する。

## モデル
水平画角 F=2 atan(sensor/(2 focal))。各中心方向の誤差が独立に ±e の範囲内なら、隣接方向の最大差は step+2e、最低角度重複率の下界は (F-step-2e)/F。各コマの保証幅は F-2e。部分パノラマは両端の余裕を均等配分、全周は360°を等分できる刻みに限定する。候補中の枚数最少（同数なら小さい刻み）を採用。単写なら重複率・刻みは不要。最大30候補、720コマ。
初期例: 36mm辺、35mm焦点、360°、30%重複、±2°、候補10/20/36/45°。誤差なし36°・10枚、誤差込み20°・18枚。
制限: 角度比は画素面積比ではない。誤差は各目標方向からの偏差で、累積誤差やレンズ歪曲、視差、傾斜、多段撮影、実際の合成品質は対象外。チェック状態は再計算でリセット。個人情報・画像・位置情報の取得や送信なし。

## 検証
- `node test.cjs`: 固定6グループ、独立枚数全列挙との照合3,840件合格。
- `python test_browser.py`: Chromiumへの同一HTMLインライン読み込み（環境のfile://制限による）、チェックリスト、JSONダウンロード、再計算、不可・不正入力、リセット、390px幅、JS例外・HTTP通信0件を確認。Python Playwrightと/usr/bin/chromiumが必要（アプリ本体には不要）。
- 既存341アプリの名前一覧と関連コミット3語（panorama、パノラマ、PanoMargin）を確認し直接重複は見つからなかった。全既存アプリの本文照合は未実施。
