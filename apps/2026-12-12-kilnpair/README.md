# KilnPair — 焼成後の蓋合わせ / Fired pottery lid pairing

2026-12-12 MVP。`index.html` をブラウザで開く。サーバー、登録、API、外部通信なし。

## 対象・市場・差別化仮説
日本の陶芸工房・教室、海外の量産型スタジオや手作り陶器の販売者。蓋と本体を別々に焼いた後の再割当を支援する。国内の作家によるミリ単位の蓋合わせの記録 https://www.r-kobo.com/ブロー2026/ブロー2016/ と、海外の作家コミュニティで同規格の蓋を複数の本体間で入れ替える実践 https://community.ceramicartsdaily.org/topic/44013-qotw-recommendations-for-well-fitting-lids/ を需要の定性証拠とした。競合の https://glazecalcapp.com/shrinkage と https://gemsmakers.com/pottery-lid-gallery-shrinkage-fit-calculator.php は主に成形寸法・収縮計算。KilnPairは焼成後の在庫を最大数の1対1組にする点で差別化する仮説。検索範囲での比較であり、世界初・市場規模・支払意思は未確認。

## 使い方・仕様
同形状の落とし蓋のみ。本体内径・蓋の差し込み外径の測定範囲を mm で各30行まで入力（ID,最小,最大,型グループ）。除外ペアは本体ID,蓋ID。直径差の許容区間を指定し計算。上下限の全組合せが範囲内の組、一部だけ範囲内の組を区別。先着割当と増加路による最大マッチングを比較し、試着候補・全行列・JSONを出力。内部は0.01mm単位の整数。要試着込みの別計画は仮の上限で、実際の適合を保証しない。径以外の形状・未測定方向の変形・段差・安全性は対象外。現物確認必須。

## テスト
`node test.cjs`: 300乱数標本×2目的の独立全列挙照合、固定・境界、異常8件、30×30件合格。`python test_browser.py`: Playwright + /usr/bin/chromium でサンプル、除外、結果無効化、JSONダウンロード、異常入力、リセット、390px幅、JS例外・HTTP要求0件を確認。初回はPlaywright同梱ブラウザ不在、システムChromiumで再実行成功。実物での適合、他ブラウザ、利用者評価は未検証。

## 重複確認
この会話の過去案とは用途・機構が異なる。GitHubコミット検索 pottery / ceramic / lid / KilnPair は0件、apps一覧取得は失敗したため全既存アプリとの重複は未確認。
