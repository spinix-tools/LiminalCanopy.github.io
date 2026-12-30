# Intermod Junction — 歪みの合流点
2026-12-30 / MVP 1.0. index.html をブラウザで開く。外部通信、録音、依存ライブラリ、追加APIなし。

## 対象・選定理由・差別化仮説
DTM制作者、ミックス担当、音響教育者。国内のSleepfreaksはサチュレーションの使用法を解説し、Tonecraft TokyoのSCOPE3はミックスの比較・診断を提供。海外のDDMF PlugindoctorとOD Examerには相互変調測定機能がある。関連需要の手掛かりであって本アプリの市場規模・支払意思は未確認。差別化仮説は、同一の非線形処理を個別トラックに置く場合と合流後に置く場合の差だけを、周波数別の符号付き成分と試聴で比較できること。
- 国内: https://sleepfreaks-dtm.com/dtm-mix-technique/dist-effect/ ; https://tonecraft02.gumroad.com/l/scope3
- 海外: https://www.ddmf.eu/plugindoctor/ ; https://ohlhorstdigital.com/examer/

## 操作・モデル
20〜3000整数Hzの位相0余弦波2本、振幅各0〜0.5、y=x+qx²−cx³ (q=0〜0.5,c=0〜0.3)。個別 y(A)+y(B) とバス y(A+B) を符号付き周波数係数の畳み込みで厳密に展開（浮動小数点、1e-12以下の成分を省略）。同一周波数は合算、DCも解析RMSに含む。差はバス−個別。入力周波数に重なる差のRMSも別表示。初期220/330Hz: 差RMS 0.076419、入力周波数に重なる差RMS 0.056250。3方式の合成音をDC除外・共通ゲインで1.5秒試聴、CSV出力。実プラグイン、音源の動特性、位相可変、等ラウドネス、実楽曲、聴感上の良否は対象外。保護楽曲・録音不使用。

## テスト・重複
node test.cjs: 212ケース合格（200生成条件×32時点の直接多項式照合、RMS数値積分、零差、異常、CSV）。python test_browser.py: Chromium HTML直接注入で初期値、3試聴開始・停止・自然終了、CSV実ダウンロード、入力変更・不正値・初期化、390px幅、HTTP通信・JS例外なし。file URLは環境ポリシーで遮断されたため未検証。実聴・他ブラウザ・実機・市場検証なし。専用ブランチの879項目名と関連README5件を確認。Alias Ledgerは折り返し、Crossfoldは線形モノ合算、Comb Compassは遅延設計。本作は非線形処理の配置差。全ソース網羅比較ではない。直接Git通信はDNS失敗、GitHub連携で保存を試行。
