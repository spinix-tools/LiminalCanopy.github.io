# RankRescue960 / Chess960 配置診断
2026-12-15 · MVP。index.html をブラウザで開く。外部API・登録・通信・入力収集なし。

## 対象・市場と選定理由
チェス960の学習者、クラブ講師、初期配置パズルの作者。国内は日本チェス連盟のジャパンチェスクラシック（2026-08-09〜12、通常チェス194名）とITmediaの960配置研究紹介（2026-01-20）を確認。国内の960固有利用者数は未確認。海外ではFIDE公式規則、Chess960.tv、Chessageの生成機能が存在。競争は強く、市場規模・支払意思は未検証。
- https://japanchess.org/2026/08/27/classic-2026-result/
- https://www.itmedia.co.jp/news/article/2601/20/1260120034/
- https://handbook.fide.com/chapter/e012023
- https://chess960.tv/positions
- https://www.chessage.com/variants/chess960-generator

## 差別化仮説・使い方
通常の生成・検索だけでなく、部分配置が矛盾する場合の最小解除集合を全列挙し、どの固定マスが変更対象になるか提示する。各マスに現れる駒の集合、候補一覧、盤面、候補内の一様抽選、Shredder-FEN/CSV出力。入力は8マスの固定駒または?。Scharnagl番号0〜959を生成し、固定マスとの不一致数を最小化。初期例B?B?K???は完全一致0、最小1マス、最小解除集合a1/c1、候補144件。解除は固定条件を緩めることであり、駒移動手数ではない。対局中の合法手、公式抽選の公平性、競合全機能、実利用効果は未検証。

## テスト
`node test.cjs`：独立した重複なし順列と全960配置照合、500部分配置の参照比較、境界・FEN・乱数範囲合格。`python test_browser.py`（Playwrightと/usr/bin/chromium）：操作、FEN/CSV実ダウンロード、390px横溢れなし、JS例外・外部HTTP要求0。環境のfile://制限のため同一HTMLを直接ロード。実機・他ブラウザは未検証。

## 重複確認
専用ブランチappsの706項目名を確認。スリーブ案・フィルター案は既存類似作（SleevePool等、RingRoster/NDKitCover）を見つけ不採用。全既存ソースの意味的比較は未実施。
