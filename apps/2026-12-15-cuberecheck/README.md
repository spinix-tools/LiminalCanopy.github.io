# CubeRecheck / 3×3入力再検査（2026-12-15）

## 対象と選定理由
3×3キューブ愛好家、教室、中古品の点検者。日本選手権2026はWCA登録競技者138人（市場人口ではない）。国内外の解法サイトは入力ミスと組立不良を具体的な問題として扱う。需要の存在を示す間接資料であり、検索量・支払意思・市場規模は未検証。

- 日本: https://www.worldcubeassociation.org/competitions/JapanChampionship2026 ; https://solvemycube.app/ja/blog/why-your-rubiks-cube-cant-be-solved
- 海外競合: https://www.cube-solver.app/en-ca/troubleshooting/ （入力・偶奇エラー案内）、https://rubik.page/en/unsolvable-cube.html （面回転候補と修復診断）、https://twistycube.com/solver/ （色入力・誤り案内）。競合にも診断機能がある。
- 差別化仮説: 確認済み面片を固定し、最大2面片の再入力で到達可能になる最小変更候補を漏れなく提示。共通位置と候補の非一意性を可視化し、どこを再確認するか支援する。機能の独占や実際の需要は未確認。
- 重複検査: hourly-app-lab の既存686ディレクトリ名を確認。CubeWitness（手順置換比較・修復）とは目的・入力・出力が異なる。全ソースは未比較。

## 起動・仕様
index.html をブラウザで開く。6面の色を中心の記号 U/R/F/D/L/B で入力し、確認済みの面片を固定して探索。最小距離0/1/2、該当なしを区別し、最小候補全件を選択・反映・JSON保存できる。48面片に対して最大28,440通り（48×5＋C(48,2)×25）を調べる。色数、パーツの種類・向き、ねじれ和 mod 3、反転和 mod 2、置換偶奇を検査。座標規約参考: https://www.kociemba.org/math/cubielevel.htm ; https://github.com/hkociemba/RubiksCube-TwophaseSolver/blob/master/defs.py

標準3×3・中心固定・全色入力・最大2面片の訂正のみ。面の向き自動補正、写真認識、解法、実物の故障箇所の断定は対象外。色は中心記号で対応させる。候補の数は確率ではない。分解・強制回転を指示しない。登録・外部通信・有料APIなし。

## テスト
- `node test.cjs` 合格: 独立した3D座標回転1,000回の到達条件、制限付き独立列挙120件（到達判定は共有）、固定例（完成、エッジ反転、固定、候補一意、3面片ねじれ、置換偶奇、不正入力）。2箇所の誤入力でも最小候補に元の状態が含まれない場合があるためテスト期待値を修正し再実行。
- `python test_browser.py` 合格: Chromium（Playwright）、54面片、固定・解除、候補選択・反映、色変更、JSON実ダウンロード、390px幅、JS例外・HTTP(S)要求0件。HTML直接ロードで検証。実機、他ブラウザ、実ユーザーの効率は未検証。
- 初期例: 1エッジ反転、色数正常。28,440通りを検査し最小2面片・12候補。U8固定で11候補。その他の46面片を固定すると1候補。入力誤りと実物不良は区別できない。
