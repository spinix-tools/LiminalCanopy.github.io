# CC Step Budget — MIDI CC 間引き予算
2026-12-30 / MVP v1.0。index.html をブラウザで開く。登録・外部依存・通信なし。

## 対象・選定理由・差別化仮説
外部MIDI機器を使うDTM制作者、モジュレーションやエクスプレッションを編集する作曲家。国内向けCubaseの公式ヘルプは大量のCCによる機器負荷と間引き機能を説明。海外のREAPER ReaScriptsには重複CC削除、ThinCCsには曲線形状を利用する間引きがある。実際の制作課題の傍証だが、需要規模・支払意思は未検証。差別化仮説は、MIDIの値保持モデルで許容誤差を明示し、固定イベントを守りつつ元イベントの部分列の最少件数を厳密に求めること。一般の曲線簡略化との違いを可視化する。競合全機能・独占性は未検証。
- 日本語圏: https://www.steinberg.help/r/cubase-pro/15.0/ja/cubase_nuendo/topics/midi_processing/midi_processing_thinning_out_controller_data_t.html
- 海外: https://github.com/ReaTeam/ReaScripts/blob/master/MIDI%20Editor/js_Remove%20redundant%20CCs.lua ; https://deepwiki.com/jeremybernstein/ReaScripts/7-midi-cc-event-reduction

## 操作・モデル
2–2000行の tick,value,lock（0/1、任意）を入力。tick厳密昇順、480 PPQ、値0–127。先頭・末尾・lock=1は保持。各イベントから次の保持イベント直前までの値誤差が許容以内で、途中に固定点がない場合だけ遷移可能。DAG最短経路（O(n²)）で保持数を最小化。時間加重MAEは診断値で、同点経路の最小MAEは保証しない。CC1/7/11/74・ch1–16・一定BPMでCC専用SMF format 0、全行比較CSVを出力。既存MIDIの直接入力、音符、スイッチCC、14bit CC、受信機スムージング、実転送負荷は対象外。元CCと重ねず置換する。初期合成例41→17、最大誤差5、時間加重MAE2.05。時刻の追加・値の変更を許す全方式の最適性は主張しない。

## 検証・重複
node test.cjs: 500ケースの全部分列列挙との比較、誤差・固定点・MIDIバイト列・異常入力の検査合格。python browser_test.py: Chromiumで初期表示、CSV/MIDI実ダウンロード、入力変更時無効化、不正入力、リセット、390px幅、JS例外・HTTP通信ゼロを確認。実DAW、実機、他ブラウザ、市場規模・収益性は未検証。専用ブランチ878項目名の関連候補とREADME7件を確認。CC Overlap（割当競合）、Velocity Bridge（鍵盤補正）、Layer Guard（層保持）、Ramp Gauge（テンポ離散化）とは対象・機構が異なる。全ソース網羅比較は未実施。追加課金・個人情報収集・保護楽曲/録音の使用なし。
