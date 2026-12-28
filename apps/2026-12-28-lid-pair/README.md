# Lid Pair / 蓋の組合せ — MVP 1.0

焼成済みの円形差し込み蓋と器を寸法範囲から一対一で最大数割り当てる。対象は陶芸工房、修理担当、陶芸教室。`index.html` をブラウザで開く（外部依存なし）。

## 選定理由・差別化仮説（2026-12-28）
- 日本: 宇幸窯は在庫の蓋との擦り合わせに対応 https://www.ukou.jp/faq/kyusu/entry-235.html 。陶芸百貨店は内外パスを販売 https://www.tougei-dept.com/seikei3 。
- 海外: Clay Coyote は交換用蓋の適合確認を実施 https://www.claycoyote.com/broken-lid-how-to-measure-for-possible-remedy/ 。Lid Master は寸法転写 https://ceramic-supply-inc.myshopify.com/products/lid-master-calipers 。ClayFit は収縮率と成形寸法の計算 https://www.netflowers.co.jp/ios/clayfit/en-CA/index.html 。
- 既存の測定・収縮計算を置き換えず、複数の現物在庫の取り合いを解消する。需要の傍証であり、市場規模・支払意思・独自性の網羅検証ではない。
- 過去の会話の案とは対象が異なる。専用ブランチの apps 一覧取得失敗、既定ブランチの lid/pottery/ceramic/shrinkage 検索は0件。全作品との重複は未確認。

## 操作・仕様
各100件まで。1行 ID,形状グループ,最小径,最大径（mm、小数2桁）。器の受け内径−蓋の差し込み外径の区間を計算。同一グループのみ、指定許容域に全区間が収まる場合を確実域、交差する場合を可能域（確実域を含む）とする。増加路で二種類の最大二部マッチングを別々に算出。例は確実2組・可能3組。JSON出力の寸法整数単位は0.01 mm。複数最適解の品質順位付けはしない。入力範囲の妥当性、実物の形状・色・深さ・気密性・安全性は保証しない。公差の初期値は架空例。通信・追跡なし。

## テスト
`node test.cjs`: 530/530 合格（3×3二部グラフ512通りを独立全探索と照合、境界・不正入力・100件テスト18件）。Chromium: HTML直接挿入で例、割当切替、JSONダウンロード内容、入力変更、エラー、例復元、390px、HTML文字列安全表示、ページ例外・HTTP通信なしを確認。file:// 起動は実行環境の管理ポリシーにより拒否。他ブラウザ・実物・実業務は未検証。
