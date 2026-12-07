# CrossWitness / 交配証拠ラボ v1.0
2026-12-08 — 単体 HTML、登録・外部 API・通信不要。index.html をブラウザで開く。植物の架空データ・教育専用。

## 対象・選定理由・差別化仮説
中学・高校の理科教員、生物学学習者、植物遺伝の教材制作者。国内では検定交雑の仮想実験教材があり、海外では Pearson 等がパネット方格計算を提供する。既存の順方向予測を補完し、同一の未知親に関する複数の交配データを逆向きに検査し、論理的除外と尤度差を区別する。次の交配の識別力を候補別に提示する。教材・授業での共有が普及仮説。市場規模、支払意思、競合全機能、実授業での効果は未検証。

参考（2026-12-08確認）: [たlab](https://ta-lab.jp/materials/biology/genetics-punnett.html)、[大学教材](https://www.tmd.ac.jp/artsci/biol/textbook/genetics.htm)、[Pearson](https://www.pearson.com/channels/calculators/punnett-square-calculator)、[Punnett Square Calculator](https://punnettsquare.org/)、[PeaLab](https://classtodo.com/ja/labs/pealab)。

## 機能・モデル
未知親 AA/Aa/aa、既知の交配相手、顕性/潜性の観測数（各0〜10000、合計1以上）を最大20交配入力。未知親の表現型による候補制約、確率0の観測による除外、最大尤度比と常用対数比、次の交配で1つ以上の候補を除外する条件付き確率（子1〜1000個）、JSON保存。潜性対立遺伝子数 i,t∈{0,1,2} に対し潜性出現率 p=i*t/4。尤度比では全候補共通の二項係数を相殺。独立・完全顕性・誤判定なしの仮定。浮動小数点の表示限界と論理的除外は別。確率は親の事後確率ではない。実際の育種・医療・人の遺伝情報には使用しない。

初期例: 顕性未知親×aa、顕性10・潜性0 → AA/Aaとも整合、Aaの相対尤度1/1024。Aaが真なら次のaa交配10個でAAを除外できる確率1023/1024。AAが真なら有限個の顕性観測ではAaを論理的に除外できない。

## テスト・重複確認
- `node test.cjs`: 配偶子の独立全列挙と追加観測の全二値列を参照に1080ケース、固定・境界12件合格。20交配と尤度のアンダーフローも確認。
- `python test_browser.py`: Chromiumで実HTML直接読込、サンプル、行追加/削除、不正値・保存無効化、JSONダウンロード照合、390px幅、JS例外・外部HTTP要求0。file URLは実行環境の管理制限で拒否されたため直接読込に変更。他ブラウザ・実授業未検証。
- 既存appsの520項目の名前、mendel/punnett/genotype/crosswitness/遺伝のコミット検索、本会話の既存案を確認。直接重複なし。字幕案は既存CueSpan等と重複する可能性があり不採用。全ソースの比較は未実施。
