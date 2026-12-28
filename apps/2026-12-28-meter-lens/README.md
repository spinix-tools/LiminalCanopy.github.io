# Meter Lens — 拍節レンズ / MVP v1.0
2026-12-28。`index.html` をブラウザで開く。外部依存、登録、通信、録音、追加課金なし。

## 対象・市場・差別化仮説
作曲・編曲者、変拍子を学ぶ演奏者、音楽理論の指導者。国内のDorico日本語マニュアルは拍節構造による連桁とタイの調整を説明し、Rhythm Academiaは90パターンの練習を提供。海外のDoricoとMuseScoreは加算拍子・グループ化を既に扱う。差別化は同一の発音・休止列に対して2/3の全グループ候補を列挙し、厳格な境界分割でのタイ数・記号数とアクセント試聴を並べる独立ツール。独占性、市場規模、利用意向、支払意思は未検証。
- 国内: https://www.steinberg.help/r/dorico-pro/6.2/ja/dorico/topics/notation_reference/notation_reference_note_rest_grouping/notation_reference_note_rest_grouping_c.html
- 国内: https://sinqwell.net/rhythm-academia/
- 海外: https://www.steinberg.help/r/dorico-se/6.2/en/dorico/topics/notation_reference/notation_reference_beaming/notation_reference_beaming_according_to_meter_c.html
- 海外: https://musescore.org/en/handbook/2/time-signatures

## 操作・制約
16分音符=1、正数は発音、負数は休止。絶対値合計4〜32の偶数。8分音符2個または3個のグループを全列挙し、各境界で分割、1/2/3/4/6単位の記号で最少個数に分解。タイ数→総記号数で整列（同順位あり）。原発音列と拍アクセントを合成音で2小節試聴、JSON出力。一般的浄書規則そのものではなく、単声・単小節・連符なしの比較モデル。少ないタイが音楽的に優れるとは限らない。既存曲・録音は使用しない。

## テスト・重複確認
Node.js v22: 7,554ケース合格（15拍子の列挙数を組合せ式で照合、各分割と符号で発音/休止の長さ・順序・タイ・境界を検査、記号数6ケース、不正入力7ケース）。Chromium: HTML直接挿入、初期3候補、11/8の9候補、390px横溢れなし、WebAudio開始/停止状態、JSON実ダウンロード、変更時の無効化、不正入力、JS例外/HTTP通信なし。実際の聴感・音声遅延、他ブラウザ未検証。
専用ブランチ826項目の名称と関連README11件を確認。Score Route（演奏順照合）、CueRest/TurnRest（譜めくり）、DIN Lane Budget（MIDI遅延）などとは異なる。全コード比較は未実施。
