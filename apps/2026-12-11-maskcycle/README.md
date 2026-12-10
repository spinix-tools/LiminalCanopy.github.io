# MaskCycle / 秘匿配置の事前検査 v1.0 (2026-12-11)

対象：統計教育、公開統計の作成担当、調査報告書のQA。架空・抽象の表の秘匿配置を設計する。`index.html`を開く。登録・外部API・通信なし。数値・個人情報・秘密情報を入力する機能なし。

## 選定理由・差別化仮説
- 日本：e-Statの[二次秘匿](https://www.e-stat.go.jp/classifications/terms/90/00/5269)・[秘匿](https://www.e-stat.go.jp/classifications/terms/90/00/5282)の解説。統計センターの[FAQ](https://www.nstac.go.jp/use/archives/order/faq-a/)は集計の細かさと秘匿の関係を説明。
- 海外：[Eurostat SDC tools](https://cros.ec.europa.eu/topic/statistical-disclosure-control-tools)はτ-ARGUSやsdcTableを紹介。[Handbook SDC](https://sdctools.github.io/HandbookSDC/04-magnitude-tabular-data.html)は二次秘匿の最適化手法を解説。[easySdcTable](https://search.r-project.org/CRAN/refmans/easySdcTable/html/ProtectTable.html)もセル秘匿を提供。
- 仮説：本格的な秘匿処理に先立ち、数値不要で配置の問題を学べる軽量な教育・設計ツール。専門ツールの代替ではない。市場規模、検索量、支払意思、競合の全機能は未検証。既存595項目名と関連9 READMEを確認。全ソースの重複確認は未実施。

## 操作・制限
2〜12行・列のセルを切り替え、行計・列計が既知という仮定で、秘匿セルを二部グラフの辺として検査。橋は実数線形等式のもとで自由に変化できない辺。自由度は辺数−頂点数＋連結成分数。橋を含む閉路を追加するため、橋を除いた完全二部グラフ上で既秘匿辺のコスト1、追加辺のコストN+1（N=頂点数）の最短路を選択し反復する。全体最小性は保証しない。初期例は9秘匿・橋1・自由度2、1セル追加で橋0・自由度3。案の取消・適用・JSON保存が可能。実数値を復元しない。非負整数、既知ゼロ、上下限、他表、外部情報、秘匿幅、法的審査は対象外。橋ゼロは公開安全性の保証ではない。架空・抽象の設計専用。

## テスト（実施済）
`node test.cjs`：独立行列ランク参照との照合3×3全512配置＋乱数300配置、補完案の単調性と橋ゼロ、12×12境界、固定例、異常入力4件、合格。`python test_browser.py`：Chromiumで初期例、提案・取消・適用、JSON実ダウンロード、編集時の案無効化、12×12、390px幅、JS例外・HTTP(S)要求0件、合格。file URLは環境で拒否されHTML直接読込で代替。他ブラウザ・現場での運用は未検証。
