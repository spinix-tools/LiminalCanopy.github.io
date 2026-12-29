# Pedal Cartographer / ペダル設計ラボ

`index.html` をブラウザで開く。各行に1拍分のMIDI音高を入力し、鍵盤保持時間、非許容音の罰点、切替罰点を調整。最適なCC64列、常時ON/OFFとの比較、各分割の残留音、MIDI/CSV出力を得る。外部通信・音源・アカウント不要。サンプルは本アプリ用の短い和音列。

## 対象・選定理由（2026-12-29）
DTMのピアノ打ち込み、編曲、ペダリング教育。国内向けCubase日本語ヘルプではペダルからノート長への変換、海外のSound On Soundでは和音交代時のペダルタイミング、miditoolではCC64編集と残留表示が扱われる。需要の存在を示す関連機能であり、市場規模や有料転換は未検証。差別化仮説は、任意の罰点でペダル列を自動探索し、常時ON/OFFと同一尺度で比較してMIDIに出すこと。
- https://www.steinberg.help/r/cubase-ai/15.0/ja/cubase_nuendo/topics/midi_processing/midi_processing_rendering_sustain_pedal_data_to_note_lengths_t.html
- https://www.soundonsound.com/techniques/better-midi-pianos
- https://github.com/mmontag/miditool
- https://indipiano.com/midi-recorder-editor/

## モデル
1拍4分割、最大16拍、各1〜8音。ペダル切替→離鍵→打鍵。最新の同音打鍵が旧音を打ち切る。各時点で離鍵済みの音を対象とし、現拍の和音に含まれるピッチクラスなら+1、それ以外は指定罰点を引く。ペダル切替（初期OFF・終端OFFを含む）も罰点を引く。最後にOFFだった時点を状態とした動的計画法で全列の最大スコアを求める。同点の音楽的優劣は評価しない。半ペダル、音色、共鳴、実機差、減衰、拍途中の和音入力、MIDI取込は対象外。MIDI形式0、480 PPQ、単一チャンネル、固定ベロシティ75。

## 検証
`node test.cjs`: 独立イベントシミュレーションと全ペダル列列挙の比較160例、異常入力6例、MIDIイベント検査、全合格。`python browser_test.py`: Chromium（HTML直接注入、390px幅）表示、入力変更、リセット、不正入力、MIDI/CSVダウンロード、横溢れなし、外部HTTP・ページ例外なし。初期例は最適化20点（許容24、非許容0、切替8）、常時ON -145点（許容32、非許容44、切替2）、OFF 0点。実DAW再生・実聴・他ブラウザ・利用者評価は未検証。

直近のBend Census、Comb Compass、Band Ladder、Join Circuit、Beat Budget、Tail Ledger、Key Truceとは目的・計算機構が異なる。リポジトリのapps一覧取得に失敗し、全件重複監査は未完了。
