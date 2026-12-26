# Kiln Queue Lens — 共同窯の受付枠監査
2026-12-26 / MVP. index.html をブラウザで開く。登録・外部通信・外部ライブラリ不要。

## 対象・選定理由・差別化仮説
日本の陶芸教室・焼成代行・共同工房、海外の community pottery studios。国内の陶芸.comは1点から共同焼成を受け付ける。海外のThrow Clay、Kilnflo、WheelOwlは焼成予約・受付・管理を提供。KilnStack Load Plannerは物理配置の計画。これは実務課題の傍証であり、利用者数・売上・支払意思は未検証。
- https://www.tougei.com/potteryclass/shousei.html
- https://www.throwclay.com/
- https://kilnflo.com/
- https://wheelowl.com/en
- https://apps.apple.com/jp/app/kilnstack-load-planner/id6801983220
本作は承認済みの受付枠について、先着割当と最大件数を比較し、同じ最大件数を実現する全案における作品の参加資格（全案・一部・なし）を分類する。予約管理や物理配置の代替ではなく、受付担当者の再配分検討を補助する。競合の全機能・独占性は未確認。無料公開で受付見直しの時間短縮を検証する。

## 操作・制約
枠ID,容量（1–4枠、各1–12整数単位）、作品ID,単位,許可枠（|区切り、1–18件）を入力して計算。作品は分割不可。残容量ベクトルと作品番号を状態とする動的計画法で最大件数を計算し、最適遷移のみを再走査して全最適案の参加可否を判定する。例は先着5件、最大6件、全案3件・一部4件・なし1件。JSON出力・印刷可。再読込で入力消失。個人情報を入力しないこと。容量は抽象的受付単位であり、実際の窯内配置、材料適合、温度、安全性、受付の公平性や優先順位を保証しない。

## テスト・重複監査
node test.cjs: 独立全列挙250ケースとの最大件数・参加分類一致、6不正入力拒否、初期例、4枠18件境界合格。python test_browser.py: Chromium HTML直接挿入、サンプル・分類・JSON実保存・入力変更・不正入力・リセット・390px表示、JS例外/外部HTTP要求0件。file URLは管理ポリシーで拒否されたため未検証。実機Safari、印刷、現場効果、収益性は未検証。
既存780項目のディレクトリ名と関連README11件を確認。KilnCover/KilnBlocks/KilnBridgeは試験設計、KilnMatch/KilnReunite/KilnPairは蓋の割当、ClayPairは寸法設計、ShelfSlackは書架の移動、ChoirSlotsは練習計画、SortBatchは活字組版。本作は受付最大案間の参加分類を対象とする。全既存コードとの網羅照合は未実施。
