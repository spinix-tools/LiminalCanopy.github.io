# FloatPatch — 織り組織の浮き糸監査
2026-12-04 / MVP

## 対象・選定理由
手織り作家、組織図制作者、教室・テキスタイル学生。試し織り前に、完全組織の境界をまたぐ浮き糸を確認する。日本では『手織りの組織図事典』（https://ndlsearch.ndl.go.jp/books/R100000002-I030329985 ）や日本語版 Weave Designer（https://play.google.com/store/apps/details?hl=ja&id=net.katayaki.app.weavedesigner 、Google Play表示1万+ DL）があり、海外では Handweaving.net（https://www.handweaving.net/ 、77,000超の図案を掲載）が存在する。いずれも本機能固有の需要・市場規模を直接示すものではない。

## 競合と差別化仮説
- Bower https://asunder.co/ja/app/bower ：総合設計・直接編集・織機設定への分解。
- WeaveDraft https://weavedraft.app/ ：組織図と浮き長検査。
- R weaveDraft https://cloud.r-project.org/web/packages/weaveDraft/readme/README.html ：浮き長解析、文書上は端の循環なし。
- FloatPatch：単一図案と周期反復を並べ、経・緯の表裏の浮きを検査。保護マスを除外した全単一反転から改善候補を順位付けし、適用・取消・JSON出力。総合設計とは別の品質監査用途。競合の同等機能がないことや販売可能性は未確認。

## 使い方・前提
index.html をブラウザで開く。2〜32行・2〜32列の0/1を入力（1=経表、0=緯表）。上限は経・緯別に設定。橙枠は超過、破線は保護。反復では一様な行・列を無限長と分類。有限区間の超過長合計は各区間の長さ−上限の和。候補は（無限区間数、有限超過長合計、超過区間数）の辞書式最小化。1反転ごとの比較であり、大域最適化ではない。JSONの座標は issues が1始まり、候補・保護IDが0始まり。入力テキストの直接編集で保護・取消履歴をリセットする。WIF・綜絖への分解・実機適合・布の物性は対象外。外部通信、API、登録、永続保存なし。

## テスト結果
- `node test.cjs`：長さ2〜9の全二値列×有限/周期 2,040件、3×3全512図案×有限/周期の監査・保護付き候補ランキング1,024件を独立参照計算と照合。5不正入力と初期例も合格。
- `python test_browser.py`：ChromiumでHTMLをset_contentし、初期例（有限0・反復6区間）、候補適用/取消、保護、JSONダウンロード、入力エラー、モード切替、390px幅、32×32処理、JSエラー・HTTP要求0件を確認。file URLは環境管理制限で拒否。その他ブラウザ・実物・実ユーザー・最大入力全パターン性能は未検証。
- 重複確認：会話内作品と照合、GitHubコミット検索 weaving / weave draft / float length / FloatPatch / 織物 は該当なし。apps全一覧は取得できず、網羅性は未確認。
