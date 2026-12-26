# Display Gap Lab — 図書展示の貸出耐性監査
2026-12-26 / MVP。index.html をブラウザで開く。登録・外部通信・ライブラリ不要。匿名資料IDのみを推奨。

## 対象・選定理由・差別化仮説
学校図書室、公共図書館、小規模資料室の展示担当者。国内の天塩町図書室では所蔵本を使うテーマ展示を実施し、ChangeMagic は企画棚管理を提供。海外の Surpass は貸出後の展示資料の所在管理を解説、Pusthakam は展示前の補充本準備を提案、LibraryThing はオンライン展示を提供する。貸出で展示テーマが欠ける問題に特化し、全1冊・2冊貸出シナリオと予備本の組合せを比較する独立ツールを選定。市場規模・支払意思・競合の全機能は未確認。無料公開で展示準備の時短を検証する仮説。
- https://teshio-library.jp/opac/information/topics.aspx
- https://www.kplex.co.jp/products/changemagic/ChangeMagic4.html
- https://surpasssoftware.com/your-ils-and-library-displays/
- https://pusthakam.melvinvarghese.in/blog/library-readers-advisory-display/
- https://www.librarything.com/forlibraries

## 操作・仕様
テーマ,最低冊数／展示中ID,タグ／予備ID,タグを1行1件で入力、タグは | 区切り。最大8テーマ・16展示冊・24予備冊。貸出ごとに0〜欠けた冊数の予備を全列挙し、テーマ別不足の合計を最小化、同点なら補充冊数最少、さらに同点なら入力順で代表案を選ぶ。最適案数も表示。元の展示、貸出後、補充後を比較し、JSON保存・印刷可能。割合は確率ではなく全シナリオの件数。タグは重複計上可能。棚の物理寸法・本の実在・返却・貸出確率は扱わず、入力内容は再読込で消える。

## テスト・重複確認
node test.cjs: サンプル4アサーション、異常入力5件、独立ビットマスク全列挙との比較200データセット・2,298シナリオ、上限136シナリオ合格。python test_browser.py: Chromium HTML直接挿入、サンプル、シナリオ選択、JSON実保存、変更後の再分析、異常入力、リセット、予備なし、390px表示、JS例外・外部HTTP要求なし。ファイルURL起動・Safari・印刷実機・現場効果は未検証。
専用ブランチの781項目名と関連15件のREADME冒頭を確認。ShelfSlack/ShelfStage/ShelfShiftは配架移動、LuxRotationは露光枠、BellReserveは欠員時ベル割当。今回のタグ複数充足・貸出シナリオ別予備補充とは対象と計算仕様が異なる。全コードの網羅比較は未実施。
