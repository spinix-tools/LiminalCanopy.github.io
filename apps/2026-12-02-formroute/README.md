# FormRoute / フォーム送信差分 v1.0
2026-12-02。index.html をブラウザで開く（登録・依存ライブラリ不要）。架空のテスト値だけを使用する。

## 対象・選定理由・市場
Web制作会社、フロントエンド開発者、QA担当、フォーム改修担当。disabled、同名チェックボックス、押した送信ボタンなどにより、画面が似ていても送信項目は変化する。日本語MDNはFormDataのsubmitterと送信対象、form属性を解説。海外にはHTMLフォームの可視化・検査ツールがある。需要の間接証拠であり市場規模・検索量・有料需要は未検証。
- 日本語資料: https://developer.mozilla.org/ja/docs/Web/API/FormData/FormData
- 日本語資料: https://developer.mozilla.org/ja/docs/Web/HTML/Reference/Attributes/form
- 海外競合: https://russmaxdesign.github.io/html-form-submission-visualiser/ （単一フォームの可視化）
- 海外競合: https://tools.devbrickstech.com/tools/html-form-field-name-inventory （名前の棚卸し）
- 海外競合: https://formward.eu/tools/html-form-tester （単一HTMLの送信検査）
差別化仮説: 改修前後の構造化シナリオを実ブラウザのFormDataで生成し、同名キーの複数値と順序を失わず差分化。既存の単体検査を補完する回帰試験用途。競合全機能・独占性は未確認。専用ブランチ381件の名称と関連READMEを確認。先行候補の壁紙裁断はRepeatCut/RepeatStash/PhaseCutとの重複を確認し不採用。FormRouteの明白な重複は確認範囲でなし（全ソース精査なし）。

## 操作・制限
前後のJSONにrows（最大100行、[type,name,value,disabled,checked]）とsubmit（1始まりのボタン行番号またはnull）を指定。text/hidden/checkbox/radio/submit対応。分離したDOMフォームを生成し、FormDataの順序付き文字列ペアを比較。消失・追加・変更・一致、重複、参考URLSearchParams、前後交換、JSON出力。HTML解析、fieldset/select/file、外部フォーム関連付け、検証やイベント、実HTTP、サーバー解釈は対象外。通信・永続保存なし。個人情報・秘密値は入力しない。

## 検証（実行済）
python test_browser.py: Chromium（同一HTMLをset_contentで読み込み）で独立期待値200ケース、ラジオ排他、同名値順序・キー順序、特殊キーと文字列、不正入力5例、サンプル、交換、編集時の旧結果無効化、JSON実ダウンロード、390px表示を確認。JS例外・外部HTTP要求0件。初期例は6→4エントリ、消失1キー、変更2キー、重複1キー。実サーバー・他ブラウザ・直接file URL起動・市場検証は未実施。
