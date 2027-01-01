# Method Duel — 練習法の比較
2027-01-02 / MVP v1.0。index.html をブラウザで開く。登録・通信・録音・外部依存なし。

## 対象・選定理由・差別化仮説
楽器学習者、音楽講師。練習時間だけでは方法ごとの改善差は分からない。国内の島村楽器 音楽日記は練習記録・録音（Google Play 5,000+ DL）、Kasaneは時間集計。海外のModacityは改善プロセス・録音比較、Legatoは練習計画・技能練習（Google Play 5K+ DL）、Andanteは練習記録（米国App Store 3.2K評価）。2027-01-02確認。近い難度の別箇所を組にし、方法割当を無作為化、先行方法を均等化し、同じ練習秒数で前後の自己採点差を比較する点が差別化仮説。市場規模・支払意思・全競合機能は未確認。
- https://www.shimamura.co.jp/p/service/official-apps/karte.html
- https://play.google.com/store/apps/details?hl=ja&id=jp.co.shimamura.app.musicdiarystudent
- https://kasane-app.com/
- https://www.modacity.co/
- https://play.google.com/store/apps/details?hl=en-US&id=com.proximitylabs.legato
- https://apps.apple.com/us/app/andante-music-practice-journal/id1530262372

## 操作・仕様
2/4/6/8組、各15〜300秒。各組のL/Rに難度・長さが近い別箇所を手元で割り当てる。方法A/Bと成功基準を事前に固定。両方を3回ずつ測定してから、割当を表示し練習→3回再測定を各方法で実施。A/BへのL/R割当は組ごとに無作為、先行方法は最初を無作為に選び交互にする。完了組だけ (A後−A前)−(B後−B前) を集計。中断・非表示中のタイマーは組ごと除外。架空データ・JSON出力。点数は成功回数0〜3。練習方法や譜面は入力不要。個人情報の収集・外部API・保護楽曲/録音の取得なし。

## テスト・制約
`node test.cjs`: 917検査合格（400計画、256前後得点組合せ＋256未完了検査、異常4、スキップ1）。Chromium/Playwright: 390px、2組12段階、4タイマーを仮想時間で進行、JSON実保存、入力拒否、組スキップ、途中終了、架空データ、横溢れ・JS例外・HTTP要求なしを確認。実時間の長時間動作、非表示イベント実機、他ブラウザ、実演・学習効果未検証。自己採点、難度差、疲労、順序、同じ箇所の測定反復、方法間の干渉、天井効果が残る。短期改善の探索であり、因果や長期定着を保証しない。先行方法の均等化は全順序効果を除去しない。専用ブランチ935項目名・関連README7件を確認。Recall Gapは再開差、Entry Probeは助走の有無、Reprise Slotsは反復配分、Pair Circuitは遷移被覆。本作は練習法間の前後差比較。全ソース網羅比較は未実施。
