# PlateRisk / 造形バッチの失敗リスク設計
2026-12-04 | `index.html` をブラウザで開く。登録・外部ライブラリ・サーバー不要。

## 対象と選定理由
小規模3Dプリント工房、個人販売者、試作担当者。準備時間の節約と失敗時の再印刷負担が競合するため、異種部品の分割に着目した。
- 日本: SK本舗の複数パーツ配置解説 https://skhonpo.com/blogs/faq/fdm-multiple-parts-layout-technique 、Prusa日本語資料 https://help.prusa3d.com/ja/article/シーケンシャルプリンティング_124589 はまとめ印刷と失敗・干渉の問題を扱う。
- 海外: Rackrew https://rackrew.com/tools/print-farm-calculator は失敗込みの原価、3dp6 https://www.3dp6.com/tools/batch-build-plate-calculator は配置と時間を計算。Gamebob https://www.gamebob.dev/ja/utilities/categories/3d-printing/additive-production-efficiency-calculator/ は一括と順次のリスクを比較。
- 差別化仮説: 部品ごとに時間と失敗確率が異なる場合の任意の混合分割を厳密探索する。需要規模・競合の全機能・支払意思は未検証。検索流入とスライサーとの併用を想定。

## 機能と前提
最大12個の部品、個数上限、準備時間、共通失敗率を入力。プレート成功確率=(1-共通失敗率)×各部品の成功率の積、完了までの期待分=(準備+部品時間の和)/成功確率。失敗時は全時間を消費し同条件で独立再試行。部分集合DPで総期待分を最小化し、入力順バッチ・全個別との比較、計画詳細、JSON出力を提供。共通リスクは全候補に一定倍率を掛けるため、それ単独で最適分割は変わらない。
実配置、干渉、材料、途中停止、部分回収、相関、並列機、納期分布は対象外。入力値の推定誤差や実機での効果は未検証。個数上限は物理的な配置可能性を保証しない。通信・個人情報収集・API課金なし。

## 検証
`node test.cjs` : 独立した集合分割列挙240例、不正入力7例、12個上限1例に合格。サンプルは入力順313.35分、全個別335.18分、最適275.85分（入力順比約12.0%減）。
`python test_browser.py` : Chromium/Playwrightで同一HTMLを読み込み、入力変更・不正入力・JSON実ダウンロード・ラベルの非実行・390px幅・外部HTTP/JS例外ゼロを確認。他ブラウザ・実機未検証。
重複確認: 会話上の先行案とGitHubコミット検索(print/plate/batch/PlateRisk)に直接重複なし。全apps一覧と全コードは未確認。
