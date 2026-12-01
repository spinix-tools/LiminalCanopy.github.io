# ShimLot — シム在庫割当 / Batch fit planner
2026-12-01 | MVP v1.0

対象：小規模工房、非安全重要の試作治具・模型製作、組立計画担当者。測定済みの複数箇所に有限在庫を割り当てるとき、先着順では希少な厚みを使い切る問題を解く。

## 市場と差別化仮説
- 日本：ミスミのシム特集（https://jp.misumi-ec.com/pr/featured_kw/sim/index.html ）は厚み精度、形状、材質の選定を扱う。Mahiro Apps（https://mahiroapps.com/tolerance-stack ）は公差積み上げ計算を提供。
- 海外：GUI Tools（https://gui.tw/en/shim-stack-optimizer ）は単一の隙間に対する有限在庫の重ね合わせ、PSG（https://www.psggroupinternational.com/tools/shim-stack-calculator ）はシム枚数の最小化を提供。
- 本作は複数の隙間への単一シムの全体割当を最大化し、測定誤差・板厚公差を最悪値で考慮。需要・収益性・独占性は未検証。既存直近作品とコミット検索6語で直接の重複は見つからなかった（全ソース比較ではない）。

## 使用方法・計算
index.html をブラウザで開く。整数 µm（1 mm = 1000 µm）で隙間,誤差± と板厚,公差±,枚数を入力する。残存隙間は [g-e-t-s, g+e-t+s]。全区間が指定範囲内に入る候補だけ採用。シム不要箇所を先に確定し、残りを増加路による最大二部マッチングで割当。先着順（入力順・在庫順）と比較し、未割当理由と残在庫を表示。JSON保存・印刷対応。最大100箇所・200枚。1箇所に1枚まで。重ね合わせ・形状・材料・荷重・熱変形・安全性は対象外。安全上重要な判断には使用しない。入力値の外部送信・外部ライブラリ・有料APIなし。

## テスト
- `node test.cjs`：初期例3/4対2/4、500件の小規模全列挙参照との照合、7不正入力、100箇所/200枚、全合格。
- `python test_browser.py`（Playwright + /usr/bin/chromium）：実HTMLの読み込み、JSONダウンロード、旧結果無効化、異常値、リセット、390px幅、外部HTTP要求・JS例外0件。file URLは環境管理制限でブロックされたため、set_contentで検証。印刷実行・実機・市場反応は未検証。
