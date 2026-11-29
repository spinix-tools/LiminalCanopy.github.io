# FitLot — 溝幅のロット設計 / Batch slot-width planner
2026-11-29 · MVP · 日本語 · 外部依存なし

## 対象・市場仮説
レーザー加工の小規模工房、FabLab、教材キット製作者。板厚のロット差と切幅差で組立のやり直しが生じる課題を対象とする。日本の小千谷市ホントカの加工事例とBEAM SETTINGSの日本語計算機は、切幅・はめ合いの調整需要を示す。海外のCutGarage、sparq.tools、LaserPuzzleは実測校正やテスト片生成を提供する。
- https://hontoka.city.ojiya.niigata.jp/galleries/1snFqt83kX95XIuGmamR
- https://beamsettings.com/ja/tools/laser-kerf-calculator/
- https://cutgarage.com/tools/kerf-test-generator/
- https://sparq.tools/
- https://laserpuzzle.app/generators/fit-test/
差別化仮説：単一材料の校正ではなく、複数ロットの許容溝幅を交差させ、必要なCAD寸法の種類を最小化する。ロットをまたぐ加工計画に特化。需要規模、購入意向、独自性の網羅調査は未検証。

## 起動・仕様
index.htmlをブラウザで開き、サンプルを編集して計算。CSV入力はヘッダーなし（名前,板厚min,板厚max,全切幅min,全切幅max）。最大200行、数値は小数3桁まで。全切幅K、板厚T、CAD溝幅W、すき間C=W+K-T。測定余裕で各範囲を拡張。全組合せに対する条件は W>=Tmax-Kmin+Cmin, W<=Tmin-Kmax+Cmax。正のCAD刻みへ切上げ・切下げし、空区間は設計不能とする。残りの区間を右端順に貪欲に選ぶ区間刺突法で幅の種類数を最小化する（右端を選べば最初の区間に当たる任意の解を置換でき、後続区間の被覆を失わない）。CSV・JSON出力。JSONは整数µm。

## 検証
`node test.cjs`：固定11アサーション、独立全探索300ケース合格。サンプル4ロットを2幅（3.000, 3.260mm）に集約、設計不能0。`python test_browser.py`（Playwright・Chromium）：同一HTMLをインライン読み込みし、初期表示、CSV/JSON実ダウンロード、不成立、不正入力、旧結果無効化、リセット、390px幅、JS例外・外部HTTP要求なしを確認。file://起動は検証環境の制限で未検証。

## 制限
板厚方向を差し込む溝のみ。CAM補正なし、単純な切幅モデル、区間内の最悪組合せを仮定。テーパー、変形、強度、物理的適合、実機加工は未検証。現物試験が必要。入力はブラウザ内処理、外部API・有料サービス・アカウント・個人情報収集なし。既存案との照合は直近履歴とGitHubコミット検索（kerf/laser）に限定。
