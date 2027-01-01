# Metric Route — テンポ変調経路
2027-01-01 / MVP 1.0 / index.html をブラウザで開く。

## 対象・市場・差別化仮説
ドラマー、変拍子を扱う作曲家、リズム指導者。日本のドラマガWeb（https://drumsmagazine.jp/notes/term-metric-modulation/ ）はメトリック・モジュレーションを解説し、KHUFRUDAMO NOTES（https://khufrudamonotes.com/metric-modulation ）は計算フォームを提供。海外のMetric Modulator（https://apps.apple.com/gh/app/metric-modulator/id6784495165 ）は変調・ポリリズム練習を提供し、Metronome Beats（https://stonekick.com/metronome.html?region=japan ）は公式サイトで1,000万超ダウンロードと公表。関連需要の傍証であり、このアプリの需要・市場規模・収益性は未測定。2027-01-01確認。
差別化仮説：単発の変調計算ではなく、許可した細分比・BPM範囲・最大切替数を固定し、目標BPMへの最短経路を厳密に探索する。専用ブランチ925項目名と関連README10件を確認。Pulse Handoffは単一切替の丸め誤差検査、Tempozakaは練習計画、Metric Routeは複数切替の探索。全コード・競合全機能は未調査。

## 機能とモデル
整数30〜300 BPMの開始・目標・上下限、1〜5の等分数の比率を最大20組、0〜6切替。旧p等分→新q等分ならBPM×p/q。既約分数を状態とする幅優先探索で最少切替数を得る。同数解は入力順による1件を返す。初期例80→120→180→135、3切替。2切替では到達不能。全経路の拍クリック、個別接続の共通細分クリック、CSV出力。全経路は各テンポ4拍で、個別接続は前後各4拍。整数入力のみ。難度・演奏可能性・譜面の拍子やDAW互換性は評価しない。音声は合成クリックのみ、外部通信・録音・登録なし。

## 検証
`node test.cjs` 329件合格（324条件を独立した全経路列挙と比較、固定・異常・クリック時刻5件）。`python browser_test.py` はシステムChromiumでHTML直接挿入、初期経路・無解・入力変更・リセット・全経路と個別試聴の開始停止・CSV実ダウンロード・390px幅・JS例外とHTTP要求なしを確認。Playwright同梱ブラウザ欠如をシステムChromiumで回避。実聴・他ブラウザ・教育効果は未検証。
