# Loop Hinge — MIDIループ境界診断

DTM制作者・ライブルーパー・作曲学習者向け。ループの開始位置をずらすと、境界で強制終了される持続音の損失がどう変わるかを比較する。音符を変更せず、候補を損失ステップ総数→切断音符数→位置の順に全探索する。

## 使い方
`index.html` をブラウザで開く（通信不要）。周期4〜128、1ステップ=16分音符、音符1〜128件、長さ1〜周期、BPM40〜220。各行は `MIDI音高,開始ステップ,長さ,ベロシティ`。診断、候補選択、2周期の強制終了/持続維持の合成音比較、診断・回転ノートCSV保存ができる。初期例は境界0で2ステップ/1音、境界12で0。候補間隔4で4候補。

## 市場・差別化（2027-01-02）
- 日本: [Ableton Live日本語マニュアル](https://www.ableton.com/ja/live-manual/12/editing-midi/) はループマーカー編集、[Waveform日本語サポート](https://support.minet.jp/portal/ja/kb/articles/tracktion-waveform-midi-loop-recording) は反復録音を案内。
- 海外: [Ableton Note](https://www.ableton.com/en/note/manual/) はループ長・範囲の編集、[Splice Create](https://support.splice.com/en/articles/17909460-how-do-i-create-midi-patterns-and-drum-beats) はMIDIパターン生成・編集を提供。
- 既存制作機能の存在は関連需要の傍証。固定長の周期を回転し、強制終了を仮定した切断量を全候補で定量比較することが差別化仮説。販売実績・市場規模・支払意思・独占的新規性は未確認。

## テスト
`node test.cjs` : 411ケース合格（400乱数ケースで独立した時刻列挙との一致・2周期の長さ差・境界内終了を検証、11固定/異常条件）。`python browser_test.py` : Chromium/Playwrightで選択・音声開始停止・CSV2種・入力無効化・異常入力・初期化・390px幅・JS例外/外部HTTP要求なしを確認。

## 制約
音符の位置・長さだけを評価。強制終了は仮想モデルであり、DAW・音源固有の挙動ではない。回転により拍節・フレーズ頭が変わりうるため候補間隔を指定する。持続維持試聴は先行周期の余韻を再現せず、正弦波・短いフェードを使用。MIDIファイル直接入出力、実聴、他ブラウザ、最大負荷、収益性は未検証。既出9案と目的が異なる。GitHubのapps一覧取得失敗により全既存案との比較は未完了。外部楽曲・録音、API、個人情報収集なし。
