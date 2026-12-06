# StitchSeam — 図案つなぎ目監査
2026-12-06 / v1.0

## 対象・選定理由
クロスステッチの図案販売者、制作者、分割図を使う愛好家。国内向けKG-ChartやDouniの図案分割出力は制作工程の存在を示す。海外Pattern KeeperはPDF図案の重複設定と取り込み確認を解説し、公式サイトでは9米ドルの買い切りを掲示。需要の手掛かりだが市場規模・支払意思の実測ではない。
- https://http.taktrack.net/kgchart/kgchart/features
- https://www.douni.one/jp/cross-stitch-pattern-maker
- https://patternkeeper.app/help/how-to-spot-overlap/
- https://patternkeeper.app/help/verifying-your-imported-chart/
- https://patternkeeper.app/
- https://github.com/Kate-nc/cross-stitch （重複競合を扱う関連実装）

## 差別化仮説・利用方法
index.htmlをブラウザで開く。左右の図案を同じ凡例で文字転記（A–Z、0–9、.は空白、?は不明）。最大80×80、上下ずれ±20行、最大3,280候補を探索。不一致率を最小化し、同率では既知照合数を最大化。上位50候補を選択・比較し、同点と完全一致候補の数を提示。矛盾を!、未確認・欠落を?として統合CSVと監査JSONを保存。JSONには原図案、全候補、選択、各マスの状態を保持する。未知と既知の重複は既知記号を表示しJSONに状態を残す（CSV単独ではその由来を保存しない）。競合の一部には既に重複・矛盾管理がある。本作は独立した小規模の位置候補比較・監査に特化する仮説。優位性は未検証。

## テスト結果
- `node test.cjs`: 600生成例の独立参照計算照合、固定例、10不正入力、最大3,280候補すべて合格。
- `python test_browser.py`: ChromiumでHTML直接読込、初期例、候補選択、JSON/CSVダウンロード内容、入力検証・リセット、390px幅、JS例外0、外部HTTP要求0を確認。file URLは環境の管理ポリシーで拒否されたため未検証。PlaywrightとChromiumが必要（アプリ自体は依存なし）。

## 制限
左右の重複を含む二図案のみ、同じ縮尺・向き・凡例を前提とする。PDF/画像認識、垂直方向のページ連結、複数ページ全体整合性、回転、凡例変換、正しい位置の保証は対象外。低い不一致率でも証拠数が小さければ誤一致し得る。実図案での作業負担・他ブラウザ・最大規模の描画・支払意思は未検証。登録・外部API・外部送信なし。

## 重複確認
会話中の先行作品および対象リポジトリのcross stitch、stitch overlap、StitchSeam、クロスステッチのコミット検索で直接の重複なし。apps一覧はディレクトリ取得非対応のため未確認。全コード比較ではない。
