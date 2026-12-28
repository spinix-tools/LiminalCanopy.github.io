# Bend Census — 微分音MIDIのチャンネル設計

## 対象と選定理由
微分音・純正律・現代音楽を扱うDTM制作者、作曲家、音楽理論指導者向け。通常のMIDI 1.0のピッチベンドはch全体に作用するため、同時に異なる偏差を持つ音には別chが必要。国内向けの技術資料と海外の既存製品はこの課題の実用性を示すが、市場規模・売上は未確認。

2026-12-29調査: [g200kg](https://www.g200kg.com/jp/docs/dic/pitchbend.html)、[Ableton Microtuner 日本語](https://www.ableton.com/ja/packs/microtuner/)、[Midihub Micro Scale](https://blokas.io/midihub/docs/micro-scale/)、[midi-retune](https://github.com/JakobBruenker/midi-retune)。差別化仮説は、音階生成やリアルタイム変換でなく、制作前のch予算検査と安全な固定割当・MIDI出力を一体化すること。競合の全機能や既存アプリ全件は未調査。

## 使い方
index.htmlをブラウザで開く。開始tick, 終了tick, MIDI音高, セント偏差を1行1音で入力（最大256音、480 PPQ、偏差±99整数）。ch予算・BPMを設定し解析。固定割当が予算内ならMIDI保存、割当CSVと合成試聴は予算不足でも利用可。入力変更後は再解析。外部依存・通信・録音不要。サンプルは独自の数値例。

## モデル
各偏差に専用ch群を割当。異なる音高は同じ偏差なら共有可、重なる同音高は別ch。偏差ごとに各音高の最大同時重複数の最大を取って加算すると固定プールの厳密な最少数となる。動的下界は各時刻で同じ計算を行って最大を取る。下界を満たしても動的割当の実現は保証しない。サンプルは固定4ch、下界3ch、最大同時4音。MIDIはSMF format 0、RPN 0で±2半音、ch10除外、同時刻のNote OffはNote Onより先。受信音源の同音色・ch別ベンド対応が必要。MPE、残響、ペダル、連続ベンド、既存MIDI入力は対象外。試聴は正弦波による目標音高の再生で、実際のMIDI音源の再現ではない。

## 検証
`node test.cjs`: 500ランダムケースの時刻全走査との比較、割当衝突検査、出力可能例のMIDIイベント再読込、境界10アサーション合格。`python browser_test.py`: Chromium (390px) のHTML直接注入で入力、予算制約、MIDI/CSV実ダウンロード、AudioContext開始停止、横溢れなし、外部HTTP・JS例外ゼロを確認。file://遷移は実行環境の管理制限で不可。実聴、実DAW、他ブラウザ、最大負荷、需要・収益性は未検証。追加有料API・個人情報収集・保護楽曲なし。
