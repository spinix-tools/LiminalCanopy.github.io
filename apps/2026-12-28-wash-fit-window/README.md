# Wash Fit Window — 水通し後の共通寸法
2026-12-28 / MVP。index.htmlをブラウザで開く。追加ライブラリ・登録・外部通信なし。

**対象・選定理由**：ソーイング教室、小規模縫製工房、定寸の布小物制作者。国内のSail & Threadは縦横別・条件別の縮みを公開し、暮らしのソーイングSOは反復洗濯の測定値を掲載。海外のSwativra、Apparel Search、Let's Make It!は試験片からの収縮・寸法計算を提供。需要の傍証であり、市場規模・支払意思は未検証。

**差別化仮説**：単一試験片による寸法補正ではなく、複数試験片の測定結果を全て満たす整数mm裁断寸法の共通範囲を逆算し、上下限を制約する試験片と現在案の適否を表示。競合の全機能や世界初は未確認。

**操作**：同じ条件で測った試験片（最大100件、幅・長さ各前後の整数mm）、洗濯後の許容寸法、現在の裁断案を入力。各軸の比例係数b/aから ceil(下限*a/b)〜floor(上限*a/b) を計算し全試験片の共通部分を1〜10000mmに制限。成立時は現在案に最も近い共通寸法、非成立時は必要下限と許容上限を表示。試験片別判定とJSON出力。架空例は幅308〜311mm、長さ421mm、現在案300×420mmは範囲外。縫い代・縫製・非線形変形・測定誤差・将来の収縮は未モデル化。現物保証ではない。個人情報を入力しない。

**検証**：node test.cjs：独立整数全走査500例、固定1、不正5、最大規模1、計507件合格。Chromium/Playwright（HTML直接挿入、file URL起動は未検証）：初期例、JSONダウンロード照合、入力変更・不能・不正・リセット、390px表示、JS例外・HTTP要求0件。実物、他ブラウザ、収益性は未検証。

**重複**：専用ブランチ823項目名と関連README14件を確認。刺繍糸代用案はFlossRoute等との重複により棄却。WashPartitionは洗濯便配分、GrainAllowanceは木材の可動固定位置。本作は試験片ごとの寸法制約の共通部分。全コード比較は未実施。

**調査（2026-12-28）**
- https://sailandthread.com/pages/%E6%B0%B4%E9%80%9A%E3%81%97
- https://sewing-so.com/pages/%E6%B0%B4%E9%80%9A%E3%81%97%E5%AE%9F%E9%A8%93%E3%83%87%E3%83%BC%E3%82%BF
- https://nodvera.io/en/swativra/
- https://www.apparelsearch.com/tools/fabric-shrinkage-calculator.html
- https://letsmakeit.us/pages/fabric-shrinkage-calculator
