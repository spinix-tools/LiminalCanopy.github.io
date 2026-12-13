# SieveBounds — ふるい比較ラボ
2026-12-13 / MVP / オフライン・登録不要

## 対象・選定理由
コーヒー愛好家、焙煎店、バリスタ、グラインダー比較の実験者。日本のCoffee SAKURAはKRUVEと画像計測DiFluidの比較を公開。日本語対応のGrindScope、DOSEも存在する。海外ではKRUVEの交換式ふるい、Coffee Grind（Google Play掲載1K+ downloads）、一般的なふるい分析ツールが存在する。需要の兆候であって、市場規模や支払意思の確認ではない。

## 差別化仮説
写真による粒径推定や一般的な累積通過率計算ではなく、異なる目開きで測定した質量を、任意の共通粒度帯に対して比較する。区間内分布を仮定せず、未回収質量も含めて可能な割合の下限・上限と差を計算。順位が確定しない場合を明示する。競合の全機能・独自性は未確認。
- 国内: https://blog.coffeesakura.co.jp/8362 ; https://www.coffeegrind.app/ja/
- 海外: https://www.kruveinc.com/pages/kruve-sifter ; https://play.google.com/store/apps/details?id=com.rwurzer.burrista ; https://www.sobolsoft.com/sievegradingcurves/

## 使用方法・モデル
index.htmlをブラウザで開く。各試料の元質量、昇順のふるい目（1〜8個）、細かい区間から順に回収質量（ふるい数+1個）、比較帯の下限と上限を入力。例では300〜800 µm未満のA=70〜71%、B=50〜91%、A−B=−21〜21ポイント。緑は確実、斜線は追加で入り得る割合。JSON保存可能。
整数µmと0.01g単位。理想的な分類区間[a,b)を仮定し、完全包含なら下限・上限に加算、一部重複なら上限のみに加算。未回収質量は上限のみに加算する。独立した試料の差の端点は交差積で比較し、表示は0.1%単位で外向き丸め。境界の追加測定候補は不足する目開きであり、再測定の精度・再現性を保証しない。

## テスト（実行済み）
`node test.cjs`：独立した離散質量配置の列挙1,680件、差の全列挙3,025件、不正入力10件、固定例と丸め試験が合格。
`python test_browser.py`：Playwrightと/usr/bin/chromiumを使用。初期表示、順位確定、JSONダウンロード、エラー時の旧結果非表示、初期化、390px幅の横溢れなし、JS例外0・HTTP要求0を確認。

## 限界・重複確認
実ふるいの精度、粒子形状、凝集、秤の誤差、コーヒーの味、他ブラウザ、市場規模・支払意思は未検証。全既存作品との照合はapps一覧取得エラーにより未完了。sieve/Kruve/particle size/grind distributionのコミット検索は各0件。過去の会話内作品とは別機能。外部API・有料サービス・個人情報収集・自動保存なし。
