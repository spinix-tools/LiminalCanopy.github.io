# TimecodeWitness / DF・NDF識別ラボ
2026-12-13 · MVP 1.0 · index.html をブラウザで開く（外部依存なし）。

## 対象・選定理由
映像編集者、放送素材の引継ぎ担当、映像制作講師。日本では Adobe が NTSC 29.97 のシーケンス設定を説明し、国内向け tcCalc は有料電卓で46件の評価（調査時点）。海外には編集リストの検査・修復ツールがある。既存の利用需要を示す間接証拠であり、識別機能の需要規模・支払意思は未検証。
- 日本: https://helpx.adobe.com/jp/premiere/desktop/edit-projects/change-clip-sequence/sequence-settings-reference.html
- 日本: https://apps.apple.com/jp/app/tccalc-timecode-frame-calc/id1144759699
- 国内向け競合: https://pochittools.github.io/timecode/ （尺計算、IN/OUT）
- 海外競合: https://www.edltoolbox.com/guides/validate-and-repair-edl/ （EDL検証・補修）
- 海外競合: https://privtab.com/tools/edl-timeline-checker （EDL/FCPXML、DF混在検査）
- 計数方式参考: https://www.numlino.com/ja/timecode-frame/

## 差別化仮説・操作
方式を指定して変換するのでなく、同一連続素材の独立観測位置（任意原点）とラベルを最大100行入力し、DF/NDF両方式の成立可能性を検査。各行の原点候補区間を交差させ、共通原点、欠番、矛盾を生む2行と区間の隔たりを表示。観測誤差は各行±整数フレーム。区切り記号は意図的に無視する。両立・両方不整合も明示し、JSON出力。無料の検索流入・映像教育を想定。競合の全機能・市場での唯一性は未確認。
サンプルは29.97、3観測、DFのみ両立（原点 -1799）、NDFの原点候補の隔たり18フレーム。対応レートは30000/1001・60000/1001。日付またぎ、速度変化、カット、観測フレームの自動取得、EDL読込、区切りの信頼性判定、真の方式の保証は対象外。観測位置は同じ連続素材・同じ原点で独立に数えたものに限る。登録、外部API、通信、個人情報収集機能なし。

## 重複確認・テスト
専用ブランチ647項目の名称確認、timecode/drop frame/TimecodeWitness のコミット検索各0件。FrameCadenceのREADMEはDF番号を対象外と明記。全ソース比較は未実施。
- node test.cjs: 129600ラベルの順次列挙、独立原点列挙968件、固定5件、異常入力7件に合格。
- python test_browser.py: Chromiumで初期例、全4判定、59.94、JSONダウンロード、旧結果無効化、不正入力、390px幅に合格。ページ例外・外部HTTP要求0。実機編集ソフトとの照合・他ブラウザ未実施。
