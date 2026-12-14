# BraidResume / 組ひも再開診断
2026-12-14 / v1.0 / 単一HTML・外部依存なし

## 対象と選定理由
8本丸組みの愛好家、手芸教室。作業中断後、手順を数え忘れても、確実なチェックポイントと現在観察できる糸から再開候補を絞る。日本では[ハマナカ](https://hamanaka.jp/topics/kumihimo_disk)が組ひもディスクと8Zスパイラルの教材を提供。海外では[Kumihimo Bracelet Planner](https://play.google.com/store/apps/details?id=com.jayazone.kumihimo)が100+ DL、[Kumihimo bead designer](https://apps.apple.com/us/app/kumihimo-bead-designer/id1043691355)が米国で$19.99・11評価（調査時表示）。[KumiDesign](https://apps.apple.com/jp/app/kumidesign-kumihimo/id6824488332)も進捗保存・手順案内を提供。需要の存在を示唆するが市場規模や支払意思は未確認。

## 差別化仮説・操作
既存の柄設計・進捗記録に対し、記録を失った後の候補逆算と、最悪残存候補数を最小化する追加観察の提案に特化。index.htmlを開き、最後に確実だった8本、観察した8本（不明は?）、上の組、経過ラウンド範囲を入力。候補を比較しJSON保存できる。サンプルでは1・2ラウンドの2候補が残り、上の組Dを観察すると1候補。外部通信・登録・収集なし。

## モデルと限界
8本丸組み、2移動＋時計回り90度を1ラウンド、上・右・下・左の元の組A〜Dを追跡。0〜128ラウンドの完全列挙。組内は中心の周りを時計回り。実スリット番号、途中の単独移動、誤操作、逆回転、組ラベル不明、実物の張力・柄・作業検証は対象外。候補数は指定範囲に依存し履歴の証明ではない。既存673項目の名称と組紐関連コミット検索（5語とも0件）を確認、全ソース比較は未実施。

## テスト
`node test.cjs`：独立した配列操作との64,500比較、500履歴照合、固定3件、異常8件、全合格。
`python test_browser.py`：Chromium + Playwright。file:// は環境の管理ポリシーで拒否されたためHTMLをset_contentでロード。候補移動、追加観察、入力変更による無効化、矛盾・異常入力、JSON実ダウンロード、390px横溢れなし、JS例外・外部HTTP要求0件。実機・他ブラウザ未検証。
