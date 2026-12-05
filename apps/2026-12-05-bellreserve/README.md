# BellReserve — 欠員時ベル割当監査
2026-12-05 / MVP / 日本語 / 依存なし

## 対象・選定理由
ハンドベルの学校・教会・地域サークルの指導者。練習前に全員の単独欠席への対応を調べ、代役の準備を減らす。
- 日本ハンドベル連盟 FAQ（人数・割振り）: https://www.handbell.jp/faq
- 国内ベルミント（推奨人数不足時の割振り相談の制限）: https://bellmint.com/qa_bellmint
- Handbell Musicians of America（担当の固定・変更）: https://handbellmusicians.org/education/getting-started/
- Bellsheet（割当・衝突・欠席カバー、2026-11-18更新のストア記載）: https://play.google.com/store/apps/details?id=com.bellsheet.app
- Rico's Bell Curve（割当・PDF）: https://apps.apple.com/us/app/ricos-bell-curve/id6772686022
調査日2026-12-05。需要の間接証拠であり、売上・利用者数・検索量は未確認。既存Bellsheetと近接するため、独自性は全単独欠席の厳密な成立監査、通常担当固定、代役人数最小化という組合せの仮説に限る。先行会話の10作品と handbell / bell assignment / ハンドベル のコミット検索で直接重複なし。全既存ソースは未照合。

## 使い方
index.htmlをブラウザで開く。演奏者ID、担当本数・同時発音上限、ベルの通常担当・適格者、同時発音イベントを入力し、全員の欠席を検査。結果JSONを保存できる。入力例は架空。初期結果3/4人、Dのみ不成立（A5に代役資格なし）。

## 方式・限界
各欠席につき残留者の通常担当を固定し、欠席者のベルだけを適格者に再割当。上限制約違反の部分割当を枝刈りし全候補を探索。代役人数、次いで残留者の最大担当本数を最小化。同時発音は独立イベントであり持続音・持ち替え・実演技能・重量はモデル外。複数同時欠席・全員再割当・楽譜自動解析なし。2〜6人、最大12ベル・100イベント、各人最大4ベル。通常割当が不正なら監査を停止。個人名不要、通信・外部API・永続保存なし。

## テスト
- `node test.cjs`：300生成入力・1,050欠席シナリオを独立全列挙と照合、初期例・境界/不正4件・最大入力1件、合格。
- `python test_browser.py`：システムChromium + PlaywrightでHTML直接読込、JSON実保存、変更時無効化、全員対応への変更、不正入力、リセット、390px幅、JS例外・外部HTTP要求0件。合格。file URL直接起動・他ブラウザ・実演は未検証。
