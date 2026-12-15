# BowlGap — スコア復元候補 / Tenpin score recovery
2026-12-16 | MVP v1.0

## Target & market
ボウラー、リーグ運営補助、採点学習者。欠落した投球記録と残存する累計点を照合する用途。
- 日本: [ボスク](https://www.bscbowling.com/ja) は2026年5月時点で74万ゲーム・4万インストールを自社公表。[ノコサンゾー](https://nokosanzo.com/bowling-score/) は2026-12-05更新の順方向計算機。
- 海外: [USBC 2026報告](https://bowl.com/a-future-for-the-sport/2026-state-of-the-association) は2024–25年度会員1,075,194人。[LaneLogic](https://play.google.com/store/apps/details?id=com.yendradigital.lanelogic) は記録・リーグ・分析、[SpareLedger](https://play.google.com/store/apps/details?id=com.clearvoidstudios.spareledger) は画像入力と累計照合を提供。
- 仮説: 既知の投球から採点するのではなく、欠落フレームの全候補、矛盾、非一意性を明示する無料の検査・教育ツールに需要がある。2026-12-16調査。市場規模・支払意思・競合全機能の実機比較は未検証。

## Use
index.htmlをブラウザで開く。10フレームに投球本数（空白区切り、ストライクは10）を入力し、欠落フレームは?（最大2個）。既知の累計点だけを入力して計算。第10フレームの追加投球にも対応。最初の100候補を表示、全候補CSVを出力。通常10ピン採点: [USBC](https://bowl.com/keeping-score) / [PBA](https://www.pba.com/pba-league-bowler-certification/rules/universal-playing-rules)。全列挙の上限は66×241=15,906。候補数は確率でなく、ファウルや残ピンの位置、公式記録の真偽は復元しない。部分欠落、OCR、変則採点は未対応。入力の外部送信・永続保存・外部APIなし。

## Tests
`node test.cjs` : 合法フレーム307種を独立列挙と照合、1,000ゲームを逐次ボーナス計算と照合、逆算100件を参照計算と照合。0/150/300点、サンプル100候補（157点）、最大15,906候補、CSV、異常入力も合格。
`python test_browser.py` : Chromiumで入力・矛盾・異常入力・CSV実出力・390px幅・JS例外0・HTTP要求0を確認。file://は環境制限で拒否されたため同一HTMLをset_contentでロード。別ブラウザ・実利用者は未検証。

## Deduplication
専用ブランチの既存713項目名を確認。bowling / ボウリング / tenpin / BowlGap のリポジトリ内コミット検索は0件。全ソースの意味比較は未実施。
