# Voice Tail Budget — シンセ余韻の容量設計
2026-12-28 / MVP 1.0。index.html をブラウザで開く。外部依存・登録・通信・録音なし。

## 対象・選定理由・差別化仮説
DTM制作者、ハードウェアシンセ奏者、音響・電子楽器の学習者。国内KORG minilogueは4ボイス、サウンドハウスは2026-03-02に8ボイスのphase8を紹介。海外Cherry AudioのPentaphonicは長いリリースや持続音に対するポリフォニー設定を説明。EZ Web Audioにはリアルタイムのボイス奪取デモが既に存在する。本作は任意のフレーズに対し、奪取なしで成立する最大リリース時間を逆算し、保持音と余韻の損失を区別して比較する事前設計に特化。需要・収益性・世界初は未証明。
- https://www.korg.live/jp/products/synthesizers/minilogue/index.php
- https://www.soundhouse.co.jp/news/detail?NewsNo=23027
- https://docs.cherryaudio.com/cherry-audio/instruments/pentaphonic/performance-controls
- https://sethbrasile.github.io/ez-web-audio/examples/polysynth.html

## 操作・仕様
開始ms,持続ms,MIDI音高を1行ずつ入力（最大512音、120秒以内）。1〜64ボイス、0〜10000msリリース。半開区間の最大重複を掃引し、単調性を利用した二分探索で奪取なしの最大整数msを求める。0msでも不成立なら明示。奪取はリリース優先または開始順、同時開始は入力順。音ごとの保持・余韻・切断を表示し、制限あり/なしを自作の三角波で試聴、JSON保存。サンプル4ボイス・600msでは必要6、余韻奪取4、保持奪取0、安全最大100ms。100msに変更すると必要3、奪取0。実機固有の閾値、ユニゾン、同音再トリガー、ペダル、残響、音色、MIDIファイルは対象外。試聴は模式的な包絡線であり実機再現ではない。個人情報・秘密は入力不要。

## 検証・重複
node test.cjs: 314ケース合格（乱数300ケースを独立時間刻み走査と照合、最大512音含む）。python test_browser.py: Chromium HTML直接挿入で解析、JSON実ダウンロード、Web Audio開始停止、設定変更、不成立、不正入力、390px表示、JS例外・外部HTTP要求0を確認。実聴、実機、他ブラウザ、実市場は未検証。専用ブランチ828項目の名称と関連README5件を確認。VoiceFenceはMIDI同音衝突監査、本作は発音容量・余韻の逆算。全コードの意味的重複比較は未実施。
