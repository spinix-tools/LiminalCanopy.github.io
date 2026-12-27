# Bobbin Window — 下糸交換計画
2026-12-28 / MVP 1.0 / index.html をブラウザで開く。外部依存・登録・通信なし。

## 対象・選定理由・差別化仮説
刺繍ミシンを使う小規模工房、個人作家、教室。国内のブラザー・ジャノメは刺繍途中の下糸切れからの復旧を案内。海外のWilcom、Embrizo、EMDigitizerは下糸使用量の推定を提供する。中断回避の課題と関連サービスの存在は確認できたが、市場規模、検索量、支払意思は未検証。消費量の推定そのものではなく、固定工程順のまま予定済み停止を利用し、追加停止数を最小化、同数なら交換数を最小化する。標準・上限消費の二条件を比較し、残量の不足による交換位置の違いを提示する点が差別化仮説。競合全機能の調査は未実施。
- 日本: https://faq.brother.co.jp/app/answers/detail/a_id/2561/ ; https://www5.janome.co.jp/wce/trouble_shoot/1894/
- 海外: https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Basics/threads/threads-5.htm ; https://www.embrizo.com/tools/embroidery-thread-calculator ; https://emdigitizer.com/thread-consumption-calculator/

## 操作・モデル
現在の使用可能残量・新品容量と、名称,標準消費cm,上限消費cm,直前の停止条件(F=既存,N=追加可,X=禁止)を入力。開始前はF。整数cm、1〜200工程、各値最大100万。新品は同一容量で無制限、交換した使いかけは再利用しない。DPで連続工程を区切り、辞書式に(追加停止,交換)を最小化する。計画なしも表示。各区間の使用量・残量とJSON出力。サンプル: 標準0追加停止/2交換、上限0/3。実測に基づく容量・消費上限を利用者が入力する。機器の制御、交換の物理的安全性、実際の糸切れ防止、下糸長の推定、機種別仕様は対象外。上限は確率や保証ではない。

## テスト・重複確認
node test.cjs: 500乱数ケース×2条件の独立全列挙との照合、出力経路の整合、不正入力8件、200工程、初期例、計1010件合格。Chromium (Playwright set_content): 初期例、JSON実ダウンロード、入力変更時の旧結果無効化、成立不能、不正入力、リセット、390px横溢れなし、JS例外・外部HTTP要求なしを確認。実機・他ブラウザは未検証。専用ブランチの815項目名と関連README22件を確認。NeedleCacheは上糸の色別針割当、SpoolBatch/SpoolRelayは複数の在庫巻へのジョブ割当、StitchStop Auditは色順制約。本作は固定順の下糸消費と交換可能境界。全既存ソースの比較は未実施。配色代用案はFlossRoute/Thread Boundaryとの重複リスクから見送り。
