# GermInterval / 発芽観察の比較
2026-12-11 · v1.0 · `index.html` をブラウザで開く。登録・サーバー・外部ライブラリ不要。

**対象・選定理由**：育苗担当、園芸・農業教育、家庭菜園。国内の発芽特性調査では発芽率と平均発芽日数を別々に記録する。海外にも発芽指標の計算ツールがあるため、観察間隔が異なる記録を比較する問題に絞った。市場規模・支払意思は未確認。

**差別化仮説**：GerminaR、Seed Vigor、Codanics Germination Index Calculatorは発芽指標の計算・記録を提供。本作は観察間の発芽時点を補間せず、期限時点の可能範囲と全播種粒基準の目標到達日範囲を明示し、順位が保証できる場合だけ判定する。競合機能の全数確認・新規性の保証はしていない。

**実装**：2群（各最大10000粒・60観察日）。累積値は非減少、日0は0。未観察日の下限は直前観察値、上限は次観察値（なければ播種粒数）。異なる分母でも整数の交差積で厳密比較。目標粒数は ceil(N×目標%/100)。未到達の場合は観察終了翌日以降または永久未到達。グラフは整数日の上下限を結ぶ表示。CSV保存・入力変更時の結果無効化あり。信頼区間・有意差・予測・認証試験ではなく、観察記録と単調性に基づく記述。発芽定義の一致、重複計上なしを仮定。

**例**：20粒ずつ、両群6日で16粒。4日ではA=13粒（65%）、B=2〜15粒（10〜75%）なので順位未確定。50%到達はA=3日、B=3〜5日。

**テスト**：`node test.cjs`：3粒・4日・全観察日部分集合と全単調経路の列挙による4725照合、異常入力8、順位・境界6合格。`python test_browser.py`：Chromiumで初期表示、編集、再比較、CSVダウンロード内容、不正入力、リセット、390px幅、JS例外・外部HTTP要求0件を確認。file URL起動・実栽培・他ブラウザは未検証。入力は外部送信しない。

**重複確認**：専用ブランチappsの602項目名とSproutReserve、SeedMargin、SeedReserveのREADMEを照合。既存3作は播種量・在庫・発芽可能数を対象とする。全ソースの比較は未実施。

**調査資料**（2026-12-11確認）
- 北海道立総合研究機構、種子の発芽特性調査：https://www.hro.or.jp/agricultural/center/result/kenkyuseika/gaiyosho/S44gaiyo/1968038.htm
- 日本緑化工学会誌、発芽試験とその後の出芽（2026-08-31公開、抄録）：https://www.jstage.jst.go.jp/article/jjsrt/52/1/52_119/_article/-char/ja
- GerminaR：https://cran.r-project.org/web/packages/GerminaR/vignettes/introduction.html
- Seed Vigor：https://apps.apple.com/jp/app/seed-vigor/id6834466090
- Codanics：https://codanics.com/tools/germination-index-calculator/
