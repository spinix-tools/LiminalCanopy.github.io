# Switch Margin — 奏法切替の安全窓 (MVP 2027-01-01)

対象: オーケストラ打ち込み、劇伴、DTM制作者。キースイッチを必要な実音より前に送る一方、直前の奏法を壊さない時間窓を検査する。国内ではProminyの解説に先行配置の注意があり、海外ではCubase Expression MapsやReaticulateが奏法管理を提供する。差別化仮説は、マップ編集ではなく独立した時刻誤差を含む安全窓・最大許容誤差の事前監査。需要規模や競合の網羅性は未検証。

- 日本: https://prominy.com/ja/2023/08/07/1921/ (2023-08-07)
- 日本: https://2ndillness.github.io/key-switch-sheet-online-manual/index.html
- 海外: https://www.steinberg.help/r/cubase-pro/15.0/en/cubase_nuendo/topics/expression_maps/expression_maps_c.html?contentId=z2zpmPvCd7L6DuE1MD6s9Q
- 海外: https://reaticulate.com/usage/

## 使い方
index.htmlを開く。1行に開始ms,終了ms,奏法名を入力（最大256音）、先行時間・誤差・プリロール・保護条件を選び計算。表と時間窓を確認しCSV保存。外部通信・音源・API・依存ライブラリ不要。CSVは計画でありMIDIファイルではない。

## モデル
開始順に連続する同一奏法をまとめる。次ブロック先頭発音をt、直前ブロックの最後の保護時刻をp（開始または終了の最大値）、必要先行時間をL、各イベントの独立な時刻誤差上限をj、名目プリロールをPとする。整数msで最早p+2j+1、最遅t-L-2j。初回最早は-P。余裕が負なら不成立。各窓の中点（切捨て）を候補とし、最大jは各窓の上限の最小値。初期状態不明、ラッチ式単一排他的奏法、一定先行時間を仮定。実機の処理、ホールド式スイッチ、MIDI転送、物理的なプリロール制限はモデル外。失敗時の各窓は局所候補で、全体実行を保証しない。

## 検証
node test.cjs: 409/409（400生成条件の整数時刻全探索と誤差端点照合、固定・異常9件）。初期例は3/3成立、最大±9ms、±10msで不成立。終了保護では誤差0でも不成立。初回テストで負のゼロを検出し修正。
python browser_test.py: ChromiumのHTML直接読込で設定変更・不正入力・CSV実保存・390px幅・JS例外なし・HTTP通信なしを確認。file URLは環境制限で未検証。他ブラウザ、実音源、収益性は未検証。

重複調査: 直近のPedal Window（ハープ足操作）、Wire Budget（DIN伝送）、Polarity Truce、Grid Fork、Cue Gap Lab、RR Phase Map、Ring Wrap、EQ Transfer Deckとは対象・出力が異なる。GitHubの既定ブランチのkeyswitch検索は0件、専用ブランチapps一覧は取得失敗。全過去案との非重複は未確認。
