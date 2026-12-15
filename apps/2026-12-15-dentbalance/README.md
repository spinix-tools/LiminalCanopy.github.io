# DentBalance / 筬通しの偏り補正
2026-12-15 / MVP. index.html をブラウザで開く。登録・外部通信・依存ライブラリなし。

## 対象・選定理由・差別化仮説
手織り愛好家、織物教室、多綜絖織機の利用者。国内のサクポチは筬密度と入れ本数から経糸数を計算、Stack Online Toolsは指定周期による配置計算を提供。海外のWeaveCompassは代替筬の反復配列、Countfolkは有限幅の端数処理を扱う。既存の専用ツールは定性的な需要の兆候。固定目（耳の増し糸・使えない目等）を含め、有限幅全体の累積偏差を厳密に最小化する補完ツールを提案する。市場規模・支払意思・競合の全機能は未検証。
- https://sakupochi.com/weaving-tools/warp-count-calculator
- https://stackonlinetools.com/ja/calculators/weaving-yarn-sett
- https://weavecompass.com/tools/reed-substitution/
- https://countfolk.com/weaving-reed-substitution-calculator/

## 操作・モデル
1〜400目、総0〜3200本、各目0〜8本の上下限、固定位置:本数、筬密度を入力。総本数を固定し max_k |N*S(k)-k*T| を整数二分探索と到達区間で最小化する。S(k)は左からk目までの本数、Nは目数、Tは総本数。表示偏差はNで割る。固定目を含む全体で一様密度を理想とする。複数最適解のうち後ろから理想に近い累積値を選ぶ（空目数・局所偏差の最小化ではない）。配置図、偏差グラフ、CSV、印刷。不成立時は可能な総本数範囲を表示。例：12目20本、1:3 6:0 12:3、最大3本で偏差1.333本、6.667本/cm、幅3cm。糸の太さ、筬筋、物理的な収まり、仕上幅、リジッドへドルの穴/溝制約は対象外。実織りは未検証。

## 検証・重複確認
node test.cjs: 独立全列挙600件、固定・境界・異常11ケースに合格。python test_browser.py: 既存Playwright/システムChromium、HTML直接読込、CSV実保存、入力変更時無効化、不成立・重複・リセット、390px横溢れなし、JS例外・外部HTTP要求0件。file URLは環境ポリシーで拒否されたため直接起動は未検証。他ブラウザ・印刷実出力未検証。専用ブランチ697項目名、HandWeave/WarpPhase/ReedReserve/ReedGap/WeaveSeamのREADMEを確認。WarpPhaseは配色位相、WeaveSeamは浮きの反復境界で機能が異なる。全ソース照合は未実施。
