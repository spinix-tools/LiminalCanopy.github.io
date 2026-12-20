# SIM Window / eSIM有効期限監査
2026-12-20 · MVP · `index.html` をブラウザで開く。依存・外部通信・登録・課金なし。

## 対象・市場・差別化仮説
海外個人旅行者、複数国周遊者、旅行準備の支援者。2025年の日本人出国者は延べ約1,473万人（前年比13.3%増、JTB 2026-08-17）。国内のトリファは周遊プランと対象国で電波を捕捉した時点からの期限を説明。海外のeSIM ioも早期開通の注意を案内。Xplore、shibaSIM、SimScoutなどは旅程と価格・容量に基づく比較を既に提供する。差別化仮説は、販売元を問わず利用者が選んだ割当について、開通時刻の不確かさと共通安全幅を監査すること。支払意思・市場規模・競合全機能は未検証。
- https://www.tourism.jp/research-reports/jtb-outbound-report-202608/
- https://erake.freshdesk.com/ja-JP/support/solutions/articles/151000210992
- https://esim.io/support/plans/visiting-several-countries-which-plan
- https://www.xplore.to/tools/esim-trip-planner
- https://shibasim.net/en/esim-trip-optimizer
- https://simscout.github.io/

## 使用法・モデル
最大60区間・60プラン。CSV風の手入力（引用符なし）、国コード、相対整数時間、必要MB、割当ID、対応国、最早/最遅開通、有効時間V、総容量、予備率を指定。各プランの共通安全幅は [max(区間終了−V), min(区間開始)]。入力幅が全包含なら安全、一部交差ならリスク、交差なしなら不成立。国と予備込み容量（区間ごと切上げ）も判定。各プランの開通幅は独立で、割当固定。JSON出力、印刷ボタン。サンプルは架空。日次制限、速度低下、現地時刻/DST、実電波、契約、価格比較、割当最適化は対象外。個人情報を入力する必要はない。入力を送信・永続保存しない。

## テスト・重複確認
`node test.cjs`：固定10件、整数開通時刻を全列挙する独立照合1000件、全合格。`python test_browser.py`（既存Playwright/Chromium）：安全/リスク/不成立、編集後無効化、不正入力、JSON実ダウンロード、390px幅、JS例外・HTTP要求0件。file URL直接起動は環境制限で未検証、HTML直接挿入で試験。印刷実出力、他ブラウザ、実契約は未検証。専用ブランチappsの736項目名と会話内の直近3作品を照合。グラフの色覚対応案は既存SURIWAKE GRAPHと重なるため棄却。全ソース照合は未実施。
