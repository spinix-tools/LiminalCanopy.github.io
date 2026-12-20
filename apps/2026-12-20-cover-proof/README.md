# CoverProof — 欠員耐性・育成診断 (2026-12-20)

## 対象・選定理由
小規模製造業、店舗・事務チームの教育担当者。日本商工会議所（2026-09-15）の調査では人手不足企業60.0%、うち48.2%が深刻。米Manufacturing Institute（2026-12-04）は欠員を補うための交差訓練を小規模製造業の事例で紹介。NAM（2026-04-15）は米製造業の年間研修支出を319億ドルと推計。アプリ固有の需要や売上を示すものではない。
- https://www.jcci.or.jp/news/research/2026/0915140001.html
- https://themanufacturinginstitute.org/effective-training-isnt-out-of-reach-for-small-manufacturers/
- https://nam.org/manufacturers-invest-billions-in-workforce-training/

## 差別化仮説
国内スキルナビは欠員時の配置デモ、海外AG5はスキル不足と育成計画、JforF Toolsは欠員・バックアップ容量検査を提供。競合が存在するため新規性は限定的。本作は同時枠の二重割当を禁止し、全1人または全2人欠員シナリオに対して、未習得1セルの追加効果を厳密に比較し、仮適用を繰り返せる。登録不要の教育計画補助として検索流入を狙う仮説。742ディレクトリ名と関連5 READMEを確認、全ソース比較・利用需要・支払意思は未検証。
- https://www.101s.co.jp/matrix-lp-skillnavi/
- https://docs.ag5.com/skills/skill-planning
- https://tools.jforf.pro/en/tools/skills-coverage-matrix/

## 操作・制約
index.htmlをブラウザで開く。2〜10人、1〜8同時担当枠、欠員1〜2人（人数未満）を選び、資格の有無をチェック。最大二部マッチングで各人最大1枠を割当。候補は最悪充足数、全枠成立件数、全シナリオ合計充足数の順に最大化。同点はID順。上位10案を表示し、全候補はJSON保存。各欠員組合せは等重みで、確率ではない。複数技能の組合せ最適化、教育時間・費用、実際の資格、労務制約は未対応。匿名の固定IDのみ、外部API・通信・登録・永続保存なし。

## テスト
`node test.cjs`: 独立全列挙との照合1,445シナリオ、育成候補1,249件、境界・入力5件合格。最大45欠員ケース。`python test_browser.py`: ChromiumのHTML直接挿入で初期表示、仮適用、JSON実ダウンロード、変更時無効化、人数変更、リセット、390px幅を確認。JS例外・外部HTTP要求なし。初期例は6人4枠・2人欠員で全枠成立5/15、最悪2/4。P5→枠3追加後は11/15、最悪3/4。実業務、他ブラウザ、ファイル直接起動は未検証。
