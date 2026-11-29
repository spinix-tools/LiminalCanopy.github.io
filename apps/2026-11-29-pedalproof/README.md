# PedalProof — MIDI境界監査

2026-11-29 / v1.0 / SMF Type 0・PPQ専用。`index.html` をブラウザで開く（依存なし）。

## 対象・選定理由
DTM・電子ピアノ・ゲーム音楽の制作者。ペダルや押鍵の状態がMIDI末尾に残る場合、ループや再生終了時の鳴り残りの候補を特定する。国内向けのCubaseヘルプとCASIO FAQはCC64・複数チャンネルの扱いを説明。海外ではEditMIDIがCC編集、MIDI Inspectorがイベント閲覧を提供。需要の存在を示す間接資料であり、市場規模・有料需要は未検証。

## 差別化仮説
CC64を一律削除せず、任意tickの押鍵・ペダル保持・ペダル状態を区別して表示。末尾のみ、元イベント列を保ったまま必要なCC64 OFFとNote OffをEOT直前に追加し、再読込で検査可能。既存DAWの補助ツールとして訴求する。

## 操作・制約
サンプルまたは.midを開く→tickを入力→検査→JSON出力。末尾で安全に扱えるモデルの場合のみ修復MIDI出力。2 MiB、50,000イベント未満（EOTを除く）。Type 1/2、SMPTEは非対応。SysEx、ポート/チャンネルprefix、CC66/69/120/121/123–127、同音重複、孤立Note Offは不確実として修復を禁止。CC64は64以上をONとする単純モデル。初期状態は全OFF、同tickイベント処理後を監査。実際の発音・ハーフペダル・音源依存挙動・DAW互換性は未検証。元ファイルは上書きしない。通信・課金・個人情報収集なし。

## テスト
`node test.cjs`: 8グループ合格（うち生成300ケース、残留数・再解析・元イベント列一致・末尾tick維持）。`python test_browser.py`: Chromium（file://は環境制限で拒否されたため同一HTMLをインライン読込）で検査・JSON/MIDIダウンロード・再読込・不正入力・390px幅・JS例外/HTTP要求ゼロを確認。サンプルは960 tickで押鍵1、保持1、CC64 ON 1→修復後すべて0。

## 調査資料（2026-11-29確認）
- https://www.steinberg.help/r/cubase-pro/15.0/ja/cubase_nuendo/topics/note_expression/note_expression_recording_sustain_pedal_c.html
- https://www.casio.com/jp/support/electronic-musical-instruments/faq/article/00/12/46/48/
- https://editmidi.com/midi-cc-editor
- https://tools.maxhogan.dev/midi-inspector/
- https://fileminto.com/midi/cleaner/

重複確認: hourly-app-labの311ディレクトリ名および直近の制作履歴。全既存ソースの照合は未実施。
