# MIDI CutState v1.0 — MIDI切り出し境界監査
2026-12-06 | Offline, no dependencies or API.

## 対象・選定理由
DTM制作者、ゲーム音楽制作者、MIDI素材の編集・納品担当者。途中から切り出すと、範囲外のProgram Change、音量、ペダル、押鍵などが失われる可能性がある。日本語のCubase 15書き出しヘルプはパッチ・音量等の選択肢を、CASIOのFAQは複数chへのペダル出力を説明している。海外のMIDI Orphan & Sustain Fixerはノートとペダルの修復、MIDI Viewerは閲覧・再生を提供する。市場規模・購入意向は未検証。

## 差別化仮説
編集・再生ではなく、切り出し区間の両端直前に残る押鍵と最後の記録値を一覧化し、DAW間の受け渡し前に確認できる軽量監査。元データは変更しない。既出の音声ループ検査LoopGaugeに近い案は不採用。リポジトリのMIDI/chase/clip boundary/pedalコミット検索で該当なし（全apps一覧は取得不可、完全な重複排除ではない）。

## 使い方
index.htmlをブラウザで開く。サンプルまたはSMFを読み込み、開始・終了tickを指定し「監査する」。CSV保存可。初期例は開始前2押鍵、終了前1押鍵、開始前記録値4件。半開区間[start,end)を採用し、境界直前の状態は同tickイベントを含まない。記録値は再送すべき命令とは限らない。

## 検証（実行済み）
- `node test.cjs`: 固定パーサ・境界・異常入力検査、独立区間参照500/500合格。
- `python test_browser.py`: Chromiumでサンプル、CSV実ダウンロード、MIDI読込、不正ファイル、旧結果無効化、再読込、390px幅を確認。JS例外・外部HTTP要求0件。Playwrightのset_contentで同一HTMLを検証。
- 実際のDAWや音源での再生、他ブラウザ、上限負荷、市場性は未検証。

## 制約
SMF 0/1、PPQ、最大1 MiB/32トラック/10万イベント。ポート指定拒否。CC1/7/10/11/64、Program、Pitch Bend、明示テンポのみ記録。押鍵はNote On/Offの件数モデルで、音源の発音、ペダルによる残響、初期値、バンク/RPN、チャンネルモード、SysExを完全には再現しない。同tick異トラックはトラック順で仮決定し警告。MIDI編集・再生なし。個人情報収集、外部通信、追加課金なし。

## 調査資料（2026-12-06確認）
- https://www.steinberg.help/r/cubase-artist/15.0/ja/cubase_nuendo/topics/track_handling/track_handling_export_options_for_midi_files_r.html
- https://www.casio.com/jp/support/electronic-musical-instruments/faq/article/00/12/46/48/
- https://github.com/mmontag/miditool
- https://midiviewer.io/
- https://soundtomidi.com/blog/midi-sustain-pedal-stuck/
