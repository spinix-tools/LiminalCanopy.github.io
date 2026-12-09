# JoinLens — CSV結合の事前診断 / CSV join preflight

2026-12-09 | `index.html` をブラウザで開く。依存ライブラリ・API・通信なし。架空サンプルから始められる。機密・個人情報は入力しないこと。

## 対象・選定理由
Excel/Power Query 利用者、業務データ担当、データ分析学習者。結合後の重複増殖は集計ミスやメモリ消費につながる。日本語の Microsoft サポートにはクエリのマージがあり、海外の pandas も重複キーによる直積・検証機能を明記する。需要の存在を示す間接証拠であり、利用者数や支払意思は未検証。
- 日本: https://support.microsoft.com/ja-jp/excel/combine-multiple-queries-power-query
- 海外: https://pandas.pydata.org/docs/user_guide/merging.html
- 直接競合: https://arzentiq.com/developer/csv-merge （結合、重複・未一致の計数）

## 差別化仮説・実装
結合結果を生成せず、キー別の左右件数から内部・左・右・完全外部結合の行数を予測。左結合の増加行数と未一致を表示。完全一致との差、NFKC/空白/小文字化で合流した元表記、空キーの扱いを比較。複合キー、絞り込み、JSON保存。各CSV 2MB・20,000データ行まで。元データの変更・送信なし。サンプルでは内部結合7→8行、左結合10行（入力6行から4行増加）。競合にも重複診断はあり、独自性は事前のキー別増殖・正規化の比較に絞る。

## テスト
`node test.cjs`: 独立二重ループ2,400条件、CSV引用符・複合キー・表記合流・上限検査、20,000×20,000=400,000,000行の予測に合格。`python test_browser.py`: Chromium の同一HTML直接読み込みで操作、JSON実ダウンロード、不正入力、390px幅、JS例外・HTTP要求なしを確認。file URLは環境ポリシーで拒否された。実データ、他ブラウザ、実市場での検証は未実施。

## 制約
文字列等値結合のみ。CSVはカンマ区切り、ヘッダー必須。SQLのNULL・照合順序、Excelの型変換、ファジー結合とは別。NFKCは意味の異なる文字列も合流させる可能性がある。出力JSONにはキー文字列が含まれるので共有に注意。全件の表示はJSONのみ。過去の会話とGitHubコミット検索（csv join / join audit / fanout / JoinLens）で直接重複なし、全ソースの照合は未実施。
