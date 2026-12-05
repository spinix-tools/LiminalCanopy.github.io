# DitherLedger — 撮影位置の分散監査
2026-12-05 / MVP v1.0 / index.html をブラウザで開く。登録・外部API・通信・追加課金不要。

## ターゲット・選定理由
天体写真愛好家、天文部、撮影・画像処理の講師。ディザリングで撮像位置を変え、固定パターンノイズを低減する工程がある。国内のアストロアーツ（ステラショット）と天体写真の世界に実践解説、海外ではPHD2・N.I.N.A.・APTにディザー設定がある。需要の間接証拠であり、利用者数・支払意思・収益性は未検証。
- 国内: https://register.astroarts.co.jp/products/stlshot/stories/photo/index-j.shtml / https://ryutao.main.jp/tips_howto35.html
- 海外: https://openphdguiding.org/man-dev/Advanced_settings.htm / https://www.nighttime-imaging.eu/docs/master/site/advanced/dithering/ / https://astrophotography.app/usersguide/dithering_and_guiding.htm
- 関連競合: PHD2 Log Viewer（ガイド性能・ログ可視化）https://adgsoftware.com/phd2utils/ 、Siril（位置合わせ・共通領域の切出し）https://siril.readthedocs.io/ja/stable/preprocessing/registration.html

## 差別化仮説・操作
指令や撮影予定でなく、同一参照画像への実測平行移動量（撮像ピクセル、撮影順）をCSV x,yで入力。全ペアのユークリッド距離、閾値以下の近接数、各フレームの最近接距離、連続近接の最長枚数、XY等縮尺散布図、共通矩形面積を同時に確認。共通面積は max(0,W−X幅)×max(0,H−Y幅)。長い近接連鎖は同一位置を意味しない。2〜2,000枚、CSVファイル500KB以下。画面は先頭100行、CSV/JSON出力は全行。入力編集で結果を無効化。合成デモは近接7/28ペア、6/8枚、共通99.260%（表示99.26%）、連続3枚。暗枠（ダーク補充）、星携（接眼レンズ）、FocusPatch、LapseWeave、露光段取り、露光しらべ等とは対象が異なる。専用ブランチ456ディレクトリ名・関連6 READMEを確認。全ソース・競合全機能の網羅確認は未実施。

## テスト結果・制限
node test.cjs: 固定アサーション、独立距離・整数画素面積の参照計算400ケース、2,000枚上限合格。python test_browser.py: Chromium（Playwright、/usr/bin/chromium）でデモ、閾値、旧結果無効化、実CSV読込、CSV/JSONダウンロード、不正入力、リセット、390px表示、JS例外・HTTP要求0件を確認。file URLは環境管理制限で拒否され、同じHTMLをset_contentで検証。他ブラウザ・実画像・ノイズ改善・実需は未検証。実際のディザー指令成否、回転・歪み・拡大縮小、補間、画像重み、実スタックの寸法は扱わない。ガイドログやSiril seqの直接読込なし。元画像・位置情報・個人情報は不要。
