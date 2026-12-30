# Ramp Gauge — テンポ曲線のMIDI近似
2026-12-30 / MVP v1.0 / index.html をブラウザで開く。外部依存・登録・通信・録音なし。

## 対象・選定理由・差別化仮説
DTM制作者、劇伴作曲家、テンポマップを別DAWへ移すユーザー。国内のMapTempoはマーカーノートからテンポマップを生成し、Piapro StudioはMIDIのテンポ読み込みを提供。海外のCakewalkはテンポのみのMIDI入出力、CMUSEは曲線編集とメトロノームを提供。関連需要の傍証であり、市場規模・収益性・競合全機能は未検証。差別化は、拍位置に対して線形なBPM曲線を指定し、許容時刻誤差に収まる最少の等分区間数を探索すること。区間始点BPM方式との比較、誤差の最大位置、MIDI/CSV出力を統合する。
- 国内: https://www.vector.co.jp/soft/winnt/art/se522653.html ; https://sonicwire.com/download/pps-manual/2510_ppsnt2/ja/ppsnt2_manual-ja.html?PageID=quickguide3
- 海外: https://legacy.cakewalk.com/Documentation?help=NewFeatures.26.html&language=3&product=CakewalkSonar ; https://www.cmuse.org/tempo-map-builder/
- 重複: 専用ブランチ869項目名と関連README5件を確認。譜めくり案はTurnWindow等の既存名との重複懸念で棄却。Pulse Handoffは単一テンポ切替、Cue Tempo Bridgeは映像キューに固定BPMを割り当て、Tempozakaは練習用。本作は連続テンポの離散化。全ソース比較は未実施。

## 操作・モデル
30〜300 BPM、1〜256四分音符拍、許容0.01〜1000 ms、最大1〜256区間。BPM(x)=a+(b-a)x/B。理想時刻は60/BPMの積分。480 PPQでほぼ等分した各区間の平均秒/拍を整数µs/拍に丸める。時刻誤差の極値は端点と誤差微分ゼロの点で評価。最少区間数はこの等分・時間一致モデル内のみ。未達時は探索内の最小最大誤差案を出す。終端BPMイベントを追加したSMF形式0（ノートなし）とCSVを保存できる。初期例60→150 BPM・32拍・5msで34区間（35イベント）、最大誤差4.975ms、同区間数の始点方式285.262ms、終端誤差+0.000203ms。DAW独自補間・輸入処理、任意曲線、実演・聴感は未検証。保護楽曲・録音不使用。

## 検証
`node test.cjs`：343ケース合格（120条件×2方式の密サンプル検算、100探索検査、固定・異常・SMFデコード3ケース）。`python browser-test.py`：ChromiumでHTML直接注入、MIDI/CSV実ダウンロード、未達、旧結果無効化、異常入力、初期化、390px横溢れなし、JS例外・HTTP通信なしを確認。初回リセットの名前衝突を修正し再試験合格。他ブラウザ・DAW実機未検証。
