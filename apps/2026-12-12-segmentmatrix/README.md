# SegmentMatrix / SMS差込検算 v1.0
2026-12-12。index.html をブラウザーで開く。登録・外部依存・通信・SMS送信なし。架空の非機密・非個人データだけを使う。

## 対象・選定理由
SMS通知の文面を設計するEC・予約システム開発者、翻訳・QA担当。国内のドコモは文字数別の料金、Jicooは定型文の概算料金を案内。海外のVonageも分割課金を説明している。需要の間接証拠であり、市場規模・支払意思は未検証。
- 国内: https://www.docomo.ne.jp/service/sms/charge/ ; https://help.jicoo.com/ja/articles/7155261-smsの送信料金について知りたい
- 海外: https://developer.vonage.com/ja/messaging/sms/guides/concatenation-and-encoding ; https://twiliodeved.github.io/message-segment-calculator/ ; https://sparetext.dev/tools/sms-segment-calculator
- 差別化仮説: 単一の文面・差込値の計数に対し、旧新テンプレートを同一の候補値の直積で比較し、最大通数・上限超過・悪化した具体例・符号化変更を提示する。候補は実際の送信頻度ではない。競合全機能との非重複・独占性は未確認。
- 重複確認: 既存612ディレクトリ名、関連README（SendSplitは水泳、FontBudgetはフォント）、SMS/GSM-7/SegmentMatrixのコミット検索各0件。CSV候補は既存DialectRelayとの近接重複が判明し不採用。全ソース精査は未実施。

## 操作・制限
A/Bに旧新文面、{{key}} に対応する候補値のJSON文字列配列、上限通数を入力。最大6項目、各30候補、全5000組合せ、テンプレート1000 UTF-16単位、展開後3000単位。共通キーは同じ値を使用し、未使用キー・重複候補・不正Unicodeを拒否する。GSM-7基本文字と拡張文字（2単位）、その他はUTF-16単位。160/153、70/67モデルで拡張文字とサロゲートペアを不可分として順序を保った最少分割を行う。空文面の展開結果は0通。グラフェム単位、実際のUCS-2対応、国別・事業者別設定、Smart Encoding、契約料金、配信成功は未検証。全ケースをJSON保存、画面は絞り込み後100件まで。入力は永続保存しない。

## テスト
python test.py（Node.js、Playwright、Chromiumが必要）。固定12例・独立DP400件・監査12アサーション（5000組合せ境界含む）合格。Chromiumでサンプル、絞り込み、詳細、JSON実ダウンロード、入力変更時無効化、異常入力、悪化例、390px幅を確認。JS例外・HTTP要求0件。HTMLをset_contentで検証しfile URL・実SMS・他ブラウザーは未検証。サンプルは4組合せ、最大通数2→1、上限超過2→0、悪化0・改善2・同じ2。
