# DewHandoff — 露点余裕ログ監査 / Dew-point margin log audit
2026-12-05 · MVP 1.0

## 対象・選定理由・差別化仮説
美術館・資料館の保存担当、小規模展示施設、保管・搬入担当。国内の文化財虫菌害研究所は温湿度記録から結露しやすい箇所を推定する方法を紹介し、国立文化財機構の相談窓口も温湿度変動を扱う。海外のCanadian Conservation Instituteは冷えた美術品と室内露点の比較を搬入時の検討事項としている。需要の間接証拠であり、販売件数・市場規模は未確認。

競合：パラダイムの湿度・露点計算、Vaisalaの湿度変換、Climetryの表面結露計算。DewHandoffは単発計算に対し、独立した2系列の数値CSVを過去方向に照合し、測定誤差範囲・古い測定値・追加余裕を区別して監査CSVに保存する。既存ロガーの補完が仮説であり、機能の世界初は主張しない。

## 使い方 / Usage
index.htmlをブラウザで開く。サンプルを変更するか、室内ログ `minute,air,rh` と表面ログ `minute,surface` を貼り付けまたは1ファイルずつ読み込む。共通起点の整数分、昇順、重複なし、数値のみ、各5000行以内。温度5〜45℃、RH10〜100%。誤差・追加余裕・最大経過分を指定して照合。表示は各フィルター先頭300件、CSVは全件と設定を出力。登録、外部ライブラリ、API、通信、入力の永続保存なし。

## モデルと限界
水面基準Magnus式（17.62, 243.12）。直近の過去室内測定点のみを参照し、経過上限を超えれば未判定。表面温度と露点の差の下限・上限を、温湿度と表面温度の指定誤差区間の端点から計算。RH上限は100%。上限≤0は露点以下の範囲、下限>追加余裕は余裕あり、その他は要確認。これは測定誤差の決定論的範囲で、確率や信頼区間ではない。時間差中の変動、測定位置差、実際の結露、霜点、連続時間、開梱可否、保存基準の適合を保証しない。時刻同期・CSV変換は利用者が行う。

## テスト / Tests
`node test.cjs`: 200生成シナリオ×20行=4000行を独立の水蒸気圧数値逆算・8端点列挙・過去点検索と照合、9不正入力拒否、5000行上限、固定サンプル、CSV検証に合格。サンプルは余裕あり3、要確認2、露点以下1、未判定1。
`python test_browser.py`: システムChromiumとPlaywrightでHTMLを直接読み込ませ、絞り込み、CSVダウンロードと設定、入力変更時の結果無効化、ファイル読込、エラー、390px横溢れなし、JS例外・HTTP要求0を確認。初回はテストの操作順が誤っていたため修正して再実行。file URL・他ブラウザ・実機測定は未検証。

## 参考 / Sources (accessed 2026-12-05)
- 国内需要: https://www.bunchuken.or.jp/management/1695.html/ ; https://cpcp.nich.go.jp/modules/r_free_page/index.php?id=19
- 海外需要: https://www.canada.ca/en/conservation-institute/services/conservation-preservation-publications/technical-bulletins/effective-packaging-transport-artwork.html
- 競合: https://www.paradygm.co.jp/portal/equip-design/simulation/humidity-dew-point ; https://www.vaisala.com/ja/calculators/humidity-calculator ; https://www.getclimetry.com/tools/relative-humidity-calculator
- 式: https://docs.vaisala.com/r/M212417EN-L/en-US/GUID-EBE2B115-3C98-4C8C-9F2D-A2FF1EFECFCC
- 重複確認: 会話内先行作品とGitHubのdew point / condensation / 結露 / humidityコミット検索で直接重複なし。全apps一覧・全ソースは未確認。
