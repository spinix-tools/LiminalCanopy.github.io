# Layer Intent — ベロシティ・レイヤー制約設計
2026-12-31 / MVP 1.0

## 対象と選定理由
DTM制作者、サンプラー利用者、電子鍵盤奏者。音源のベロシティ境界をまたぐと音色が変わるため、単なる音量補正でなく希望レイヤーに到達させたい場合がある。日本のPianoteq補正マップ解説、Kontaktゾーン解説、海外のVelPro、EditMIDI、Ableton Samplerを調査。既存製品はカーブ編集・校正・ゾーン定義を提供する。差別化仮説は、希望出力区間から単調な変換を逆算し、成立不能の証拠を返すこと。市場規模・売上・利用者需要の直接検証は未実施。

## 使用方法
index.htmlをブラウザで開く。入力値,希望出力下限,希望出力上限,優先度（省略1）を1行ずつ入力し計算する。成立例・競合例を用意。CSV（0〜127の全対応表）とREAPER JSFXを出力できる。JSFXはREAPERのEffectsフォルダに配置して再スキャンし、音源の前に挿入する。標準MIDIバス0の全チャンネルの正のノートオンvelocityが対象。REAPER実機では未検証。

## 数理モデル
f(0)=0、1<=f(v)<=127、f(v)<=f(v+1)。第一目的は希望区間を外れる条件の優先度合計の最小化、第二目的は全127入力での |f(v)-v| の総和最小化。動的計画法の前段累積最小値で厳密に解く。v_i<=v_j かつ lo_i>hi_j なら両条件は両立不能。単調非減少なので同値化は許す。実際の音量・聴感、鍵盤別・チャンネル別補正、MIDIファイル編集には非対応。

## 検証
node test.cjs: 312/312合格（300小規模全列挙照合、入力異常9、固定3）。成立例5/5、未達優先度0、総変更量37。競合例5/7、未達優先度4、総変更量487。python browser_test.py: Chromiumで両プリセット、異常入力、旧結果無効化、CSV/JSFXダウンロード、390px横溢れなし、JS例外・HTTP通信なしを確認。JSFX実行、他ブラウザ、実音源での効果は未検証。全既存apps一覧は取得失敗、会話内の直近案との比較のみ。

## 参考（2026-12-31確認）
- https://support.minet.jp/portal/ja/kb/articles/pianoteq-keyboard-calibration-assistant
- https://support.minet.jp/portal/ja/kb/articles/kontakt-classic-view
- https://springbeats.com/velpro/
- https://editmidi.com/midi-velocity-curve
- https://www.ableton.com/en/manual/live-instrument-reference/
- https://www.cockos.com/reaper/sdk/js/midi.php

外部ライブラリ・有料API・音声・楽曲データ・個人情報収集なし。入力はブラウザ内のみ。サンプル値は架空。
