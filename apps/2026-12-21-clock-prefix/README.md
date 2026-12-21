# ClockPrefix — チェス持ち時間逆算
2026-12-21 / MVP v1.0. `index.html` をブラウザで開く。外部ライブラリ、API、登録、通信、入力の自動保存なし。

## 対象・選定理由
チェスの練習者・クラブ指導者。日本語圏にはUtiluse等の加算・ディレイ対応時計がある。海外のChess Clock（Giulio Di Maria）はGoogle Play掲載で50万以上のダウンロード（時計全般の需要、当アプリの利用見込みではない）。Time Control: Clock Labは時間配分やシナリオ比較を既に扱う強い直接競合。差別化仮説は、固定した自分の思考時間列と最終予備時間から、途中で一度も時間切れしない最小開始時間を両方式で厳密に逆算し、支配制約を示すこと。無料の練習前後の検算用途。市場規模・支払意思・競合全機能は未検証。
- 日本語圏: https://utiluse.com/ja/chess-clock/ ; https://cligc.com/ja/chess-clock
- 海外: https://play.google.com/store/apps/details?id=giulio.di.maria.chessclock.google ; https://play.google.com/store/apps/details?id=com.timecontrol.app
調査日: 2026-12-21。既存770項目名、TickLens・TurnLedger・RankRescue960・LaneCadence・PaceReserveのREADMEを確認。クロスワード案はClueBridge/ClueRelayと重複するため棄却。全既存コードは未照合。

## 操作・計算
開始時間、加算/猶予、最終予備、各手の思考秒を入力。最大200手、各0〜3600秒、開始1〜1000000秒。フィッシャーでは手を完了する前に残り時間が正（整数で1秒以上）である必要があり、完了後に加算。ディレイでは max(0,思考秒−猶予) を消費。各手の完了前に必要な開始時間と最終予備を満たす下限の最大値が最小開始時間。同点制約は最初のものを表示。時間切れ後の数値は仮計算。開始上限を超える最小値も表示するが適用不可。グラフ、手別表、両方式を満たす開始時間の適用、JSON出力。例：25秒、5秒加算/猶予、予備10秒、12/14/2/2/2秒 → 最小22秒/26秒。実機時計、相手の時間、複数期間、細かい小数、公式規則の裁定、実戦中の補助は対象外。

## テスト
`node test.cjs`：500生成列×2方式の独立逐次シミュレーション・開始時間全探索照合、固定/境界8、不正入力7、全合格。`python test_browser.py`：Playwright＋/usr/bin/chromiumでHTML挿入、サンプル・適用・JSON実ダウンロード・入力変更・時間切れ・不正入力・リセット・390px幅、JS例外/外部HTTP(S)要求0。初回リセット不具合（form.resetの名前衝突）を修正し再試験合格。file://直接起動、他ブラウザ、実対局未検証。
