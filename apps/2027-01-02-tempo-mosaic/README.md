# Tempo Mosaic — テンポ再現性テスト
2027-01-02 / MVP 1.0。index.htmlをブラウザで開く。単体HTML、登録・外部通信・依存ライブラリなし。

## 対象・選定理由・差別化仮説
楽器学習者、音楽教室、演奏家。自己最高BPMではなく、同じ短いフレーズを複数速度で再現できるかを検査する。国内のヤマハMETRONOME（日本App Store約1万評価・4.6）やNotchup、海外のTempo Ladder、Metronome Beats（Google Play 1000万以上DL）はテンポ練習の需要の傍証。既存の段階的加速や連続成功による昇級に対し、各速度を各周1回ずつランダム順で検査し、孤立した最高合格と最低速度から連続する合格帯を区別する。競合全機能・市場規模・支払意思・学習効果は未確認。
- https://apps.apple.com/jp/app/metronome-tempo-beat/id1608108325
- https://tsuzukit.com/notchup/index.html
- https://apps.apple.com/us/app/tempo-ladder-music-practice/id6798064084
- https://play.google.com/store/apps/details?gl=US&hl=en&id=com.andymstone.metronome

## 操作・制約
30〜240 BPM、2〜12速度、各2〜6試行、必要成功数、1〜32拍、シードを指定。同一フレーズ・同じ成功基準を維持。4拍カウント後に演奏し自己採点（成功/不成功/未実施）。全予定試行を採点した速度だけ判定。周境界の同速度連続を避ける。架空結果と実試行は明示的に分離、JSON保存。架空例では最高合格110 BPM、連続合格90 BPM。これは測定点の記述であり技能閾値・統計的信頼区間ではない。順序、疲労、学習、主観評価の影響は残る。音声認識・録音・個人情報収集・保護楽曲取得・有料APIなし。自動保存なし。

## 検証・重複監査
node test.cjs: 506ケース合格（500生成条件の順序・集計照合、6異常条件）。python browser_test.py: Chromium HTML直接挿入で架空例、JSON実保存、設定拒否、再生中断・再開、時間経過による採点解禁、未実施、リセット、390px横溢れなし、JS例外・HTTP要求ゼロ。実聴、実演、他ブラウザ、実ファイル遷移、最大負荷は未検証。専用ブランチ945項目名と関連README12件を確認。Tempozakaは漸増練習計画、Recall Gapは再開力、Entry Probeは暗譜の入口、Pulse Recallは拍維持。本作は速度別の反復成績を比較。全ソース網羅比較なし。
