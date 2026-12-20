# PieceWitness — 不足ピース請求メモ
2026-12-20 / MVP v1.0 / 単体HTML

## 対象・選定理由
ジグソーパズル愛好家、中古パズル利用者、複数欠損を請求する人。メーカーが位置・周囲ピースの情報を要求するため、申請前の照合に具体的な用途がある。購入・交換を代行しない。利用人数・検索量・支払意思は未検証。

## 市場と差別化仮説（2026-12-20確認）
- 日本： [やのまん](https://www.yanoman.co.jp/support/request/jigsawpuzzle/) は四辺起点の位置と周囲3/5/8ピースを案内。 [エポック](https://puzzle.epoch.jp/support/) は位置入力・条件付き交換を提供。 [昭文社](https://ec.sp-mapple.jp/pages/puzzle-piece) は写真と位置メモを案内。
- 海外： [Educa](https://www.educaborras.com/en/252812-lost-pieces.html) は対象商品の正確な行列を要求。 [Ravensburger](https://ravensburger-en.mindtouch.us/Service_and_Support/Faulty_Items) は一部大型品に限り座標・写真を要求。
- 競合： [JforF Tools](https://tools.jforf.pro/ja/tools/missing-piece-locator/) は座標換算・周辺拡大、[Puzzle Pointer](https://puzzlepointer.com/demo/) は手元にあるピースの位置探索。日本語対応のMaxiJigも写真探索を提供。
- 差別化仮説：複数欠損を同時に記録し、独立に数えた反対側の座標の矛盾、周囲現物候補の共有、隣接欠損による候補不足を分離。位置票を作るだけでなく準備の整合性を検査する。競合の全機能・独占性は未確認。
- 重複検査：専用ブランチの744ディレクトリ名、関連7件のREADME冒頭を確認。スリーブ在庫案は既存4件との重複で棄却。PiecePatchは補修印刷、本作は請求前の位置・現物候補照合。全コードは未照合。

## 操作と制約
`index.html` をブラウザで開き、サンプルまたは行列数を設定。盤面を押すか数値を入力し「記録 / 更新」。下・右から独立に数えた値は任意（自動推定値を入力しても独立確認にはならない）。最大100×100、欠損100件。周囲8近傍から欠損を除き、共有候補と連結グループを算出。TXT出力・印刷。色の凡例・数値入力あり。個人情報、外部API、分析コード、通信、永続保存なし。
長方形の整列グリッド限定。実物の刃型、色、製造ロット、メーカーの受理、写真、非整列型は未対応。周囲候補は発送指示ではない。実物・公式条件を確認すること。

## テスト
- `node test.cjs`：固定15ケース（サンプル内3アサーション）と乱数500盤面、独立全セル走査・連結成分照合で合格。JS構文検査合格。
- `python test_browser.py`：Chromium/Playwright、390px表示、サンプル、編集、不一致、無効入力、盤面クリック、削除、TXT実ダウンロード、100×100リセット合格。JSエラー・外部HTTP通信0件（試験範囲）。環境制限でfile://がERR_BLOCKED_BY_ADMINISTRATORとなったためHTML直接挿入で実行。他ブラウザ、実印刷、実請求、最大100欠損時の操作性能は未検証。
