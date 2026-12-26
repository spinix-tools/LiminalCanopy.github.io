# Warp Witness — 整経の色順照合 / MVP 2026-12-26

## 対象・選定理由
手織り愛好家、織物教室、テキスタイル学生。国内の晴織物倶楽部は整経時に色順・本数を確認する工程を解説。日本語圏のBowerやBraidwork、海外のWeavePoint、Project Fibreには織り図・色順設計や整経支援がある。需要の定性的な兆候であり、利用者数・支払意思・売上は未検証。
- https://www.applepie.gr.jp/haru/ori-seikei.html
- https://asunder.co/ja/app/bower/faq
- https://apps.apple.com/jp/app/braidwork/id6839985331
- https://www.weavepoint.com/feature.html
- https://weave.projectfibre.com/

## 差別化仮説・操作
設計や進捗記録でなく、計画色順と実測色順の照合に特化。最少修正経路をすべて考慮し、各位置の可能な状態を表示する。競合の全機能や独占性は未確認。index.htmlを開きA–Fの色順（実測は?も可）を各1〜240本入力。欠落・余分・置換を1点、不明色の対応を0点とする。前後方向の動的計画法で全最少経路数（BigInt）と各位置の状態集合を求め、一例を復元する。JSON保存・印刷。サンプルは最少1点、2経路、計画2・3番のBの欠落が候補。実測の?は色の一致確認ではない。経路数は確率でなく、同じ物理履歴が複数経路に対応し得る。候補状態は独立に選べない。

## テスト・境界
node test.cjs: 独立全列挙300ケース、固定・入力・最大240本の9検査合格。python test_browser.py: ChromiumでHTML直接読込、サンプル、候補表示、変更時無効化、JSON実保存、不正入力、リセット、390px幅、JS例外・HTTP要求0件を確認。実織り、実機印刷、file URL直接起動、他ブラウザ、支払意思は未検証。順序保持モデルであり、入れ替え・長さ・張力・綜絖・実際の原因特定は対象外。外部依存・通信・登録・追加課金・個人情報収集なし。
重複監査：専用ブランチ783項目名と関連README15件。WarpPhaseは設計位相、WeaveSeamは反復浮き、StitchStop Auditは色替え順序最適化。本作は計画対実測の最少編集照合。全コード比較は未実施。
