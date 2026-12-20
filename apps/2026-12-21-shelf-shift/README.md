# ShelfShift v1.0 — 配架の最少移動計画
2026-12-21 / 追加依存なし。index.html をブラウザで開く。入力は一意の資料IDを1行ずつ（目標・観測とも最大1,000件）。サンプルから開始し、移動計画を作成、次の移動で手順確認、JSON保存。

## ターゲット・選定理由
小規模図書館、学校図書室、古書店の配架担当者。三島市立図書館は請求記号順の並べ直しと誤配架照合を実施。国内の情報館・ナカバヤシ、海外のOCLC Digby・Shelvanizeなどに関連機能がある。これは課題と競合の存在の根拠であり、有料需要や市場規模の証明ではない。
- https://tosyokan.city.mishima.shizuoka.jp/libguidecontents.html?3=&pid=1099
- https://braintech.co.jp/products/jhk/
- https://nakabayashi-library.site/n-class/smart-zouten.html
- https://help.oclc.org/Library_Management/WorldShare_Circulation/Digby/Digby_workflows/Read_shelf
- https://play.google.com/store/apps/details?id=com.laughterconsulting.shelvanize

## 差別化仮説
目標順の自動生成や全蔵書管理ではなく、既存の目標順と棚の観測順から、共通IDの最少単冊移動手順を求める。最長増加部分列（LIS）を残せば残りを各1回動かせる。動かさない資料の相対順は変わらないので、これより少ない移動は不可能。未観測・目標外IDは別表示。事前に目標外を確認・除外した共通資料だけが対象。実在庫の紛失を断定しない。先行10作（会話内）と目的は異なるが、専用ブランチ全件の一覧取得に失敗したため完全重複確認は未実施。

## テスト
`node test.cjs`：504件の独立部分集合全列挙との比較（移動数・最終順・例外）、6検証/上限ケース合格。`python test_browser.py`：システムChromiumへのHTML挿入で操作、JSON取得、重複拒否、入力変更時の無効化、390px幅、JS例外とHTTP(S)リクエスト0件を確認。file:// は管理ポリシーにより拒否。実棚、他ブラウザ、実印刷、需要・収益性は未検証。

## 制約
単冊の取り出し・任意位置への差し込みを1回と数える。目標順は利用者が用意する。棚容量、重量、複数冊一括移動、バーコード読取、図書分類の自動判定は非対応。最適解の一つを表示。通信・外部API・登録・個人情報収集なし。データは画面内のみで、必要に応じJSONを保存する。
