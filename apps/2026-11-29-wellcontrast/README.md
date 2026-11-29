# WellContrast / ウェル配置の交絡監査
2026-11-29 · MVP · 研究計画補助・教育用

## 対象と選定理由
大学・企業の研究者、実験計画担当、統計教育者。96ウェルの配置だけから、群間差が行・列・外周の位置効果と完全に交絡していないかを測定前に確認する。測定値、実試料名、個人情報は不要。
国内の需要の手掛かり：BMG LABTECH日本語解説は蒸発と外周対策を説明し、富士フイルム和光純薬は国内生産の96ウェル製品を掲載。市場規模・利用意向は未測定。
海外：LabCanvasとPlatePlannerは配置作成とランダム化、WellScapeは実験計画と空間診断を提供。差別化仮説は既存の配置を監査し、指定モデルで各群間差が数学的に識別できるかを個別に判定すること。競合の全機能・独自性・収益性は未検証。
- https://www.bmglabtech.com/ja/the-microplate-utility-in-practice/
- https://labchem-wako.fujifilm.com/jp/category/03107.html
- https://www.labcanvas.com/tools/plate-map-maker
- https://plateplanner.nitro.bio/
- https://geneticslab.letgen.org/mikes-genetics-genomics-workbook/general-lab-methods/wellscape-microplate-experimental-design-and-randomization/

## 起動・機能
index.htmlをブラウザで開く。8×12の空白区切り表、2〜12群（匿名コード）、- は未使用。位置効果を選び監査。各群の数、行・列・外周分布、識別可能性、ランク、残差自由度を表示。最大40のシード付き再配置候補を比較し、識別可能な差の数が増えた場合に反映できる。未使用位置と群別個数は維持。JSON/CSV出力。外部通信・保存・有料APIなし。

## 判定法・限界
加法的固定効果モデル y = 群 + 指定位置効果 + 誤差。全ダミー列を含む設計行列Xについて、群間コントラスト c が行空間に属するかをBigInt整数消去で厳密に判定。rank(X) と残差自由度 n-rank(X) を表示。ランク欠損自体は全コントラストの非識別を意味しない。候補探索は最適性を保証しない。交互作用、ランダム効果、複数プレート、固定ウェル、検出力、実験・臨床妥当性は対象外。

## テスト
node test.cjs / python test_rank.py（NumPy必要）/ python test_browser.py（Playwright・Chromium必要）。16固定アサーション、300生成配置を独立のNumPy SVDランク判定と照合、全合格。列偏在例は行＋列モデルで0/3、分散例と再配置候補は3/3。ブラウザのインライン読み込みで操作、JSON/CSVダウンロード、不正入力、旧結果無効化、390px幅、JS例外・HTTP要求0件を確認。環境のfile://制限により直接ナビゲーションは未検証。既存319アプリのディレクトリ名と関連コミット検索（plate/well/microplate/confounding）を確認、全本文の重複照合は未実施。
