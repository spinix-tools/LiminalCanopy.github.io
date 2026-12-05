# ScanProof / QR印刷実測監査 v1.0
2026-12-05。index.htmlをブラウザで開く。登録・通信・外部ライブラリなし。匿名の条件名と試行数だけを入力する。個人情報やQRの内容は不要。

## 対象・選定理由
印刷会社、小規模店舗、イベント・販促担当。国内の[デンソーウェーブ](https://www.qrcode.com/howto/app.html)は機器による読取性能差を明示し、[西谷印刷](https://nishiyap.co.jp/column/2026-09-24-qr-code-print-size.html)は実寸・複数端末の確認を推奨。海外の[CirculateQR](https://www.circulateqr.com/tools/qr-code-size-calculator)は理論サイズの計算、[VISU](https://visu.network/tools/qr-code-tester/)は画像の余白・コントラストなどを測定、[QR Studio](https://getqrstudio.app/tools/size-calculator)は試し刷りを提案。市場規模・支払意思は未検証。

## 差別化仮説
理論サイズや画像品質でなく、幅×現場条件ごとの成功・失敗回数を入力し、全条件で成功閾値を満たし失敗ゼロの登録候補から最小幅を選ぶ。より小さい未確認候補と必要な追加成功回数、非単調な観測を表示し、未試験条件に外挿しない。競合に同機能がないとは断定しない。先行会話の作品とGitHubコミット検索（QR、QR code、QRコード、barcode、scan proof、ScanProof）を確認し直接重複なし。全ソース未照合。

## 操作・制約
幅・条件は各12件まで、最低成功1〜100回。試行数0〜10000。幅・条件の変更は新規試験表（記録消去）、閾値変更は即時再判定。失敗1回以上は不合格とする保守的な固定ルール。最小幅候補は実測結果の範囲内のみ。JSON保存・再読込、CSV、印刷用検査表。CSV条件名の先頭が数式記号の場合はアポストロフィを付加。QR生成、実際のスキャン、ISO/JIS認証、統計的信頼性、機器・印刷ロットの一般化は対象外。サンプルは架空。初期例：30mm確認済み、25mm未確認、あと2回成功すれば25mmが確認済みになる。

## テスト
node test.cjs：500生成標本の参照計算照合、固定11アサーション合格。初回は非単調ペア数の期待値を1から3へ修正。
python test_browser.py：Chromium set_contentで実HTML、回数・閾値変更、異常値、JSON保存/再読込、CSV保存、12×12表、390px表示、HTTP要求・JS例外0件を確認。file URLは管理制限で拒否されたため直接起動未確認。実印刷・読取、印刷ダイアログ、他ブラウザ未検証。
