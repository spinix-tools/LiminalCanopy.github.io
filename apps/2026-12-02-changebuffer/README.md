# ChangeBuffer / 早替え人員計画
2026-12-02 · MVP · `index.html` を開く（依存なし、登録・通信・個人情報不要）。

## 対象・選定理由・差別化仮説
小劇場、学生演劇、ダンス公演の衣裳担当・舞台監督。国内の劇団四季は衣裳部門の人員配置を職務として紹介し、Stage Organizerは衣裳変更・舞台動線を記録する。海外のChangePlotは時間窓・作業手順、CueWardrobeは担当者と場所の重複検査、ToolSorcererは時間余裕の計算を提供する。需要の間接証拠であり市場規模・支払意思は未検証。本作は担当者を割り振る前に、開始時間を動かして必要最少人数を求めることに限定する。既存製品の全機能・独自性は未確認。
- 日本: https://www.shiki.jp/group/recruit/staff/staff_voice/a-staff_05.html / https://apps.apple.com/jp/app/stage-organizer/id6808857928
- 海外: https://apps.apple.com/dk/app/changeplot-wardrobe/id6791619422 / https://apps.apple.com/no/app/cuewardrobe-quick-changes/id6801976937 / https://toolsorcerer.com/costume_change_planner
- 重複確認: 専用ブランチの379ディレクトリ名と関連4 README。CUE-MORIは進行表と遅延比較、CueRestは譜めくり、CueSlack/CueBudgetは字幕。本作は早替えの資源容量最小化。全ソース照合は未実施。

## モデル・使い方
1〜8作業、開始・期限・所要時間は5秒刻み（最大300秒）、各1〜4人、場所0〜3。余裕を全期限から差し引く。時間窓・同一場所の排他・同時必要人数を守る非中断作業を探索。人数の下界から順に、候補開始が少ない作業を先に全探索。100,000ノードを超えたら未確定と表示し、不可能とは断定しない。タイムライン、人数負荷、JSON、印刷。スタッフは均質と仮定し、移動・役者重複・技能・休憩・安全性は対象外。実際のリハーサルで確認すること。

## テスト
`node test.cjs`: 独立全列挙300/300、固定例・不正入力・探索上限を検証。標準例は最少2人、同一場所競合例は成立不能。`python test_browser.py`: ChromiumでHTMLを直接読み込み、例切替・余裕変更・旧結果無効化・不正入力・JSON保存・390px横幅を検証。JS例外・外部HTTP要求0件。実公演、file URL直接起動、商業性は未検証。
