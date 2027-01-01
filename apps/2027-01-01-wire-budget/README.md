# Wire Budget — MIDI DIN伝送時間監査
2027-01-01 / MVP v1.0。index.htmlをブラウザで開く。単体HTML、外部依存・通信・登録なし。

対象: 外部シンセ、MIDIペダル、ハードウェアシーケンサーを使うDTM・ライブ制作者。日本語圏のSound HouseはDIN接続を解説し、SONiVOXはMIDI-OXでの機器試験を案内。海外のSnoize MIDI Monitor、Morningstar MIDI Monitorは実信号監視、Dialog Audioは帯域とジッターの課題を解説。差別化仮説: 実機なしでイベント列の転送完了時刻を予測し、Running Status・独立出力への分散による差を発音要求ごとに検算する。需要規模、支払意思、競合の全機能は未検証。
- 日本語圏: https://www.soundhouse.co.jp/howto/dtm/midi/index.php ; https://baud.mori22.com/ja/protocol/midi
- 海外: https://www.snoize.com/MIDIMonitor/ ; https://help.morningstar.io/en/article/midi-monitor-monitoring-your-midi-messages-bga9ps/ ; https://dialogaudio.com/modulationprocessor/jitter_guide.php
- 伝送仕様: https://learn.sparkfun.com/tutorials/midi-tutorial/all?print=1

操作: 時刻ms、status(16進)、データ(10進)をCSV形式で入力。最大2000行、時刻昇順、同時刻は記載順。独立DIN出力1〜4、ch循環割当、Running Statusの有無、警告閾値を設定。31.25 kbit/s、10bit/byte、320µs/byte、ポート別FIFO、同一status連続時のみ省略。単一ポートとの比較、Note On別の遅れ、全行CSV。初期自作例: 単一RSなし最大6.720ms、単一RSあり5.120ms、2ポートRSあり2.840ms、3ms超過5/5→0/5。受信機の処理・実発音・USB・SysEx・System Real Time・実機接続・音色制御の意味は評価外。実機の性能は保証しない。

検証: node test.cjs — 500生成ケースをバイト逐次FIFOと照合、固定16件合格。python test_browser.py — Chromium HTML直接読込、入力変更、1ポート、CSV実ダウンロード、不正入力、リセット、RS切替、390px幅、JS例外/外部HTTP要求0を確認。他ブラウザ・実機は未検証。既存915ディレクトリ名と関連README6件を確認。CC Step BudgetはCC間引き、CC Overlapは割当競合、VoiceFenceは同音衝突、MIDI CutStateは境界状態、今回は物理伝送の遅れ。全既存コード照合は未実施。追加課金・音源取得・個人情報収集なし。
