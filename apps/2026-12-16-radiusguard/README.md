# RadiusGuard — CSS角丸の縮小防止
2026-12-16 / MVP / `index.html` をブラウザで開く。依存・登録・外部通信なし。

## 対象・市場・差別化仮説
フロントエンド開発者、UIデザイナー、デザインシステム担当者。国内では[MDN日本語](https://developer.mozilla.org/ja/docs/Web/CSS/Reference/Properties/border-radius)が楕円角丸を解説し、[Awenify日本語](https://tool.awenify.com/radius?lang=ja)は複数サイズの実効半径・縮小率を表示する。海外の[CSSGen](https://cssgen.dev/border-radius/)は角丸とコード生成、[Katlab](https://tools.katlab.dev/border-radius/)は楕円角丸の編集・出力を提供。調査日2026-12-16。市場規模・利用者数・支払意思は未検証。
差別化仮説：単なる縮小の可視化でなく、特定角を固定し、複数の実寸サイズで自動縮小が起きない最大共通保持率を逆算する。デザインシステムのトークン設計・レビューでの検索流入を想定。競合の全機能は未確認。

## 使い方・モデル
4角の横縦半径（整数px、両方0または両方正）、固定チェック、最大20件の幅,高さ（整数px）を入力。各サイズの元の保持率、固定だけで超過する辺、可変角の最大共通保持率、CSS実描画、CSS/JSON保存を提供。各辺で固定半径和Fと可変半径和Uに対して F+kU≤辺長、0≤k≤1。全条件の上限の最小を採用。出力は6桁で切り下げる。根拠：[W3C CSS Backgrounds §4.5](https://www.w3.org/TR/css-backgrounds-3/#corner-overlap)。固定角が単独で超過する場合は解なし。異なる角への独立配分、%、rem、corner-shape、スクロールバー、実際のDOM寸法の取得は対象外。指定外のサイズは保証しない。
サンプル：320×160、160×90、96×64で左上16px・右下24pxを固定。可変角100×60pxを66.666666×40pxへ変更（保持率66.67%）。

## テスト
`node test.cjs`：サンプル・7境界/異常チェック、1000生成ケースを独立した二分探索と照合、合格。`python test_browser.py`：Chromiumで描画、固定制約、異常入力、リセット、CSS/JSON実ダウンロード、390px横溢れなし、JS例外・外部HTTP要求なし。file://は環境側で拒否されたため同一HTMLを直接ロード。実ユーザー試験・全ブラウザ互換性・実画面のピクセル単位照合は未実施。ブラウザ試験はPlaywrightとChromiumを必要とする（アプリ本体は不要）。

## 重複確認
専用ブランチの既存711項目名、関連README（CornerClear、FitProof、ScaleTrace、ScaleWitness、FieldKit）を確認。刺繍ルート案・観測装備案・校正監査案は重複リスクで不採用。全ソースの意味的比較は未実施。
