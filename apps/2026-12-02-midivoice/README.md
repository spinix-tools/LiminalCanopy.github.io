# VoiceFence — MIDIトラック間の同音衝突監査
2026-12-02 / MVP. `index.html` をブラウザで開く。依存なし・外部通信なし・原本変更なし。実際のMIDI再生はしない。

## ターゲット・選定理由
DTM制作者、ゲーム音楽制作者、外部音源を使うライブ演奏者。日本語のCubase/Logic Proガイドは重複ノートの削除機能を説明し、海外のArdourガイドはトラック間・リージョン間の重複を検査しないと明記。DAWから独立した事前監査に需要があるという仮説。市場規模・利用意向・収益性は未検証。
- 国内向け Cubase: https://www.steinberg.help/r/cubase-pro/15.0/ja/cubase_nuendo/topics/midi_processing/midi_processing_deleting_double_notes_t.html
- 国内向け Logic Pro: https://support.apple.com/ja-jp/guide/logicpro/lgcpa9100075/mac
- 海外 Ardour: https://manual.ardour.org/working-with-midi/handle-overlapping-notes/
- 海外 Cubase: https://www.steinberg.help/r/cubase-artist/15.0/en/cubase_nuendo/topics/midi_processing/midi_processing_deleting_overlaps_t.html

## 差別化・操作
SMF Format 0/1 (PPQN)を直接読み込み、トラック別に仮想出力バスとチャンネルを設定。バス・Ch・音高が同じノートの重複区間を時刻順に抽出し、同一トラックとトラック間を分ける。同tickの別トラックOn/Off境界も表示。JSONに全件保存する。既存のPedalProofはType 0のペダル・末尾状態監査と修復が主目的で、本作はType 1のルーティング変更前後の衝突監査に特化。既存371ディレクトリ名、MIDI/note off/midivoiceのコミット検索、関連6作品READMEを比較したが全ソース照合は未実施。世界初とは主張しない。

## 制約
2 MB、64トラック、20,000 Note On、200,000イベント。元トラック・元Ch・音高別FIFOで対応付け、重複開始・未対応On/Offを警告。未対応・ゼロ長は区間監査から除外。MIDI Port指定は無視し件数を表示。CC64、All Notes Off、音色・発音・MPE・SysExの効果、SMPTE/Type 2、実DAWの出力順序は対象外。区間数はイベント境界で分割された区間であり、発音障害数ではない。衝突が0でも実機の安全や正常再生を保証しない。ファイルは端末内で処理し、永続保存しない。機密・個人情報を含まないテスト素材の使用を推奨。

## テスト結果
`node test.cjs`: デモ、FIFO、velocity 0、running status、SysEx/meta、異常7件、独立tick走査による乱数500ケース、20,000ノートの監査が合格。`python test_browser.py`: Chromiumで実HTMLをset_contentし、ファイル入力、バス/Ch変更、フィルタ、JSON実ダウンロード、異常入力で出力停止、390px幅を検証。JS例外・外部HTTP要求0件。環境の管理制限でfile URLの直接起動は未確認。実音源・実ユーザー・最大規模のブラウザ動作は未検証。
