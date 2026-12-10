# FEN Relay / 定跡差分監査
2026-12-10 · MVP。index.html をブラウザで開く。登録・外部API・依存ライブラリ・自動保存・通信なし。

## 対象・市場・差別化仮説
チェスの定跡教材制作者、コーチ、複数のレパートリー原稿を統合する学習者。日本チェス連盟の2026年大会日程と日本語対応のChessmateは活動・学習需要の傍証。海外ではChessTempoが局面ベースの転置管理、Chessbookがカバレッジ検査、Opening Labが転置を含む局面管理を提供。競争は強い。独立した旧新原稿の監査に絞り、候補手の差・記録欠落・同一盤面だが異なる権利等の注意群・手数差を区別する。無料の検索流入を狙う仮説であり、市場規模・支払意思・全競合機能・実需要は未検証。
- https://japanchess.org/en/tournament-information-2026-2/
- https://www.trychessmate.com/ja
- https://gw.chesstempo.com/manual/en/manual.html （17.4.6）
- https://chessbook.com/
- https://opening-lab.org/
- https://www.chess.com/terms/fen-chess （FEN仕様の参考）

## 操作・制約
A/B各500行、1行 FEN | UCI候補手、候補手なしは -。FENの先頭4項目を厳密比較し、同キーの重複行を和集合化。元行と手数カウンターを保存。盤面だけ同じ別キーを、同一原稿内を含め注意群として表示。候補手フィルタ、盤面プレビュー、JSON保存。FENとUCIの構文だけ検査し、合法手・局面到達可能性・EP表記方式の差・引分や反復の判定・PGN取込・評価値・棋力は対象外。カウンター除外は定跡比較上の方針であり、同一のゲーム状態の証明ではない。架空の例は一致1、候補差1、片側のみ4、注意群2。

## テスト・重複確認
node test.cjs: 独立した候補手集合参照500乱数ケース、固定6、異常9、上限2、合格。python test_browser.py: ChromiumのHTML直接読込で初期値・フィルタ・詳細・JSON実ダウンロード・旧結果無効化・エラー・初期化・390px幅・JS例外/HTTP要求0件を確認。Python Playwrightと/usr/bin/chromiumが必要。実データ、file URL、他ブラウザは未検証。
専用ブランチ583項目名、chess/チェス/FEN/repertoireのコミット検索、関連READMEを確認。クロスワード案はGridOrbit等との重複で棄却。全既存ソースの網羅照合は未実施。直接Git通信はDNSエラー、GitHub連携を利用。
