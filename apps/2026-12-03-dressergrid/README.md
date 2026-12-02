# DresserGrid / 早替え配置ラボ
2026-12-03 · MVP · 外部依存なし。index.htmlをブラウザで開く。

## 対象・選定理由
小劇団、学生演劇、ダンス発表会の衣裳・舞台進行担当。国内の東宝舞台は香盤表を用いた衣裳制作と早替りの工夫を紹介し、劇団四季の衣裳チーフは人員配置も担当する。海外では早替え専用の有料アプリやテンプレートが存在する。実務課題の存在を示す間接証拠であり、販売数・市場規模は未調査。
- 国内: https://www.tohostg.co.jp/professional/flow-costume/ / https://cms.shiki.jp/group/recruit/staff/staff_voice/a-staff_05.html
- 海外: [CueWardrobe](https://apps.apple.com/cz/app/cuewardrobe-quick-changes/id6801976937)（担当割当・競合検出）、[ChangePlot](https://apps.apple.com/de/app/changeplot-wardrobe/id6791619422)（時間窓・担当手順）、[StageAgent](https://stageagent.com/resources/templates/quick-change-plot)（配置表）。
- 差別化仮説: 既存の担当割当の検査だけでなく、独立した作業の開始時刻と担当を同時に逆算し、同一能力の担当者の計算上の最少数を厳密に算出。登録不要の日本語Webツールとして、稽古前の人数不足や余裕不足の比較を狙う。競合全機能・支払意思は未確認。
- 重複確認: 専用ブランチ394ディレクトリの名前とCueMori、CueRest、CueBudget、CueSlack、ShiftWeaveのREADMEを確認。costume/dresser/quick change/prop handoffのコミット検索は各0件。全ソースは未照合。CueMoriはイベント遅延波及、本作は独立作業の最少担当人数。

## 機能・制約
1〜12件のID,開始可能秒,終了期限秒,作業秒を入力。全員同一能力・1作業1担当・中断なし・作業同士独立・移動準備控除済みの時間窓を仮定。各作業に同じ追加余裕を加算。部分集合DPで1担当の最早終了時刻を算出し、成立する部分集合への分割DPで最少人数を厳密に求める（O(3^n+n2^n)）。人数不足、単独でも成立不能、ガント図、時刻一覧、JSON保存、印刷。実名不要、外部送信・自動保存なし。人員削減や安全・実演可否の判断には使用しない。出演者の重複、技能、移動、場所、同意、複数人作業等は別途確認。実地稽古・監督者の承認が必要。

## 検証結果
- node test.cjs: 独立全探索240ケース、入力拒否7件、固定2件（最大12作業含む）合格。
- python test_browser.py: Chromiumで同一HTMLの操作、人数不足・単独不成立・不正入力・旧結果無効化、JSON実保存、390px横溢れ、JS例外・外部HTTP要求ゼロを確認。file URLは環境の管理制限で未確認（set_contentで実行）。印刷操作・実稽古・収益性は未検証。
- サンプル6作業: 各5秒余裕で2人、30秒で3人、40秒でA/Bが単独不成立。あくまで入力モデル内の結果。
