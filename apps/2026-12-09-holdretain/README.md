# HoldRetain / 課題を残す部分更新計画
2026-12-09 · MVP. `index.html` をブラウザで開く。登録・外部依存・API・通信・自動保存なし。架空サンプル入り。

## 対象・選定理由・差別化仮説
共有ホールドを使うスプレーウォールの管理者、ホームウォール利用者、課題作成者。日本ではHoldSpot・Pintoが課題画像作成、High Climbが課題管理を提供。海外のStōktは部分更新にも対応、Griptoniteは撤去・新設計画を提供する。CBJの2025年投票ではStōktが54.87%（同媒体の回答者内の比率、市場シェアではない）。部分更新を行う既存利用者への補完ツールを想定し、更新するホールド数を決めたときに失われる課題の優先度合計を最小化する。競合に同等機能が存在しないこと、需要量・支払意思は未検証。
- https://apps.apple.com/jp/app/holdspot/id6841276686
- https://apps.apple.com/jp/app/pinto-%E3%83%9C%E3%83%AB%E3%83%80%E3%83%AA%E3%83%B3%E3%82%B0%E3%81%AE%E8%AA%B2%E9%A1%8C%E4%BD%9C%E6%88%90/id6838287161
- https://www.getstokt.com/features
- https://griptonite.io/gyms/route-manager/
- https://climbingbusinessjournal.com/favorite-spraywall-apps-of-routesetters/

既存560項目名・climbing/spraywall/ボルダリング/HoldRetainのコミット検索（0件）を確認。再ロール案はQuestReserveと重複するため棄却。全ソースの網羅比較は未実施。

## 操作・モデル
更新候補（1〜18個）、課題（最大100件、優先度1〜100と必須ホールド）、更新数、任意の手動案を入力。候補外は固定。必須ホールドが一つでも交換されれば課題は影響ありとし、同じ課題を重複計上しない。残存優先度最大、次に残存数最大、同点はビットマスク順。部分集合ゼータ変換で全262,144以下の集合の残存値を厳密計算し、全交換数の最適値と実現案、手動案との差、JSON出力を提供。サンプルでは3個交換、手動損失29→最適15、残存3→5課題。登攀可否、ホールドの安全性・配置・難度、新規課題価値、選択された案の施工は対象外。ID入力は匿名の架空・物品IDを想定。

## テスト
`node test.cjs`：300生成ケース・1,894交換数別最適値を独立全列挙と照合、手動案・境界・不正入力7件・最大18候補100課題に合格。`python test_browser.py`：Chromiumで実HTMLのset_content、JSON実ダウンロード、入力変更時無効化、0交換、不正入力、初期化、390px幅、JS例外・HTTP要求0件を確認。実壁・他ブラウザ・印刷・file URL起動は未検証。テストのみNode.js、Python Playwright、Chromiumが必要。
