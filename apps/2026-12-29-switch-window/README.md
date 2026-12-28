# Switch Window — 奏法切替の余裕
2026-12-29 / MVP 1.0 / index.html をブラウザで開く。通信・登録・有料API不要。

## 対象・選定理由
DTM制作者、オーケストラ音源を使う作曲家、MIDI納品担当。国内のProminyは選択型キースイッチを実音の前に置くよう解説し、Key Switch Sheetは奏法マップ作成を支援。海外のSound On Soundも数tickの先行配置を推奨。Cubase Expression Maps、Logic Proは奏法管理を提供する。需要の傍証であり、利用数・支払意思は未検証。

## 差別化仮説
単なる奏法マップや境界の状態監査でなく、発音時固定と押鍵終了まで固定という二つの仮定で各切替の可能区間を比較し、成立時のみ最新tickにスイッチを置くMIDI下書きを生成する。専用ブランチ838項目の名称と関連README7件を確認。MIDI CutStateは切り出し境界の記録値、VoiceFenceは同音衝突。本作は奏法配置の時間制約。全コード・競合の全機能との比較は未実施。

## 操作・モデル
480 PPQ、一定BPM、1ch、実音500件以内。実音CSVは開始tick,終了tick,音高,奏法、マップは奏法,スイッチ音高,先行tick（1以上）。見出しなし。初期状態未知として最初にも切替を置く。同一奏法の連続発音はまとめる。直前の発音+1または全先行音の押鍵終了（大きい方）を最早、次の初発音-先行tickを最遅とする。負の余裕は局所不足。診断CSV、全成立時のみSMF0出力。実音速度80固定、スイッチ長1tick、同時発音の異奏法・重複同音高・スイッチ音高衝突は拒否。ペダル、残響、複数ch、保持式・複合奏法、実MIDI入力は非対応。実音源の奏法や発音は保証しない。オリジナルの数値デモのみ使用。

## 検証
node test.cjs：600生成例×2条件の独立tick全列挙比較1200/1200、デモ、8拒否検査、MIDIヘッダ・全実音・スイッチ時刻の再読込合格。python test_browser.py：ChromiumにHTML直接挿入、デモ、条件変更、CSV内容・MIDI実ダウンロード、入力無効化、再設定、390px幅、JS例外・HTTP要求0を確認。実DAW・実音源・他ブラウザ・上限負荷・市場性は未検証。

## 調査資料（2026-12-29確認）
- https://prominy.com/ja/2023/08/07/1921/
- https://2ndillness.github.io/key-switch-sheet-online-manual/index.html
- https://www.soundonsound.com/techniques/sampled-orchestra-part3
- https://www.steinberg.help/r/cubase-pro/15.0/en/cubase_nuendo/topics/expression_maps/expression_maps_c.html
- https://support.apple.com/guide/logicpro/manage-articulations-for-software-instruments-lgcpa041b9bd/mac
