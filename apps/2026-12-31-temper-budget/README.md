# Temper Budget — 固定音律の誤差予算

2026-12-31 / MVP. `index.html` をブラウザで開く。登録・外部通信・音源素材不要。

**対象・選定理由:** 微分音制作、固定音律のシンセ設定、音楽理論教育。国内の音律比較ツールとAbleton日本語版、海外のScala、Temperament Generator、Irregular Tuning Makerは音律設計・比較の用途を示す。市場規模・支払意思は未確認。差別化仮説は、任意の音程要求に対して最大cent誤差を最小化し、許容値が成立しない場合は矛盾閉路を示し、Scala形式で出力すること。競合の全機能を網羅していない。
- https://browser-kitty.com/tools/tuning-compare/
- https://www.ableton.com/ja/packs/microtuner/
- https://www.huygens-fokker.org/scala/
- https://zurek-jiri.github.io/temperament-generator/
- https://github.com/tiltbyrne/Irregular-Tuning-Maker

**操作・モデル:** 1〜200行の開始音,終了音,比率またはcent（上行・1オクターブ未満）。C固定、各偏差±0〜45 cent、オクターブ2:1、異名同音。要求 r に対し平均律との差 d を求め、|x_v-x_u-d| ≤ e を2本の差分制約へ変換する。Bellman-Fordで実行可能性を検査し、最大誤差eを45回二分探索する。浮動小数の許容1e-10、解には1e-7 centの余裕。負閉路は要求と偏差上限の矛盾を示す（最小の矛盾集合ではない）。同点解の二次最適化なし。比較試聴は三角波の合成音。SCLはC相対の12音階で、DAW側の基準鍵・基準周波数設定が必要。初期例は純正長3度3個で最大誤差13.686286 cent、許容5 centは不成立。五度圏は1.955001 cent。C中心4音程は0 cent（偏差上限30）。

**検証:** `node test.cjs` — 700生成ケース（500独立解析解比較、200既知可解グラフ）と12固定検査合格、閉路証明・偏差上限・出力形式を確認。`python browser_test.py` — Chromium 390pxのHTML直接注入、プリセット・許容値変更・不正入力・旧結果無効化・SCL/CSV実ダウンロード・AudioContext開始停止、横溢れ・JS例外・外部HTTP要求なし。実聴、DAW取込、他ブラウザ、学習効果、最大入力負荷は未検証。

**重複・制約:** 専用ブランチ898項目名と関連README8件を確認。Comma Ledgerは和音ごとに根音を動かすが本作は固定12音の同時成立を検査する。全コード比較は未実施。動的調律、音色・非調和性、聴感評価、音律自動認識なし。追加有料API、個人情報収集、保護楽曲・録音なし。
