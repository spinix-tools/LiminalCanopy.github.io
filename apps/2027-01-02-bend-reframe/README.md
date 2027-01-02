# Bend Reframe — ピッチベンドの基準音再設計
2027-01-02 / MVP v1.0。index.htmlをブラウザで開く。外部依存・通信・登録なし。

## 対象・選定理由・差別化仮説
異なるベンド幅のシンセ間で単音素材を移植するDTM制作者、MPE素材の編集者。国内の島村楽器のMPE解説とMIDI基礎知識ではチャンネル単位の制御・レンジ依存性が確認できる。海外のPitchbend ScalerとRouteMIDIはレンジ変換を提供する。単なる値の倍率変換では狭いレンジでクリップするため、ノート番号を変更して音高曲線を維持できるケースを探す。利用意向・市場規模・収益性・競合全機能は未検証。
- https://www.shimamura.co.jp/update/dtm-recording/2019/06/dl-130880/
- https://akiyoshiogata.com/midi/gm/0013.html
- https://www.kvraudio.com/product/pitchbend-scaler-by-octarone
- https://github.com/gbevin/RouteMIDI
- https://manual.ardour.org/working-with-midi/automation-midi/

## 操作・モデル
単音の元ノート番号、元/先の整数ベンドレンジ（±1–96半音）、終了tick、tick,符号付き14bitベンド（-8192〜8191）を入力。先頭0、厳密昇順、最大1000行、480 PPQ、120 BPM。値保持モデル。全128ノート候補について目標音高からの最寄りベンド値を計算し、最大絶対セント誤差、時間加重RMS、元キーからの距離の順に最小化。同点は小さいキーを選ぶ。浮動小数点で計算。レンジ超過は丸め前の値で判定。元キー固定案と比較し、CSVと両案の単音SMF format 0を保存。初期例は元MIDI60/±12から±2へ移植し、基準64で最大誤差325.024→0 cent、超過7→0点。受信側は手動で先レンジ設定（RPNなし）。音色、キースイッチ、MPE全体、既存MIDI読込、補間、余韻へのベンドリセットの影響は対象外。元素材と重ねないこと。

## 検証・重複
node test.cjs: 300生成ケースの独立候補照合、サンプル、異常7件、2 MIDIストリームのイベント検査合格。python browser_test.py: ChromiumのHTML直接ロードで3ファイル実ダウンロード、入力変更時無効化、超過、不正入力、初期化、390px横溢れなし、外部HTTP・JS例外なしを確認。実DAW・実音源・他ブラウザ・利用者試験なし。専用ブランチappsの943項目名を検索し関連README10件を確認。BendPack/Bend Censusはチャンネル割当、Bend Passportは実測感度、VoiceFenceは同音衝突、CC Step Budgetは間引き。本案は単音の基準キー再選択。全コード網羅比較は未実施。保護楽曲・録音・追加課金・個人情報収集なし。
