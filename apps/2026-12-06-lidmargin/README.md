# LidMargin — 陶芸の蓋・寸法余裕 (2026-12-06)

`index.html` をブラウザで開く。インストール・アカウント・外部API不要。入力変更で即時再計算、推奨径の適用、JSON出力が可能。

## 対象・選定理由・差別化仮説
蓋物・急須・交換蓋を作る陶芸家、教室、小規模工房。国内の[陶芸手帖](https://www.tougeitecho.jp/)は制作記録、[計算ツールズ](https://ta5k.com/tools/industry/ceramic-firing-shrink)は収縮計算を提供。海外の[MakerRatio](https://makerratio.com/pottery/clay-shrinkage-calculator/)は蓋合わせ計算、[Claybook](https://claybook.studio/guides/clay-shrinkage-calculator.html)は寸法換算、[Clayprint](https://clayprint.org/guides/lid-for-a-bisqued-or-fired-pot/)は交換蓋の寸法問題を解説。2026-12-06調査。点推定ではなく、器と蓋の別々の寸法・収縮率範囲を用いた全組合せ／一部／不成立判定と、全組合せを満たす成形径の逆算に特化。需要量・支払意思・競合の完全な機能比較は未検証。会話内既存案とGitHubのpottery、陶芸、lidfit、ceramic、shrinkageコミット検索では直接重複なし。全ソース比較は未実施。

## 計算モデル
最終径区間は [(現在径−誤差)(1−最大収縮率), (現在径＋誤差)(1−最小収縮率)]（収縮率は小数）。器の区間B、蓋の区間Lから直径差 [Bmin−Lmax,Bmax−Lmin] を得る。許容差 [c0,c1] と包含・交差を比較。蓋の収縮後残存率 u〜v、成形誤差 e のとき、全組合せ対応径は [(Bmax−c1)/u+e,(Bmin−c0)/v−e]、一部対応径は [(Bmin−c1)/v−e,(Bmax−c0)/u+e]。入力領域 e+0.000001〜10000 mm に切り詰め、空区間はなし。推奨値は全組合せ対応区間の中央。表示は小数4桁丸め、内部値で計算（判定許容1e−9 mm）。仮想初期例の直径差は1.453〜2.947 mm、許容差1〜3 mm。

独立した連続区間を仮定する保守的モデル。確率・歩留まりではない。直径以外の形状、釉薬、反り、収縮相関、焼成条件、実物の適合は保証しない。初期値は材料推奨値ではない。計測段階に合わせた収縮率を入力し、試作・実測で検証する。データ外部送信なし。

## テスト
- `node test.cjs`: 固定6検査、乱数1000例の16端点組合せとの照合、10000件の径区間所属判定、全対応区間の端点・中央を確認。合格。
- `python test_browser.py`: PlaywrightとシステムChromium（/usr/bin/chromium）。HTML直接読込、3例切替、入力編集、推奨径適用、JSONダウンロード、不正入力・復帰、390px表示。合格。JS例外・外部HTTP要求0件。
- 実物試作、他ブラウザ、file URL起動は未検証。追加有料サービスなし。
