# Rest Anchor — MIDI末尾の余白を守る / 2027-01-02

`index.html` をブラウザで開く。自作デモまたは利用権のあるSMF Format 0を読み込み、四分音符換算のフレーズ長を指定。最終Note Off、最終イベント、End of Track (EOT)、目標tick、反復時の位置差を比較し、EOTのdelta-timeのみ変更したMIDIと監査JSONを保存する。原本は変更しない。既存末尾の短縮は明示許可が必要。デモは480 PPQ、元1440 tick→目標1920 tick、8周で元は目標より8四分音符拍早い。外部通信・登録・有料APIなし。

## 対象・市場・差別化仮説
ゲーム音楽、DTM、MIDIループ素材制作者。国内向けAbleton LiveとLUNAのマニュアルはクリップ長・ループ編集、海外Pro Toolsは小節境界とクリップ長を説明。AudioNote MIDIのガイドはEOTと末尾無音の問題を直接扱う（2027-01-02検索）。DAW内編集ではなく、ファイル自体のEOTと指定フレーズ長を検査し、演奏イベント列をバイト単位で保持して修正する軽量ツールという仮説。世界初、市場規模・購入意向は未検証。
- https://www.ableton.com/ja/live-manual/12/editing-midi/
- https://support.minet.jp/portal/ja/kb/articles/universal-audio-luna-working-with-midi-on-instrument-tracks
- https://apps.avid.com/ProToolsHelp/version2025.12/enu/Content/Pro%20Tools%20Reference%20Guide/Part4_Playback_and_Recording/Recording_MIDI_and_Instrument_Tracks.htm
- https://audionotemidi.com/guides/midi-loop-trailing-silence/
- https://midimusic.github.io/tech/midispec.html

## 方式・制約
EOT直前までのイベント列を保持し、目標tick−最終イベントtickをVLQで符号化。MTrk長を更新。目標以後のイベント、Note On/Offの不整合、未許可短縮を拒否。標準6バイトヘッダ、Format 0・PPQ、1 MiB、10万イベント、最大0x0fffffff tick。Format 1/2、SMPTE、拍子・テンポからの自動長推定、実音・MIDI再生は非対応。SysEx、ペダル、チャンネルモードは警告のみ（押鍵の単純件数モデル）。EOTはDAWのクリップ長と同じとは限らず、境界上のイベント処理、音源の残響、CCによる状態変化を保証しない。

## 検証
`node test.cjs`: 313/313合格（300生成条件、独立VLQ符号化、イベント列保持、ヘッダ長、異常・境界条件）。`python browser-test.py`: Chromium/PlaywrightでHTML直接読込、MIDI/JSON実ダウンロード、MIDI再読込、短縮許可、エラー時出力無効化、390px幅、JS例外・外部HTTPなし。実DAW、他ブラウザ、最大負荷、収益性は未検証。既存専用ブランチ932項目名、関連README8件を確認。MIDI CutStateは切り出し境界の状態監査、Loop Seamは和音接続、VoiceFenceは同音衝突、Ring Wrap/Stem Seam/LoopPortは音声波形・ループ情報。本作はSMFの末尾余白のみ修正。全既存コードの意味的重複検査は未実施。
