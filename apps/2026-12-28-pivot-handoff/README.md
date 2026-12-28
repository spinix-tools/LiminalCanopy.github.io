# Pivot Handoff — 拍の受け渡し
2026-12-28 / MVP 1.0。index.html をブラウザで開く。登録・録音・外部通信・追加課金なし。

## 対象・市場・差別化仮説
ドラマー、現代音楽・ジャズ奏者、音楽理論指導者。日本のO-TOは同一音価に対応するBPMを計算。海外のCalcophonyはテンポ変換行列・複数段の移行経路、Subdivideは可変テンポのクリック、Metric Modulatorは変拍子・練習機能を提供。需要の傍証であり、市場規模・支払意思は未測定。差別化仮説は固定された二つの整数BPMから、最短共通周期と最小の共通等間隔パルスに必要な細分数を逆算し、旧拍→両拍→新拍の重なりを試聴して受け渡しを練習すること。競合に同等機能がないとは断定しない。
- https://o-to.khufrudamonotes.com/o-to-metric-modulation
- https://calcophony.com/
- https://www.subdivide.app/programmable-metronome
- https://apps.apple.com/jp/app/metric-modulator/id6784495165
専用ブランチ834項目の名称と関連README9件を確認。Meter Lensは拍節と記譜、Pulse Recallは無音での拍維持、Cue Tempo Bridgeは映像同期、Tempozakaは速度練習。全コード比較は未実施。

## 操作・モデル
30〜240の整数BPM a,b、g=gcd(a,b)。最短共通周期60/g秒に旧a/g拍、新b/g拍。旧拍をb/g、新拍をa/g分割すると同じ等間隔パルスになる。細分上限4/8/12、前後1〜4周期、重複1周期、ガイドは全区間/重複のみ/なし。制限超過時は試聴・保存不可。Web Audioで合成クリックを事前予約、JSONにイベント時刻と計算結果を出力。例90→120は旧3拍=新4拍=2秒、共通パルス166.667ms、初期全10秒。最短周期は両拍が同時に開始する前提。小節線、アクセントの音楽的意味、実際の演奏難度、整数以外のBPM、連続的テンポ変化は対象外。ガイドは開始時から位相整合し、音量は控えめだが端末音量に注意。

## 検証
node test.cjs: 5,049ケース合格（30〜240を3刻みの全組合せ5,041、追加8）。独立した整数倍走査とイベント間隔・件数を照合。python test_browser.py: ChromiumでHTML直接挿入、390px表示、再生開始・停止・自然終了、JSON実ダウンロード、不成立・不正値の処理、JS例外・HTTP(S)要求なしを確認。実聴・他ブラウザ・学習効果は未検証。
