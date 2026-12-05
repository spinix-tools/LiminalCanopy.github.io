# BloomBuffer — 開花リレー設計 MVP
2026-12-05 / 日本語 / 単独HTML。index.htmlをブラウザで開く。外部依存・通信・登録なし。

## ターゲットと選定理由
家庭園芸、地域花壇、園芸店の植栽相談。季節ごとの花期の組合せは国内にも実務上の需要がある。既存の花壇に予算内で何を追加するかに絞った。
- 国内: [花壇レイアウトのコツ](https://www.jpinstructor.org/shikaku/engei/engei-column08/)、[亀井園芸 お花カレンダー](https://kameiengei.com/calender/)、[おにわ手帳](https://apps.apple.com/jp/app/id6770192177)
- 海外: [gardenUP](https://www.gardenup.com/tools/bloom-calendar) は花期の空白を表示、[AgroForest Designer](https://agroforestdesigner.com/bloom-planner/) は追加できる対象月で候補を並べる、[ToolsElite](https://toolselite.com/pollinator-garden-planner/) は季節・予算を扱う。
差別化仮説: 通常花期と短めに想定した花期を別々に入力し、既存植栽を固定して予算内の候補集合を厳密比較する。競合の全機能・実需・収益性は未検証。

## 使い方・計算
月範囲（年越し対応）、目標品種数、追加予算、既存と候補のTSVを入力。短め花期は通常花期の部分集合。不明は「-」。架空サンプルあり。候補15品種まで、既存20品種まで。予算内の全部分集合を比較し、短め花期の達成月を最大化、次いで短め花期の不足品種・月、通常花期の不足品種・月、費用、追加品種数を順に最小化。同点は探索順。月別の比較表と残る不足月、JSON保存を提供。
短め花期は利用者の想定であり確率・保証ではない。株数、面積、気候、土壌、開花の実測や受粉効果は扱わない。個人情報の入力不要。

## テスト
- `node test.cjs`: 独立全列挙との300件照合、固定6件、候補15件（32768通り）合格。
- `python test_browser.py`: Playwright + システムChromium。HTML直接読込、JSONダウンロード、入力変更時の無効化、異常入力、リセット、390px表示、HTTP要求・JS例外0件。file URLは環境管理制限で拒否されたため set_content で検証。他ブラウザ・実際の栽培は未検証。
- 初期例: 1400円、候補G・H、短め花期の達成月0→4/9、不足品種・月13→6。
- 重複調査: 先行会話およびGitHubコミット検索 bloom / flower / 開花 / garden / BloomBuffer で直接重複なし。全ソース未照合。
