# DIN Lane Budget — MIDI 1.0送信負荷の事前計画
2026-12-28 / MVP v1.0. `index.html` をブラウザで開く。単体HTML、依存なし。

## 対象・市場・差別化仮説
ハードウェアシンセ、外部音源、DIN MIDI接続のライブ演奏・DTM制作者。日本語版Cubaseは外部MIDI機器の負荷を軽くするCC削減機能を明記。国内向けDominoはMIDI編集・CCマクロ、海外のAbleton Liveは外部機器へのCC送信、Morningstar MIDI Monitorは実測メッセージ監視を提供。競合の存在は課題の傍証で、市場規模・利用意向・収益性は未測定。
本アプリは実機接続前に、単一DIN線の送信待ちと完了遅延をシミュレートし、CC更新の位相分散と更新頻度を比較する。Note/Clockの許容遅延内で最高の整数Hzを提案する点が差別化仮説。既存825項目名を確認し、VoiceFence、MIDI CutState、TickLens、LagConsensus、テンポ坂、ClockPrefixのREADMEを比較。最初の譜めくり案は既存TurnRest等との重複リスクで棄却。全コード・全競合の網羅比較は未実施。

## 使用法・制約
BPM、和音数、CCレーン数（0〜16）、レーンごとの更新Hz（0〜100）、Note/Clock完了上限を入力し比較。同期・均等位相分散・推奨案を表で確認し、グラフ・全イベントCSVを保存できる。単一DIN、名目0.32 ms/byte、8拍、和音は同一ch、メッセージ単位FIFO、同時刻はClock→Off→On→CC。Running statusはClockで解除されない。モデル内の完了遅延であり実測の発音遅延ではない。リアルタイム割込み、USB、SysEx、OS・機器遅延、演奏表現、8拍以降は対象外。位相分散やHz低下が実際の制御曲線に与える影響は別途確認。ネット通信・MIDI接続・録音・個人情報収集・追加課金なし。既存楽曲を使用しない。

## テスト（実施済み）
Node.jsでHTML内のselfTestを実行し125/125合格（固定5件、候補全探索と送信再計算120条件）。初期例: 80Hz同期 Clock最大10.813ms、同Hz分散4.447ms、推奨72Hz分散2.527ms（上限3ms）。システムChromiumのPlaywright set_contentで初期結果、CSV実ダウンロード3776行、入力変更時の無効化、成立不能、不正入力、自己テスト、390px幅、JS例外0・HTTP要求0を確認。実機・他ブラウザ・上限負荷の網羅検証は未実施。

## 調査資料（2026-12-28）
- https://www.steinberg.help/r/cubase-pro/15.0/ja/cubase_nuendo/topics/midi_processing/midi_processing_thinning_out_controller_data_t.html
- https://takabosoft.com/domino
- https://www.ableton.com/en/manual/live-midi-effect-reference/
- https://help.morningstar.io/en/article/midi-monitor-monitoring-your-midi-messages-bga9ps/
- https://midi.org/about-midi-part-3midi-messages
- https://learn.sparkfun.com/tutorials/midi-tutorial/all?print=1
- https://somascape.org/midi/tech/spec.html
