# ChordWitness — ショートカット衝突監査
2026-11-30 / MVP. `index.html` をブラウザで開くだけ。依存ライブラリ・通信・登録・永続保存なし。入力に個人情報や秘密情報を含めないこと。

## 対象・選定理由
Webアプリ、エディタ拡張、ゲームのキーマップ設計者・QA担当者。国内向けMDNはキーボード操作の重要性を説明し、VS Codeでは状態条件付きキー割当や衝突診断が実装されている。需要の兆候であり、市場規模・購入意向は未確認。
- 国内向け: https://developer.mozilla.org/ja/docs/Web/Accessibility/Guides/Accessible_web_applications_and_widgets
- 海外: https://code.visualstudio.com/api/references/when-clause-contexts / https://code.visualstudio.com/docs/configure/keybindings
- 競合: https://toolsorcerer.com/keyboard_shortcut_checker （完全一致・接頭辞・コンテキスト・OS注意） / https://tweaknook.com/tools/hotkeyradar/ （OS・ブラウザ・既存割当の検査）

## 差別化仮説
単なる重複検査でなく、真偽フラグの全組合せから成立可能な状態を選び、旧版・新版で衝突が増減する具体的な状態を抽出。既存ペアの衝突範囲拡大も検出し、確認ボタンで再現条件と有効割当を表示する。変更レビュー向け。既存343ディレクトリ名および keyboard shortcut / keybinding / ChordWitness のコミット検索を確認（検索0件）。全既存コードの非重複は未保証。

## 使い方・制限
最大8フラグ、各80割当。`ID ; Ctrl+K Ctrl+C ; editor & !modal | terminal` のように記入。`*` は常に真、& は | より優先、括弧なし。状態制約は両版共通。IDは一意。キーは論理名、修飾キー順を正規化。衝突識別子はIDペア・種類・キー列。キー列が変われば旧衝突の解消と新衝突の追加として扱う。状態数はペアごとの合計（ユニークな画面状態数ではない）。JSONの状態整数は flags 配列のビット位置に対応。優先順位、実イベント、OS予約、タイムアウト、完全なVS Code構文、アクセシビリティ適合性は未対応。実ユーザー検証なし。

## テスト結果
`node test.cjs` : 独立真理値表512ケース全合格、固定・境界検査合格、80割当/256状態/3,160ペア検査合格。
`python test_browser.py` : Chromium + Playwrightで再現状態、JSON実ダウンロード、前後交換、入力時結果無効化、不正入力、HTML非実行、390px幅、外部HTTP要求0・JS例外0を確認。環境のfile://制限のため同一HTMLのインライン読み込み。サンプルは成立6状態、衝突ペア1→3、追加4ペア状態、解消0。
