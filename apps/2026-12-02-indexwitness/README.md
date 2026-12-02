# IndexWitness / 索引経路監査 v1.0
2026-12-02 | 静的HTML・依存なし・登録不要。index.html をブラウザで開く。

## 対象・選定理由
書籍・技術マニュアルの編集者、索引者、個人出版者。改訂で見出し語を変更すると、直接の参照切れだけでなく、その上流の別名からも目的ページへ到達できなくなる。国内向けInDesignの索引機能、海外の専門ツールは実務ニーズの傍証。市場規模・購買意向は未調査。
- 日本語: Adobe InDesign 索引管理 https://helpx.adobe.com/jp/indesign/desktop/indexes-and-references/create-an-index/manage-and-edit-index-entries.html
- 海外: Wiley の索引作成指針 https://authorservices-ppd.wiley.com/author-resources/book-authors/prepare-your-manuscript/indexing.html
- 競合: DexartTools（参照先照合・相互参照） https://dexarttools.com/tool/index-see-also-planner
- 競合: Publication Intelligence（参照切れ・循環・連鎖の検査） https://publicationintelligence.com/

## 差別化仮説
単一索引の検査ではなく改訂前後を同じ用語で比較し、必須の「見よ」経路・到達ページ集合の変化と上流の到達不能化を表示する。短縮候補も表示するが自動修正しない。競合の全機能は未検証。既存382アプリのディレクトリ名と関連13作品のREADME冒頭を照合。FolioRelayはページ番号移植、本作は索引参照グラフの差分監査。字幕タイミング案は既存CueBudget/CueSlackとの重複により不採用。全ソースの網羅照合は未実施。

## 操作・制約
各版のTSVを貼付（用語、ページ、見よ、も見よ）。ページは正整数または範囲、見よは単一の参照先、も見よは | 区切り。1版500項目、1項目2000ページ、30万文字まで。ページと見よの併記は拒否。完全一致（前後空白除去）の用語名で経路を追跡し、循環・欠落・ページなし・到達を識別。も見よは各項目の直接指定のみ別判定し、連鎖させない。改訂前後でページ座標が同じと仮定。ページ内容の一致、索引語の適切性、複数階層、ローマ数字、複数の見よ、実運用・大規模処理性能は未検証。入力は送信・永続保存しない。JSONは利用者が手動保存する。

## 検証結果
- node test.cjs: 300ランダムグラフ / 3,194始点を独立の有限ステップ参照計算と照合、固定例、8不正入力、500項目上限に合格。
- python test_browser.py: Chromium実HTML、フィルタ・検索・JSONダウンロード、入力変更時の旧結果無効化、前後交換、HTML非実行、390px幅、外部HTTP要求0・JS例外0に合格。file URLは管理制限で未確認、set_contentで検証。
- 初期例は架空。変化6項目、到達不能化2項目、新版の問題3項目。
