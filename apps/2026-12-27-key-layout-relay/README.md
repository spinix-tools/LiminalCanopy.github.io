# Key Layout Relay — 配列移行監査
2026-12-27 / MVP 1.0。index.htmlをブラウザで開く。登録・外部通信・外部ライブラリ・キー監視なし。

## 対象・市場・差別化
多言語Webアプリ開発者、QA、キーマップ設計者。日本ではアーキサイトとエレコムがJIS/USの物理・論理配列差を解説。海外ではJetBrainsが配列差によるショートカット問題、MDNがkey/codeの違いを説明。Keycodesは実イベント表示、HotkeyRadarは競合検査を提供。需要の定性的傍証であり市場規模・支払意思は未検証。
- 国内: https://archisite.co.jp/pick-up/key-layout/ ; https://www.elecom.co.jp/pickup/contents/00056/basic10/
- 海外: https://developer.mozilla.org/en-US/docs/Web/API/Keyboard_API ; https://www.jetbrains.com/help/webstorm/keyboard-shortcuts-troubleshooting.html
- 競合: https://github.com/komed3/keycodes ; https://tweaknook.com/tools/hotkeyradar/
- 差別化仮説: 実イベントの採取や競合検査ではなく、2配列の明示的な対応表から同じ設定の移行前後の物理候補、文字変化、Shift変更を許した文字維持候補を一括算出。競合の全機能は未調査。
- 重複: 専用ブランチ800項目の名称、関連README8件を確認。KeyScopeはアプリ・モードの競合検査で物理配列を対象外としている。KeyFrontier/KeyPrism/KeyDeltaはデータ照合。全コードの網羅比較は未実施。

## 操作・制約
各配列最大200行、設定最大200行。タブ区切りで編集、監査、配列交換、JSON出力。サンプルUS/JISは部分表。Ctrl/Alt/Metaによる文字変化なしと仮定し、Shiftのみ対応表でモデル化。候補なしは入力表の範囲内。IME・AltGraph・CapsLock・OS予約・実機挙動・連続打鍵・競合・自動設定変更は対象外。文字維持候補は実行可能性や同じ操作を保証しない。個人情報を入力する必要なし。

## テスト
node test.cjs: 14/14合格（固定・不正・200/201境界）。python browser_test.py: システムChromiumでHTML直接読み込み、初期6行、交換、入力変更で旧結果無効化、不正入力、初期化、JSON実ダウンロード・6件照合、390px幅、例外・HTTP要求なしを確認。実機配列、他ブラウザ、file URL、最大設定での描画負荷、商業性は未検証。
