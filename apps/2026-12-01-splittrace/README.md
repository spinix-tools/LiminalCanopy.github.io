# SplitTrace — A/B割付異常の区分監査
2026-12-01 / MVP / 外部依存なし（実行時）

## 対象・選定理由
EC/CRO担当、実験基盤・分析担当者。全体のA/B件数が予定比率どおりでも端末などの区分で逆方向の異常が相殺され得る。日本語の実務解説と海外の実験基盤・専用計算サービスは課題の存在を示すが、利用者数・支払意思は未計測。
- 国内向け解説: https://disassemble-channel.com/ab-testing-statistics/ ; https://syp.vn/ja/insights/sample-ratio-mismatch
- 海外: https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/experimentation-keys
- 競合: https://srm.osc.garden/ ; https://www.analytics-toolkit.com/srm-calculator/ ; https://tryclew.io/tools/sample-ratio-mismatch-calculator
- 差別化仮説: 通常の単一集計SRM検査を補い、全体と重複しない複数区分の二項検定、Holm補正、符号付き偏差と相殺率を一括表示。競合全体で唯一とは未確認。専用ブランチの351ディレクトリ名と SRM / sample ratio / A/B test / サンプル比率 のコミット検索で直接重複なし。CSS案は既存LayerDelta/LayerPilotと重複のため不採用。

## 利用方法
index.htmlを開き、匿名の集計値を区分名,A件数,B件数の形式で入力。タブ区切りも可。最大60区分、合計200,000件、共通の予定A率0.1〜99.9%。監査、警告フィルタ、JSON保存が可能。サンプルは全体1500:1500、区分2件警告、偏差相殺率100%。

## 方法と制約
観測値以下の確率質量を合計する両側正確二項検定（浮動小数、同値判定の対数許容差1e-7）。対数空間で計算し極小p値のアンダーフローを避ける。全体と各区分を一つの検定族としてHolm補正（依存に対しても有効）。相殺率=1-|総偏差|/各区分の絶対偏差総和（全偏差ゼロなら未定義）。固定時点、独立ベルヌーイ割付、同じ予定比率、事前定義の互いに排他的な区分を仮定。逐次監視、固定人数割付、重複集計、3群以上、結果の因果・有効性の保証は対象外。個人情報や秘密を入力しないこと。通信・登録・追加API不要。

## テスト結果
`python test.py`（Node.js、SciPy、statsmodels、Playwright、Chromiumが必要）。SciPy binomtest 606/606（極小値は閾値以下を比較）、Holm 5/5、入力拒否5/5、200,000件境界、相殺サンプル合格。Chromiumインライン読み込みでフィルタ、JSON実ダウンロード、入力変更、エラー、HTML文字列非実行、390px横溢れなしを確認。ページ例外・外部HTTP要求0件。実験ログ実データおよび市場性は未検証。
