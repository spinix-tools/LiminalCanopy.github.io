# RoleDraw / 初手の役割競合 v1.0
2026-12-12。index.htmlをブラウザで開く。登録・外部ライブラリ・通信・入力の永続保存なし。架空のカード群で動作する。

## 対象・市場・差別化仮説
TCG愛好家、デッキ構築者、同人カードゲーム設計者。国内ではポケモンカード公式が初手と再抽選を説明し、Pocket Dev Tools・ポケカタイムズ等が初手・コンボ確率を提供。海外のCambridge TCG、Limitlessも初手計算を提供。需要の傍証であり、本機能の利用者数・支払意思は未検証。
- https://www.pokemon-card.com/howtoplay/
- https://dev-tool.dev/ja/tools/card-draw-probability/
- https://pokecatimes.jp/probability-calculator/
- https://cambridgetcg.com/play/odds
- https://www.limitlesstcg.com/tools
差別化仮説: 重複しないカード群でのコンボ計算に対し、A/B兼用の1枚を両方に使えない場合の成立確率・二重計上との差・具体的な反例・その他1枚の交換案を表示する。競合の全機能・独占性は未確認。専用ブランチ624項目名、関連README7件、mulligan/初手/RoleDraw/hypergeometricのコミット検索（各0件）を確認。DeckNest・DeckBayは収納、QuestReserveはダイス再ロールで異なる。全ソース比較は未実施。

## 操作・モデル
A専用/B専用/兼用/その他の4群を入力（合計1〜120枚）、初手1〜20枚、各役割必要1〜20枚。均等非復元抽出。手札群数x,y,z,wに対し、単純判定はx+z>=aかつy+z>=b、別カード成立にはさらにx+y+z>=a+bが必要十分。組合せ数はBigIntで正確に集計し、確率表示は丸める。任意の採用条件はA対応カード1枚以上の手札に条件付ける（全戻し再抽選）。実ゲームの完全なマリガン規則ではない。その他カード1枚を各群へ交換する3案を比較・適用、JSON保存可能。実カード効果、連鎖、コスト、カードの複数役割同時使用、相手の行動、勝率は対象外。実在する交換候補の保証なし。賭博用途ではなくデッキ設計・教育用。

## テスト結果
node test.cjs: 小規模デッキの物理カード全列挙・独立役割割当864条件、異常入力6件、初期例、120枚境界に合格。python test_browser.py: Chromium/PlaywrightのHTML直接読込で初期表示、手札例、交換適用、JSON実ダウンロード、旧結果無効化、不正入力、リセット、条件付け、390px幅を確認。JS例外・外部HTTP要求0件。他ブラウザ、file URL起動、実デッキ、利用需要は未検証。
初期例（60枚・初手7枚・A/B各1枚）：単純71.793%、別カード57.171%、差14.622pt。その他1枚を兼用に交換すると61.568%。
