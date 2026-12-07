# FenWitness / チェス同一局面監査
2026-12-07。index.html をブラウザで開く。単体HTML、外部ライブラリ・API・登録・自動保存・通信なし。対局後の学習用。

## 対象・市場・選定理由
チェス教室、学習者、棋譜教材の制作者。国内の日本チェス連盟はキャスリング・アンパッサンを解説し、チェス教室プリンシプルは三複同形を教材化している。海外のLichessはFIDE規則による反復判定、HindsightはFEN/PGNの引き分け検査、stockfish.ioはFEN/PGN編集を提供する。差別化仮説は、既存の対局・棋譜判定を置き換えず、複数のFENの一致・不一致の根拠と、ピンによって無効なEPを明示する比較教材。市場規模、優位性、支払意思、利用者需要の強さは未検証。
- https://japanchess.org/chess_rule/
- https://chess-principle.com/move2/
- https://handbook.fide.com/chapter/E012023 （9.2、9.6）
- https://lichess.org/faq
- https://hindsightchess.com/tools/draw-checker/
- https://stockfish.io/

## 操作・範囲
1行1FEN（最大500行）。基準行までの同配置・同手番と、同一局面候補を別集計。駒配置、手番、キャスリング権、合法EPの有無・標的をキーにし、半手/手数は除外。EPを仮実行して自キングへの攻撃を調べる。各行の差、EP始点、盤面、JSONを表示・出力。作例は独立した仮想局面で合法な連続棋譜ではない。城権の履歴、局面の到達可能性、行間の合法手、欠落、全合法手、50/75手、予定手による申請、対局終了の判定は対象外。標準チェスのみ。3回/5回表示は入力上の候補で正式判定ではない。

## テスト結果
- node test.cjs：固定13、不正7、単独駒の攻撃幾何48,384照合、全合格。初回はテスト文字列のエスケープ不備を修正。攻撃参照は同じ幾何条件であり完全な独立チェスエンジン比較ではない。
- python test_browser.py：Chromium set_content、64マス、基準切替、両作例、JSON実ダウンロード、入力変更・不正入力、390px幅、JS例外・外部HTTP要求0。盤面の行高を修正後に再検証。実戦棋譜、他ブラウザ、file URL直接起動は未検証。
- 重複：専用ブランチ502項目名とchess/FEN/repetition/チェスのコミット検索を確認。譜めくり案はTurnRest/PageRest/TurnWindow等と重複可能性があり不採用。全ソース網羅比較なし。
