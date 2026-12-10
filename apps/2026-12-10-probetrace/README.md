# ProbeTrace — 導通検査計画 / continuity test planner
2026-12-10 | MVP | 日本語 | no dependencies, offline

## 対象・選定理由
ストリップボードで試作する電子工作愛好家、教育者、小規模工房。国内では[ストリップボードの製作解説](https://www.cepstrum.co.jp/hobby/strip_board/2strip_board.html)・[RSの販売](https://jp.rs-online.com/web/c/esd-control-cleanroom-pcb-prototyping/prototyping-boards/stripboards/)・[CHIRIMENの導通検査解説](https://chirimen.org/electronics/how-to-use-a-multimeter)がある。ただし国内での普及規模は不明。海外では[PerfBoard](https://perfboard.app/stripboard)（設計ルール検査）、[VeroRoute](https://sourceforge.net/projects/veroroute/)（接続検査・配線設計）、[PerfBoardDev](https://monodev.net/perfboarddev/)（仮想テスター）が存在する。[SparkFun](https://learn.sparkfun.com/tutorials/how-to-work-with-jumper-pads-and-pcb-traces/testing-the-connection)にも切断後の導通確認の解説がある。確認日2026-12-10。市場規模・支払意思は未検証。

## 差別化仮説
設計の正誤検査ではなく、指定した測点だけで単一故障をどこまで識別できるか、測定ペアの選択と実測からの候補絞り込みを提供する。全候補ペアで識別不能な状態を明示する。競合全機能の網羅調査・新規性保証ではない。既存専用ブランチ573項目名・関連4語のコミット検索と直近会話を確認（全ソース未比較）。教育用の無料検索流入を仮説とする。

## 使い方・限界
index.html と core.js を同じフォルダに置いて開く。横連続銅箔の行・列、穴間切断、ジャンパ、測点を入力。最大12×12、30切断、30ジャンパ、24測点。設計通り＋各切断忘れ／各ジャンパ欠落をUnion-Findで計算し、区別できるシナリオ対を最大に増やす測定を貪欲選択する。全ペアと同じ識別分割を得るが測定数の最少性は保証しない。実測値（導通／非導通／未測定）から候補絞り込み、JSON保存、印刷。初期例は15ペアから4測定を選び、7故障のうち5件を検出可能。設計通りと2件の冗長ジャンパ欠落は区別不能。

無電源・放電済みの部品未実装の配線だけを対象とする。回路の設計自体の正しさ、追加短絡、複合故障、抵抗・半導体・接触不良、実測誤差、通電安全性は判定しない。登録・外部API・外部送信なし。

## テスト
- node test.cjs: 独立BFS参照との250乱数グラフ照合、サンプル、最大61状態/276ペア、故障ゼロ、不正8件、全ペアとの識別分割一致。全合格。
- python test_browser.py: ChromiumでHTML+coreのインライン読込み、候補絞り込み、JSON実保存と内容、旧結果無効化、不正入力、リセット、390px表示。合格。JS例外・HTTP要求なし。実基板、他ブラウザ、印刷実行は未検証。
