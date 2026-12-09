# TankLedger / 水質変動の監査
2026-12-09 MVP。対象は水槽の水質測定を継続する愛好家・小規模店舗・教育用途。換水後の変化を測定値で検証したい場面を想定。

## 選定理由・競合（2026-12-09確認）
- 日本: [Aqua Navi](https://aqua-navi.jp/Aqua_Navi/tools/) は水換えによる硝酸塩希釈、[アクアノート](https://apps.apple.com/jp/app/id6840304944) は測定・換水の記録と計算、アプリ内購入を提供。
- 海外: [AquariumHQ](https://aquariumhq.app/tools/water-change-schedule-calculator) は反復換水・定常濃度、[Plantedwell](https://www.plantedwell.com/tools/aquarium-water-change-calculator/) は換水の希釈グラフ。
- 差別化仮説: 実測履歴と複数回の換水から、誤差込みの希釈のみの予測区間と実測区間の差を監査する。換水の計画ではなく事後検証。市場規模・支払意思・競合全機能は未確認。
- 重複確認: 専用ブランチappsの558項目名、aquarium / nitrate / TankLedger / 水槽 のコミット検索、AquaBudget（複数水槽への交換水割当）とAquaBlend Margin（コーヒー水の配合）のREADMEを確認。全ソース未比較。

## 起動・仕様
index.htmlをブラウザで開く。測定 M,時刻h,濃度,誤差 と換水 W,時刻h,交換率%,交換水濃度,誤差 を時系列入力（最大1000行、同時刻は行順）。一定水量で完全混合とし、C'=C(1-f)+S f を上下端点に適用。各測定で予測を再初期化する。観測−予測の区間が正・負・重なり（微小な浮動小数点差も区別不能）のどれかを表示。JSON出力、印刷。初期例は各分類1件、最初の予測25〜27、観測29〜31、残差2〜6。

## テスト・制限
`node test.cjs`: 独立した重み付き端点全列挙500ケース、固定例、6不正入力、1000イベント PASS。`python test_browser.py` (Playwright/Chromium): 初期表示・JSON実ダウンロード・変更時の無効化・不正入力・リセット・390px幅・JS例外と外部HTTP要求0件 PASS。同一HTMLのset_contentで検証。
交換率は正確、誤差は指定範囲内、濃度単位は全行で統一する前提。残差は測定終点での差であり、生成・消費の総量や原因、飼育上の安全性・適切な換水量ではない。生体、実水槽、他ブラウザ、file URL起動、印刷実行は未検証。登録・外部ライブラリ・外部API・追跡・入力送信なし。
