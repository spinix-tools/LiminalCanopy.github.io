# Swing Hinge — スウィングのテンポ移植
2027-01-02 / MVP 1.0。index.html をブラウザで開く。登録・通信・外部依存なし。

## 対象・市場・差別化仮説
DTM制作者、ドラマー、ジャズ教育者。テンポ変更時に裏拍の固定遅延(ms)と固定長短比のどちらが観測に適合するかを比較する。国内ではSleepfreaksのStudio Oneスウィング解説、OTO×NOMAのクオンタイズ解説、海外ではAbleton Groove PoolとSwing Timing Calculatorが関連競合。Complete Rhythm TrainerはGoogle Playで50万+ダウンロード（調査時表示、周辺市場の指標）。ジャズ研究ではテンポに応じてスウィング比率が変化する例が報告されている。単一テンポの換算ではなく複数テンポの観測から2モデルを比較し、1行除外交差検証と外挿警告を提供する点が差別化仮説。実需・収益性・競合全機能は未検証。
- https://sleepfreaks-dtm.com/for-advance-studioone/swing-studioone/
- https://kensukeinage.com/midi_basic_quantize/
- https://www.ableton.com/en/manual/using-grooves/
- https://musictempofinder.com/swing-timing-calculator/
- https://play.google.com/store/apps/details?gl=us&hl=en&id=com.binaryguilt.completerhythmtrainer
- https://www.nature.com/articles/s41598-019-55981-3

## 操作とモデル
3〜64行、異なるBPMが3種類以上、40〜300 BPM、8分/16分ペア。ストレートからの符号付き遅れd(ms)を入力。ペア長T=60000/(BPM×分割係数)、固定msはd=a、固定比率はd=kT。両者を等重み最小二乗で推定し、全行適合と1行除外交差検証のRMSEを比較する。裏拍位置=0.5+d/T、0〜1の開区間外は試聴不可。観測・予測表、合成クリック試聴、CSV。初期架空データでは交差検証RMSE 22.61/10.48ms、240 BPMの予測65.00/32.74ms。行単位の除外は同一BPMの反復をまとめて除外する検証ではない。演奏の良さや因果、普遍的なテンポ依存性は推定しない。音源・MIDI入力、DAW連携なし。

## 検証・重複確認
node test.cjs: 808アサーション合格（200生成条件×4、異常・境界8）。システムChromium/Playwrightで390px幅、初期値、再生開始・停止、CSV実ダウンロード、編集時の無効化、発音順序違反の再生禁止、異常入力、初期化、横溢れ・JS例外・外部HTTPなしを確認（HTML直接注入）。標準Playwrightブラウザが未導入のためシステムChromiumを使用。実聴、他ブラウザ、実演データ、実DAWは未検証。専用ブランチ936項目名、関連README7件を確認。Pocket Guardは楽器間制約、Offset Atlasは聴覚弁別、Grid Forkはグリッド判定であり本作はテンポ間のモデル比較。全既存ソース照合ではない。保護楽曲・録音・個人情報・有料APIなし。
