# ParkClause v1.0 — 駐車料金の不確実性比較

2026-12-20。`index.html` をブラウザで開く。依存ライブラリ・API・通信・登録なし。入力は架空の駐車場A/B/Cの料金のみ。日本語UI、同一通貨の整数最小単位（円、セント等）で入力する。

**対象・選定理由**：コインパーキングを看板で比較する旅行者・イベント来場者。国内では最大料金の区切りと繰返し条件が事業者により異なる。海外でも24時間単位や超過料金がある。市場規模・検索量・支払意思は未調査。

**調査・競合**（2026-12-20確認）：
- [タイムズ：最大料金の種類](https://times-info.net/sp/info/max_fee/)、[エイコー：繰返し適用の違い](https://www.eiko-rent.co.jp/maxprice/)。
- [PPPark!](https://pppark.com/)：駐車場検索・料金比較。[K3 Tools](https://k3tools.com/parkingprice/)：看板入力・最大料金計算。[ぷちツール](https://puchi-tool.com/parking-fee-calculator/)：複数候補・料金曲線比較。
- [Birmingham Airport](https://www.birminghamairport.co.uk/parking/turn-up-prices/)：超過料金・24時間単位。[Calculator Academy](https://calculator.academy/parking-rate-calculator/)：料金・上限・割引の試算。[OnTime Airport Parking](https://ontimeairportparking.com/methodology/)：空港料金と日単位の解釈。

**差別化仮説**：料金規則を一つに決められないとき、出庫遅れ（0〜1440分、合計72時間以内）と規則候補を同時に比較。最悪支払額、最大後悔額、予算超過の最初の遅れ、具体的な反例条件を表示。最大後悔額最小を優先、同値なら最悪支払額最小。候補間の規則は独立に取り得ると仮定。確率や実請求額の保証ではない。過去748件のディレクトリ名を確認、全ソース照合は未実施。

**試験**：`node test.cjs`：固定・境界8、独立分単位計算1600、規則割付全列挙100、全合格。`python test_browser.py`：ChromiumへHTML挿入、初期結果・規則変更・3候補・JSONダウンロード・不正入力・初期化・390px幅、JSエラー/外部HTTP各0。初期例Aは1200〜2000、最高2400、後悔800。Bは1600、後悔400。ブラウザ試験にはPlaywrightとChromiumが必要。

**制約**：一定の時間料金、単一上限、区間境界で課金単位の端数を再計算。曜日・時間帯料金・複合上限・税・割引・無料枠・入庫制限・夏時間・実際の駐車場データは未対応。他ブラウザ・実請求・需要・収益性未検証。
