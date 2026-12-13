# StripeAlign — 段染め糸の柄合わせ / MVP 2026-12-14

対象：靴下を編む人、毛糸店、編み物教室。日本のAmi-Chiku labo（左右の模様の開始位置を揃える方法）、Keitoya（柄合わせ用の専用糸）、英国Simply Yarn（同じ位置まで糸を巻き取る手順）は実際の課題を示す。RavelryのRegia Pairfect 4-ply掲載ページでは6,882件のプロジェクト（調査時点、売上ではない）。
- https://amichikulabo.com/howto/柄合わせ/
- https://keitoyajp.com/perfekt-socks/
- https://simply-yarn.com/guides/how-to-knit/self-striping-socks
- https://www.ravelry.com/patterns/library/pairfect-socks

競合・代替：LoopRippleは色周期の編み地予測・安定性評価、Stash2Goは色プーリングの幅比較、専用糸Pairfectは開始位置の目印を提供。StripeAlignは左右の段ごとの消費量が異なる場合も、残り糸と取り分け上限の下で2足目の開始位置を比較する点に特化。競合全機能、独自性、市場規模、支払意思は未検証。
- https://play.google.com/store/apps/details?id=com.loopripple.app
- https://stash2go.com/docs/color-planning.html

使い方：index.htmlをブラウザで開く。色IDと区間長、段数と左右の1段消費量、開始位相、残糸長、取り分け上限を整数cmで入力。最大24色区間・周期2000cm・120段。各段の相対位置16点で同色の点数を最大化し、同点なら取り分け最小。周期以上の取り分けは同じ模様で材料を余計に消費するので除外。上位5件・左右と無調整の柄比較・JSON保存・印刷・自己テスト付き。例：無調整61/480、112cm取り分けで427/480、必要1148cm、残り140cm。表示色は色IDの識別用。

テスト：node test.cjs（独立した区間検索・全候補列挙300例、自己テスト11件、固定例、最大周期/段数）；python test_browser.py（Playwright、/usr/bin/chromium、HTML直接読込、操作・JSON・不足・不正入力・旧結果無効化・390px幅、外部HTTP/JS例外0件）。いずれも合格。実編み、印刷実行、他ブラウザは未検証。

制限：同方向の正確な反復、段ごとの均一な消費量、16点の離散評価。測定誤差・結び目・色のグラデーション・逆方向・作り目等は別途確認。実際の柄一致を保証しない。切断せず仮測定を推奨。外部API・課金・入力の送信・自動保存なし。既存666項目の名称とSkeinMatch（ロット配分）、SkeinSwitch（交互編み）READMEを確認。全ソースの網羅比較は未実施。
