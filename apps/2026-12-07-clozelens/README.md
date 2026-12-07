# ClozeLens — 穴埋めカード監査
2026-12-07 / v1.0 / Local-first MVP

## 対象・選定理由
Anki利用者、語学・資格試験の学習者、教材作成者。穴埋め番号ごとの表面を検査し、隠した答えが別の可視部分に残る候補を発見する。国内のWeAnkiや日本語Anki解説、海外のカード品質監査・穴埋め作成ツールは需要の存在を示唆するが、規模・支払意思は未検証。

## 競合と差別化仮説（2026-12-07調査）
- [WeAnki](https://www.weanki.com/ja/guides/cloze-notes/): 穴埋め作成・暗記。
- [日本語Anki解説](https://moritayugo.com/anki-howto-cloze/): 複数穴・ヒントの作成。
- [Anki公式マニュアル](https://github.com/ankitects/anki/blob/main/docs-site/manual/editing.mdx): 穴埋め構文。標準機能が対応する入れ子・複数番号は本MVPでは非対応。
- [2anki](https://2anki.net/documentation/cards/overlapping-cloze/): 連続・重複穴埋め生成。
- [Claude AI Flashcard Auditor](https://ankiweb.net/shared/info/1725558463): AIによる一般的なカード品質監査。
ClozeLensは外部AI・登録不要で、学習前にカード単位の文字列一致候補と根拠（文脈/ヒント）を一括表示する。競合の全機能は未調査。検索したcloze/Anki/flashcard/穴埋めのリポジトリコミットと本会話の先行作品には直接重複なし。apps一覧は取得不可。

## 操作
index.htmlをブラウザで開く。1行1ノートとして `{{c1::答え::ヒント}}` を入力し検査、カード選択、JSON保存。例: `{{c1::東京}}は東京にある`。同番号の穴は同時に隠す。別番号は答えを表示。入力変更で旧結果を無効化。100行・各30穴・30,000文字まで。個人情報・秘密情報は入力しないこと。通信・外部API・自動保存なし。

## 検証と限界
- `node test.cjs`: 固定10、不正13、生成256ケース合格。生成ケースは隠し番号の全256配置を独立した連続区間計数と照合。初回テストの期待値1件を修正（部分一致により両カードで検出される）。
- `python test_browser.py`: Playwright + Chromiumで初期5カード/4要確認/4候補、カード選択、JSONダウンロード、旧結果無効化、入力エラー、HTML文字列の非実行、リセット、390px幅、JS例外・HTTP要求なしを確認。環境制限によりfile URLは拒否されたため同一HTMLをset_contentで検証。
- NFKC・小文字化・空白統一後の部分一致。候補数は答え×可視連続区間（またはヒント）の組数で出現回数ではない。短い文字列や意図したヒントは誤検出し得る。隠し箇所をまたぐ一致は除外。意味的な手がかり・読み・活用・HTML表示・Anki独自テンプレート・APKG・カード間の時間的影響は未対応。学習効果、最大負荷、他ブラウザ、実Ankiとの一致、需要規模は未検証。
