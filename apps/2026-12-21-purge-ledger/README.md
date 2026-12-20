# PurgeLedger v1.0 | 色替えパージ量監査
2026-12-21 / 静的HTML MVP

**対象・選定理由**: AMS/MMUなどで多色FDM印刷を行う個人・小規模工房。国内の実測記事は機種や色替え回数による消費差を示す。海外の大学工房やスライサーの資料もパージ削減と色混じりのトレードオフを説明する。需要の兆候であり市場規模・販売実績の証明ではない。

**競合と差別化仮説**: Bambu Studio/PrusaSlicerは方向別パージ設定、Fast AMS Purge Calibrationは実物の色替え試験を提供。本作はスライサーの代替ではなく、使用順または回数表を固定し、現行・比較体積を方向別に掛け合わせ、差分への寄与を順位付けする。未知値を0と扱わず比較可能範囲を明示する。日本語検索「多色印刷 パージ量 比較」、英語「purge volume matrix audit」の流入を仮説とする。全競合の網羅比較・利用者検証は未実施。

**操作**: index.htmlをブラウザで開く。色数2〜8、使用順（最初は装着済みの色）またはN×N回数表、現行と比較案のN×N体積表を入力。行=From、列=To。現行の-は不明、比較案の-は維持。整数mm³、最大100,000色替え。比較・JSON出力・印刷。サンプル: 10回、2610→2100 mm³、差510 mm³。外部通信・登録・永続保存・有料APIなし。

**検証**: `node test.cjs` — 500生成シナリオ×2入力方式を独立した逐次集計と照合、固定・境界20項目合格。`python test_browser.py` — Chromium 390px、編集・未知値・回数表・負の差分・JSON実出力・不正入力・リセット合格、HTTP通信・JSエラー各0。file URLは環境の管理者ポリシーで拒否されたためset_contentで検証。Playwrightと/usr/bin/chromiumが必要。実機・他ブラウザ・実印刷は未検証。

**制約**: G-code/3MFの読込、プリンター制御、初期・終了パージ、ワイプタワー、内部充填、密度、材料適合性、色混じりは対象外。差分は指定した色替え体積のモデル値で、実際の廃棄削減の保証ではない。比較案は実機で検証した値を入力する。既存会話の作品と用途は異なるが、専用ブランチのapps一覧取得に失敗し全過去作品との重複は未確認。

**参照（2026-12-21）**
- 国内実測記事 https://livemyself.com/archives/67057 （2026-09-09）
- 国内設定解説 https://note.com/p_modellabo/n/n88582fa6319f
- Prusa公式 https://help.prusa3d.com/article/purging-volumes-mmu_125097
- University of Edinburgh https://www.ucreate.is.ed.ac.uk/reducing_bambu_lab_waste_filament
- 校正モデル https://3dgo.app/models/makerworld/1467050
- Bambu Studio https://github.com/bambulab/BambuStudio/blob/master/resources/web/flush/WipingDialog.html
