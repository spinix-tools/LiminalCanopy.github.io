# YardGauge / 模型入換線の長さ診断
2026-12-10 · MVP 1.0 · 依存ライブラリ・サーバー不要

**使い方**: index.html をブラウザで開き、貨車の占有長、3側線の有効長、初期配置、側線1の目標順、機関車・引上線長を入力。診断ボタンで現在の成立性、最小必要長、最短手順を計算。前・次で手順を再生し、JSONを保存できる。

**対象・選定理由**: Nゲージ等の小型レイアウト設計者、入換運転の愛好家。国内ではKATO公式の[レイアウト例](https://www.katomodels.com/unitrackplan/plan_b)が編成交換・入替を提案し、[国内個人の入換線解説](https://mvrgourmet.com/20250629-usegap/)もある。海外では[Inglenook](https://apps.apple.com/jp/app/inglenook-train-yard-puzzle/id6828999529)が最短手数のヒント付きパズルをアプリ内購入で提供、[Shunting Puzzle](https://play.google.com/store/apps/details?hl=ja&id=biz.minutiae.shuntingpuzzle)は所有車両から課題生成（100+ダウンロード表示）。[2019年の研究](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v26i2p8)も有限の引上線における最短手数を扱う。2026-12-10確認。市場規模・支払意思は未検証。

**差別化仮説**: ゲームではなく実測mmの異長貨車と側線長を入力し、特定の目標編成に必要な最小引上線長を逆算する設計前診断。既存競合の全機能を網羅確認していない。過去会話の案と関連語 shunting, railway, inglenook, yard, rail, siding, 入換 のGitHubコミット検索で直接重複なし。apps一覧取得失敗、全コード比較なし。

**モデル**: 最大6貨車、3側線。側線の手前から連続貨車を別の側線の手前に順序保持で移す1移動を単位とする。移動間に引上線へ残置しない。機関車＋貨車が引上線に収まり、貨車が側線有効長以内であることを制約とする。BFSで最短移動、長さに対する単調性を使い二分探索で必要最小整数mmを求める。機関車の側線進入余裕、曲線、連結器操作、電気、物理安全は対象外。実車には使用しない。

**テスト**: `node test.cjs` で独立順列・分割全列挙と反復距離緩和による80生成ケースの最短手数・最小長照合、8不正入力、固定ケース、最大6両を合格。`python test_browser.py` (Playwright + /usr/bin/chromium) でブラウザ操作・7手再生・戻る・入力変更時の無効化・JSON実ダウンロード・初期化・390px表示を確認。JS例外・HTTP要求0件。実模型、他ブラウザ未検証。初期例は140mmでは不成立、最小170mm・7移動。側線2・3を150mmにすると引上線延長だけでは不成立。
