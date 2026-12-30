# Tuplet Budget — 分割グリッド設計
2026-12-30 / MVP 1.0. index.html をブラウザで開く。登録・外部依存・外部通信なし。

## 対象・市場・差別化仮説
DTM制作者、採譜・編曲者、複雑なリズムを学ぶ演奏者。国内のOTO×NOMAとSleepfreaksは連符・クオンタイズの解説、海外のAbleton Live 12は連符を含むグリッドと開始・終了位置の補正を提供。既存機能を補完する、許容誤差内での発音順保存と分割数・切替回数の費用比較に特化する。市場規模、支払意思、競合の全機能は未検証。
- https://kensukeinage.com/midi_basic_quantize/
- https://sleepfreaks-dtm.com/cubase-pro-11-beginner/quantize-swing/
- https://www.ableton.com/en/live-manual/12/midi-tools/
- https://www.steinberg.help/r/cubase-pro/15.0/ja/cubase_nuendo/topics/quantizing_midi_audio/quantizing_midi_event_starts_t.html

## 操作・モデル
40〜240 BPM、1〜32拍、最大384発音の昇順時刻msを入力。各拍を1,2,3,4,5,6,7,8,12等分し、拍内の異なるスロットへ発音順を保持して割当。許容誤差内の割当を列挙し分割ごとに二乗誤差最小を採用。動的計画法で分割数の総和＋切替ペナルティ×切替回数を最小化、同費用では二乗誤差最小。同点解は一例。共通グリッドも別に比較。元/最適案の合成クリック試聴、CSV保存。初期例：共通12分割、費用48、拍別2/3/4/3、費用21、最大誤差2ms。分割数は記譜の難度そのものではない。単声・一定テンポ・固定拍境界、拍をまたぐ移動・音高・音長・MIDI入出力・演奏意図推定なし。素材は架空時刻と合成音のみ。

## 検証・重複
node test.cjs：287ケース合格（180割当のビットマスク全列挙、100経路全列挙、固定・異常7）。初回テストは参照計算の反復でタイムアウトし、キャッシュ導入後に合格。python test_browser.py：Chromium HTML直接注入、390px幅、CSV実ダウンロード、音声開始/停止、解なし・不正入力・リセット・旧結果無効化、JS例外・HTTP要求なしを確認。実聴、他ブラウザ、実DAW、最大負荷未検証。専用ブランチ877項目名と関連README11件を確認。Pulse Locksmith（周期位置識別）、Meter Lens（記譜境界）、Offset Atlas（微小時間差耳トレ）、Pulse Handoff（テンポ接続）とは異なる。全コード比較は未実施。追加課金・個人情報収集なし。
