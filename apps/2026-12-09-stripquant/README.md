# StripQuant / 暗室露光計画
2026-12-09 · v1.0 · 日英併記、単体HTML、登録・外部通信不要。

## 対象・市場・差別化
銀塩写真の暗室利用者、写真教室、レンタル暗室。国内ではモノクロ暗室のレンタルとテストプリント実習が有料で提供されている（ホトリ https://fotori.net/?cat=110 、アトリエ シャテーニュ https://atelier-chataigne.org/?page_id=7 ）。海外には既存のF-stopテストストリップ計算機（Due Form https://dueformeditions.com/utilities/test-strip-calculator/ 、Silverlog https://silverlog.app/tools/printing-calculator ）、専用タイマー（Safelight https://apps.apple.com/us/app/safelight-darkroom-timer/id6766540911 ）がある。点灯遅延の校正も実在する課題（Darkroom Automationの公開資料 https://www.darkroomautomation.com/support/AppNotePH212LampDelay.pdf ）。既存製品の全機能は未調査。差別化仮説はタイマーの時間刻み・最短設定時間・点灯損失の範囲・設定時間の総上限を同時に満たし、最大ストップ誤差を最小化する計画表。需要規模、支払意思、実機での効果は未確認。会話履歴と関連4語のコミット検索で直接的重複なし、全ソースの網羅比較なし。

## 使用・計算
index.htmlをブラウザで開く。最初の有効露光、段数（2〜16）、EV刻み、タイマー刻み、最短設定、1回の等価損失の上下限、合計設定時間上限を指定して計算。表・図・CSV・印刷に対応。設定時間の刻み数は最大12,000。各回の照射後に消灯して1帯ずつ覆う。帯iの目標は base×2^(i×step)（iは0始まり）、累積有効露光は累積設定時間から(i+1)回分の等価損失を引いた区間。区間端の絶対log2比の最大値を動的計画法・累積最小値で最小化する。比較基準は各増分に平均損失を足し独立に丸め、最短時間を守る方法。初期例：最大誤差0.231326→0.161956 EV、合計設定時間6.5秒。

## テスト・制限
node test.cjs：全列挙参照500件、境界10件合格。python test_browser.py（Playwright、/usr/bin/chromium）：同一HTML直接読込、計算、条件変更、解なし、不正入力、リセット、CSV実保存、390px幅、JS例外・HTTP要求ゼロを確認。file URLは管理ポリシーで拒否された。印刷の実行、他ブラウザ、実際の印画紙・照射装置は未検証。一定の光量と加算的な等価損失を仮定し、相反則不軌、非線形応答、感材差は対象外。明室で計画・印刷するためのツールであり、セーフライトや実機タイマーではない。画面光によるかぶりに注意。個人情報・秘密情報の収集、外部API、有料サービスなし。
