# HandWeave — 初手の役割分担 / Opening-hand role allocation

2026-12-01 MVP。`index.html` をブラウザで開くだけ。登録・通信・外部ライブラリ不要。

## 対象と選定理由
TCGプレイヤー・カードゲーム設計者。国内には [Opener Rate](https://miyauchidp.dev/products/opener-rate/)（複数初動条件・厳密計算）と [PokeDeckLab](https://poke-deck-lab.com/)（初動シミュレーション）、海外には [ABC Tools](https://abc.tools/games/deck-odds/)（多群確率・マリガン）や [Multi-Card Hypergeometric Calculator](https://rttyy.github.io/free-tools/multivariate-card-game-opening-hand-simulator/)（感度分析）がある。競合の存在を需要の定性的な兆候とした。利用者数・収益性は未検証。

差別化仮説：兼用札は役割AにもBにも使えるが同時に両方へ使えない場合がある。役割別の枚数チェックと、異なる物理カードへの割当を比較し、二重計上の具体例と上限付き1枚交換ランキングを提示する。競合の全機能を試したわけではなく、独占性は未確認。既存345ディレクトリ名と deck / mulligan / 初手 / デッキ のコミット検索を確認（検索結果0件）。全既存READMEの照合は未実施。

## 機能とモデル
6群・合計100枚・初手10枚・必要役割A〜Dを最大4枠。AABは異なる3枚を要求。群は互いに素で、同一群のカードは等価。群ごとの組合せ数をBigIntで厳密集計し、バックトラックで割当可能性を判定。全1枚交換を順位付けし適用・再計算・JSON保存・印刷。実際のカード効果・合法性・マリガン・勝率は対象外。1枚交換ランキングは全デッキ構成の大域最適化ではない。

## 検証
`node test.cjs`：物理カードの部分集合列挙との240件比較、交換2,880件比較、固定・入力・最大規模（100枚/10枚/6群/30交換）合格。サンプル：厳密41.282%、役割別53.728%（12.447ポイント過大）、その他→兼用札で47.289%（+6.008ポイント）。
`python test_browser.py`（既存Playwright・Chromium）：同一HTMLをインライン読込（環境がfile URLを遮断）、計算、交換、JSON保存、変更による無効化、不正入力、HTML非実行、390px幅、JS例外・外部HTTP要求0件。PC・スマホ画像はローカルZIPに同梱。実カードによるプレイテスト未実施。
