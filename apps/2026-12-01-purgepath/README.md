# PurgePath / 多色印刷のパージ監査
2026-12-01 MVP。index.html をブラウザで開く。登録・外部API・外部ライブラリ不要。入力は端末内で処理し、永続保存・送信なし。

## 対象・選定理由・競合
多色FDMプリント愛好家、小規模造形工房、メイカースペース。国内では東京九段工作ラボが材料節約を解説、海外ではPrusaSlicerが方向別のパージ行列、OrcaSlicerがインフィルへのフラッシュ等を提供。Bambu/Orcaには自動順序決定もあるとKapyCADが説明しており、本作は代替スライサーではなく独立監査を狙う。市場規模・検索量・支払意思は未測定。
- 日本: https://www.youtube.com/watch?v=-Jl4jbd982s
- 海外: https://help.prusa3d.com/article/purging-volumes-mmu_125097
- 海外: https://www.orcaslicer.com/wiki/print_settings/multimaterial/multimaterial_settings_flush_options
- 自動順序の関連解説: https://kapycad.com/en/academy/printing/multicolor-in-the-slicer

## 差別化仮説・使い方
校正済みの方向別行列を変えず、層間の装填色を引き継いだ全層の最小パージ体積を算出。各層の順列と終了色を状態とする動的計画法。入力順・層内貪欲と比較し、固定層（!）も守る。2〜6色、1〜100層。各層の色順・体積表示、JSON保存、印刷。JSON内部の色番号は0始まり（UIは1始まり）。サンプルの入力順1620、貪欲1350、全層最適1310 mm³（入力順比19.1%削減）。既存apps一覧・関連コミット4語・SpoolFit/SpoolRelay各2件のREADMEを確認、確認範囲では残量割付とは異なる。全既存ソース照合は未実施。

## テストと限界
node test.cjs: 独立全列挙240ケース、入力エラー5件、最大6色×100層合格。python test_browser.py: Chromiumでサンプル、JSONダウンロード、旧結果無効化、入力エラー、リセット、390px表示を確認。JS例外・外部HTTP要求なし。HTMLをset_contentで読み込んだ。実機・スライサーとの照合、材料適合性、G-code、温度・支持材・経路・プライムタワーは未検証。各層で各色を一度のみ使用するモデルで、実際に順序変更可能かは別途確認が必要。数値は廃棄量や節約実績を保証しない。
