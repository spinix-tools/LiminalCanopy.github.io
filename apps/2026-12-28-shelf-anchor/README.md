# Shelf Anchor — 最少移動で書架整理

## 使い方
`index.html` をブラウザで開く。正しい配列・実際の配列を個体ID（1行1件、各最大2,000件）で入力し、計算。橙の本だけを手順順に抜き差しする。次の移動ボタンで模擬実行、JSONで結果を保存できる。重複・未知IDがある場合は計画を保留する。未読取は紛失と断定せず、読取済みの集合だけを最適化する。

## 対象・選定理由（2026-12-28）
小規模図書館、学校図書室、書店・資料室の配架整理担当。国内では年次点検と配列修正の実務が確認でき、海外でも棚読み・棚卸専用アプリが存在する。
- 国内：[三島市立図書館（2026-10-27）](https://tosyokan.city.mishima.shizuoka.jp/libguidecontents.html?51=&pid=1099)、[情報館](https://braintech.co.jp/products/jhk/)、[LibraMini](https://eegane.antbear-creates.jp/lp_package/libramini/stocktaking.html)
- 海外：[Super Shelf Inventory](https://github.com/USMAI-Library-Consortium/Super-Shelf-Inventory)、[OCLC Digby](https://help.oclc.org/Library_Management/WorldShare_Circulation/Digby/Digby_workflows/Read_shelf)、[Sierra](https://knowledge.ag-software.clarivate.com/sierra/SierraWebHelp/sadmin/sadmin_admin_corner_inventory_ctrl.html)

## 差別化仮説
既存の配列チェック・蔵書管理を置き換えず、所与の厳密な正順に対して抜き差しする本の数を最少化する。残す本の相対順序は正順と一致する必要があるため、最長増加部分列（LIS）の長さを L、読取数を N とすると下限は N-L。LIS以外を正順の右から順に挿入することで達成する。LIS計算は O(N log N)。同数の別解はあり得る。IDは個体別であること、1冊の抜き差しを1回と数えること、同一棚内の自由な挿入を仮定。移動距離・棚容量・欠落本の追加・請求記号の自動解釈は対象外。需要と支払意思は未測定。

## テスト
Node.js v22: 1〜7冊の全5,913順列を独立した部分列全探索と照合し、全手順の適用結果と移動IDの一意性を確認。固定5件を含む5,918件合格。Chromium（HTML直接挿入）: 初期例8冊/3移動、逐次模擬、JSONダウンロード、入力編集時の無効化、重複時の保留、未読取、HTML文字列の安全表示、390px幅、自己テスト、ページ例外・HTTP通信なしを確認。自己テストは画面ボタンで再実行可能。実地作業・他ブラウザは未検証。

## 重複・プライバシー
直近の字幕・3D造形・囲碁・回路・刺繍・発音・露光・録音素材案とは対象・機能が異なる。GitHub既定ブランチの shelf / library / longest increasing subsequence 検索は0件。専用ブランチの全一覧取得は失敗したため全過去案との重複は未排除。外部API、通信、アカウント、永続保存なし。秘密・個人情報は入力しないこと。
