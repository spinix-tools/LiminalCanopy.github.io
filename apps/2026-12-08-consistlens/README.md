# ConsistLens — DCC 重連アドレス監査 / consist address audit

2026-12-08 MVP. `index.html` をブラウザで開く。ビルド・アカウント・API不要。すべて端末内で計算し、JSONと印刷で持ち出せる。

## 対象・選定理由・差別化仮説
国内の鉄道模型DCC利用者、クラブ、運転会の編成担当者。国内では[KATOのDCC案内](https://faq.katomodels.com/DCC-66135e731379280025862470)と[DesktopStationの導入資料](https://desktopstation.net/jp/howto/)があり、機器・技術支援の市場がある。海外では[JMRI DecoderPro](https://buildsaee.jmri.org/help/en/html/apps/DecoderPro/Roster.shtml)が台帳・実機設定、[TCS CS-105](https://docs.tcsdcc.com/wiki/CS-105)が重連設定を提供し、短アドレスとの競合も説明している。これらと競う機器制御ではなく、運転前のCV19台帳監査・希望編成との比較・変更両数最小化に限定する。無料で配布し日英キーワードによる検索流入を検証する仮説。市場規模・支払意思・競合全機能は未確認。

## 使用法
1行1両の `ID,S3,10,Blue,F` 形式（短S/長L、現在CV19、希望編成、相対方向F/R）。単独は `-`、F。60両まで。台帳外の使用済み短アドレスも記入する。監査後、提案値の仮想反映で再検査できる。JSONは入力・問題・現在の指令先・提案値を含む。

モデル: [TCS CV19](https://docs.tcsdcc.com/wiki/CV_19) と [CV19 Consisting](https://docs.tcsdcc.com/wiki/CV_19_Consisting) の速度応答モデルを使用。短/長を別アドレス空間とし、CV19=0は単独、128は不受理。長は1〜9999（実機の対応範囲は別）。全基本短アドレスと外部予約短アドレスを候補から外す。重複基本アドレスはCV19のみでは直せないため提案停止。各希望編成に別々の短アドレスを割り当て、ハンガリアン法で変更するCV19の両数を厳密最小化する。同点の解は一つ表示。提案は最終状態のみで、途中の移行順序は生成しない。CV29・CV21/22、実際の速度同期、物理的向き、コントローラ独自MU、台帳外の長アドレス、実機への書き込みは対象外。実測・説明書・個別の検証が必要。個人名不要、外部送信なし。

## 検証
`node test.cjs`: 600件の独立全列挙との割当比較、200件の計画再監査、200件の台帳全列挙との最小変更比較、固定/不正入力、60両の最大規模に合格。初期例は4指摘、3両の変更で再監査0指摘。
`python test_browser.py` (Playwright, Chromium `/usr/bin/chromium`): file URLが環境で拒否されたため同一HTMLをset_contentで読み込んだ。実ボタン操作、JSONダウンロード、仮想反映、旧結果無効化、不正入力、HTML文字列の非実行、390px横溢れ、JS例外0、外部HTTP要求0を確認。実機・他ブラウザ・印刷ダイアログ未検証。

重複調査: hourly-app-lab/apps の528項目名とDCC・consist・鉄道模型・CV19のコミット検索を確認。ハンドベル案は既存bellrescue/bellcover/bellreserve等から不採用。全ソース精査ではない。
