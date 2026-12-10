# TapClear / タップ領域の改版比較 v1.0
2026-12-11。単体HTML、登録・外部API不要。index.htmlをブラウザで開く。

## 対象・選定理由・差別化仮説
Web制作会社、UIデザイナー、アクセシビリティQA。国内ではデジタル庁がWCAG 2.2の2.5.8を含む目標を公表し、WAICが日本語解説を提供。海外では英国教育省のブックマークレットとChrome拡張（2026-08-23更新、調査時304ユーザー）が実ページを検査する。需要の傍証であり市場規模・支払意思は未測定。
- 国内: https://www.digital.go.jp/accessibility-statement
- 国内: https://waic.jp/translations/WCAG22/Understanding/target-size-minimum
- 海外仕様: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum
- 海外競合: https://accessibility.education.gov.uk/tools-testing/tools/target-size
- 海外競合: https://chromewebstore.google.com/detail/wcag-sc-258-target-size-c/ijnpgefmkmngpgghhmeagfkklbhbifpk
差別化は実ページの単発検査ではなく、実装前の矩形データと改版前後をIDで照合し、悪化・改善・追加・削除と干渉相手を明示すること。既存サービスの全機能・独占性は未確認。2026-12-11に専用ブランチ589項目の名称と関連4 READMEを照合。TactileGapは触図、BreakpointWitnessは表示幅、Mojigako/WrapRadarは文字表示を扱う。全ソースの網羅比較は未実施。

## 操作・制約
各版にID,x,y,width,heightを1行ずつ入力（CSS px、最大300件、0.01px刻み、IDは英数字・_・-・.）。比較、図、絞り込み、JSON保存。24px未満の辺がある矩形を小さい領域とし、中心の半径12px円と他矩形・他の小さい領域の円の内部重複を整数演算で判定。境界接触だけは許容。JSON座標は0.01 CSS px単位。サンプルは間隔不足0→2件、悪化2件。軸平行の完全な矩形の実際のクリック領域に限定。非矩形、遮蔽、重なった大領域、その他の例外、実ページの抽出、画面外の領域、WCAG全体の適合判定は対象外。判定同一は位置や干渉相手の同一を意味しない。個人情報を入力しないこと。外部通信・データ収集なし（参照リンクを自分で開く場合を除く）。

## テスト（実行済み）
`node test.cjs`: 固定8、異常9、独立幾何計算2000、300件上限に合格。`python test_browser.py`: ChromiumでHTML直接読込、初期値・フィルタ・JSONダウンロード・不正入力・旧結果無効化・初期化・390px幅に合格。JS例外・外部HTTP要求0件。file URLは環境の管理制限で未検証、他ブラウザ・実サイト・実ユーザー・支払意思も未検証。
