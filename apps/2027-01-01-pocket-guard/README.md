# Pocket Guard / グルーヴ制約設計
2027-01-01 MVP。index.html をブラウザで開く。DTM制作者、ドラマー、音楽教育者向け。外部依存・通信・録音・登録なし。

## 市場・差別化仮説
日本：Sleepfreaks のグルーヴ適用解説 https://sleepfreaks-dtm.com/ableton-live-tips/beat-teq-4/ 、OTO×NOMA のグルーヴクオンタイズ解説 https://kensukeinage.com/midi_basic_quantize/ 。海外：Ableton Live の Groove Pool https://www.ableton.com/en/manual/using-grooves/ 、EditMIDI のヒューマナイズ https://editmidi.com/midi-humanize 、楽器ごとの前後関係を可視化する Microtiming https://fourms.github.io/sensingsoundandmusic/apps/microtiming/ 。既存機能は需要の定性的な傍証。希望位置・固定位置・楽器間の差分範囲を入力し、最大修正量を最小化する点で差別化を狙う。実需、収益性、競合の全機能は未検証。

## 操作・仕様
2〜8楽器・最大32条件。整数ms、オフセット±80ms、固定指定可。差分制約をグラフの辺に変換し、Bellman-Ford の負閉路検出と二分探索で最大絶対修正量の最小値を求める。複数最適解から1案を返す（総変更量は最適化しない）。初期例は Kick=0, Snare=24, Hat=-12 → 0,16,-4 ms、最大8ms修正。矛盾条件を検出し、結果表・図・CSVを出力。Kick/Snare/Hat のオリジナル2小節パターンを合成音で比較試聴。他の楽器は計算のみ。固定テンポ、楽器単位の一様シフト、手入力のみ。楽曲の良さや人間らしさは評価しない。MIDI入出力なし。

## 検証・重複確認
node test.cjs: 306ケース合格（独立全列挙300件、初期例・矛盾・異常入力・CSV 6件）。python browser_test.py: Chromium 390px、初期値、CSV実ダウンロード、修正前後の再生開始・停止、編集時の無効化、矛盾、リセット、横溢れなし、JS例外・外部HTTPなし。HTMLを直接注入。実聴・再生完了・他ブラウザ・DAW実機は未検証。専用ブランチ907項目名と関連README4件を確認。Offset Atlas は聴音、PocketRelay はカード配置、GrooveBoundary/GrooveBound は盤面割付。全コードの網羅比較は未実施。保護楽曲・録音・個人情報・有料APIなし。
