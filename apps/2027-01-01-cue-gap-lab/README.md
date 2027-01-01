# Cue Gap Lab — 暗譜の途中再開練習
2027-01-01 / MVP v1.0

## 使い方・対象
演奏家、ピアノ教室、音大生向け。index.htmlをブラウザで開き、演奏順に2〜24地点の小節番号と自分用の目印を入力。各地点から直接開始する課題と、一つ前から助走する課題を同数、ランダムな順で試す。楽譜を閉じ、同じ長さの演奏区間を自己評価し、地点別の成功率差を確認。最大460試行、JSON書き出し対応。記録はページ内のみ、再読み込みで消える。

## 選定理由・市場
日本：PianoPathは苦手箇所の記録と進捗管理 (https://pianopath.app/)。海外：AnyScoreはループ練習と演奏精度分析 (https://anyscore.app/)、MusicTrainerProは暗譜チャンクと復習キュー (https://play.google.com/store/apps/details?id=pro.musictrainer.musictrainerpro)。関連練習市場の規模の参考：MetronautはGoogle Playで10万以上のダウンロード表示 (https://play.google.com/store/apps/details?id=com.antescofo.metronaut)。いずれも2027-01-01調査。暗譜の途中再開という需要そのものの規模は未検証。演奏記憶の研究背景：Chaffin et al., Performing from Memory, 2015 (https://doi.org/10.1093/oxfordhb/9780198722946.013.34)。
差別化仮説：同一地点で直接開始と助走ありの成功率を分け、練習量の偏りを抑えた比較をできるようにする。楽曲・音源の提供、録音、MIDI、クラウド、APIは不要。無料の教室用ミニツールとして配布可能。

## テスト
node test.cjs：309/309合格（300生成セッションで各セルの試行数、最少試行セルの選択、全試行完了を確認、固定9件）。python browser_test.py：Chromiumで初期表示、保留、両条件、得点差、完了、JSONダウンロード、不正入力、390px横溢れなし、JS例外・HTTP通信なしを確認。PythonテストにはPlaywrightと/usr/bin/chromiumが必要。

## 制約
自己評価であり演奏精度や記憶の因果診断ではない。助走距離、疲労、順序効果、実際の演奏時間は統制しない。実演者による評価・他ブラウザ・市場規模は未検証。直近の会話の案とは異なるが、GitHub apps一覧取得失敗（連携エラー・直接DNS失敗）のため全既存案の網羅確認は未実施。著作権保護楽曲・録音の取得・収録なし。個人情報収集・外部送信なし。
