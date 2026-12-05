# LuxRotation — 展示交替計画 / Exhibition rotation planner

## 使い方 / Usage
`index.html` をブラウザで開く。資料IDと承認済み残り枠（整数 lx·h）、時系列で重ならない展示枠ID・照度(lx)・照明時間(分)・優先点(1–100)・候補IDを入力。`*` は全資料。最大5資料・8枠。JSONは入力と割当、消費量を整数 lx·min で保存する。入力は端末内のみ、外部通信なし。

## 市場・選定理由（2026-12-05調査）
対象：小規模美術館、博物館、資料館、アーカイブの展示担当者。日本では[Panasonic 照明設計](https://www2.panasonic.biz/jp/lighting/plam/manual/plan/museum/)が展示物の保全と露光量管理を説明。海外では[National Gallery Lux Allowance Calculator](https://national-gallery.github.io/Lux-Allowance-Calculator/about.html)が展示期間の総露光量を計算し、[Museum Light Exposure Log](https://play.google.com/store/apps/details?id=com.hammercreative.exhibitlight)（2026-12-02更新、調査時US$5.99）は個別資料の予算・展示期間管理を提供。実務課題と競合の存在は確認したが、市場規模、売上、顧客の支払意思は未検証。
差別化仮説：単一資料の露光予測ではなく、候補・残り枠・展示優先点を同時に制約として、複数資料の交替割当を最適化する。既存製品の全機能比較は未実施。

## アルゴリズム・制限
枝刈り付き全探索。優先点合計最大→充足枠数最大→割当総露光量最小。整数 lx·min で比較。1枠1資料、枠内の途中交替なし。残り枠は専門家が承認し、既往露光・展示外露光・設営等を控除した値を利用者が入力する。重なる日程、スペクトル、UV、温湿度、保存上の安全性は評価しない。照明時間や優先点は利用者が指定する。例は架空で、実際の資料に対する推奨値ではない。

## テスト
- `node test.cjs`：固定6アサーション、独立全列挙との300比較、5資料×8枠の境界、合格。
- `python test_browser.py`：Chromium + Playwright（テスト環境のみ）。HTML直接読込、初期例、JSONダウンロード、入力変更による結果無効化、再計算、エラー、リセット、390px、JS例外・外部HTTP要求ゼロ、合格。他ブラウザ、実際の展示、file URLは未検証。
- 重複調査：会話の既存作とリポジトリの lux / exhibit / 照度 コミット検索（該当なし）。全ソース照合は未実施。
