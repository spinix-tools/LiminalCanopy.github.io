# Anchor Thread — 持続音設計
2027-01-01 / MVP 1.0。index.html をブラウザで開く。外部依存なし。

## 対象・市場・差別化仮説
作曲家、DTM制作者、音楽理論の学習者。国内の SoundQuest（https://soundquest.jp/quest/chord/chord-mv3/slash-chord-2/）とわくわく作曲先生（https://www.4th-signal.com/compose/pedal-point1/）はペダルポイントを解説。海外の Chord Progressor（https://chordprogressor.com/）は共通音・近接和音の探索、Voice-Leading Builder（https://www.noeljohnston.com/voice-leading-builder.html）は共通音をつなぐ運指、Harmonic Composer（https://benguerrero.com/harmonic-composer/）はSATB声部進行を扱う。2027-01-01調査。既存の声部進行支援に対し、固定和音列の非構成音の許容拍数と持続音の切替数の厳密な予算曲線を比較できることを差別化仮説とする。需要規模・支払意思・競合全機能は未検証。

## 操作・モデル
コード,拍数を1〜16行入力。1〜8拍/和音、最大24音の連続MIDI範囲（24〜84）、BPM40〜200。和音内は同一MIDI音を保持し、構成音外の全拍数を予算とする。最終音高と累積非構成音拍数を状態とする動的計画法で、各予算以下の切替回数、次いで総半音移動を最小化。同点は探索順（同一目的値なら少ない使用予算を優先）。0拍案と比較試聴、予算曲線、構成音/非構成音表示、CSV出力。同じMIDI音が続く部分は合成音を再打鍵しない。初期自作例は0拍で2回切替、2拍で1回、4拍で0回。初回発音は切替に含めない。非構成音は不正ではなく、テンション・音楽的価値・音響的協和を定量評価するものではない。和音の転回形入力、拍途中の変化、ループ境界、MIDI出力は未対応。合成伴奏は固定位置で声部最適化しない。既存の楽曲・録音は取得せず、外部送信・録音・個人情報収集・課金なし。

## 検証・重複
node test.cjs: 300生成条件の全経路列挙による全予算比較と固定・境界9件、309/309合格。python test_browser.py: Chromium HTML直接読込、予算変更、CSV実ダウンロード、合成音開始・停止、入力無効化、解なし、異常入力、リセット、390px幅、HTTP要求・JS例外0を確認。実聴、他ブラウザ、教育効果は未検証。専用ブランチ911項目の名称と関連READMEを比較。全方向コード切替案はPair Circuitとの重複により棄却。Inner Threadは内声聴音、Pedal CartographerはCC64設計、Voicing Witnessは同時奏者割当。本作は持続音の予算比較。全ソースの網羅比較は未実施。
