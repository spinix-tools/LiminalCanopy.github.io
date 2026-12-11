# QueryGate — 除外キーワード改訂検査
2026-12-12 / MVP. index.html をブラウザで開き、架空のテスト語句と改訂前後の除外リストを入力する。外部依存・登録・通信・入力の永続保存なし。JSONは明示操作で端末に保存する。

## 対象・市場・差別化仮説
検索広告の運用者、広告代理店、EC担当、QA担当。電通の2026-03-05発表によると2025年の国内インターネット広告費は4兆459億円（前年比110.8%）。これは本アプリの市場規模ではない。国内TAMKOは費用・成果から除外候補の判断を支援し、海外DeepRit・PageUtilは除外キーワードの競合検査を提供する。Optmyzrも検索語句から除外候補を抽出する。競合が多いため、単なる競合検出ではなく、期待する除外・非除外の両方を固定してA/B回帰検査し、Bの既存合格を失わない単一修正を全候補から列挙することに特化。検索流入、改訂前レビューでの反復利用を狙う。利用者数、支払意思、競合の全機能は未検証。
- https://www.dentsu.co.jp/news/release/2026/0305-011003.html
- https://support.google.com/google-ads/answer/2453972?hl=ja-jp
- https://tamko.tam-tam.co.jp/tools/search-terms/guide
- https://deeprit.com/tools/negative-keyword-conflict-checker/
- https://pageutil.com/negative-keyword-conflict-checker/
- https://help.optmyzr.com/en/articles/3075605-negative-keyword-finder-search-user-guide

## モデル
最大200テスト、A/B各100ルール、各16語・240文字。空白で手動分割し小文字化。部分一致は全語の存在（重複回数は無視）、フレーズは連続した同順語列、完全一致は同じ語列。いずれかのルールに一致すれば除外。各Bルールを単独で部分→フレーズ/完全、フレーズ→完全、または削除に変更し、全ケースで再判定。現合格を保持し不合格を1件以上改善する候補を表示。適用はローカル入力のみ。複数同時変更、ルール追加・拡張、最小編集数、Googleの日本語分かち書き、記号・誤字・類似語、階層、正キーワード、入札、実配信は対象外。個人情報・秘密情報・実顧客の検索履歴は入力しない。安全性は指定ケース内に限る。

## テストと重複確認
- node test.cjs: サンプル、独立照合500マッチ/200修正条件、異常7件、最大200×100を合格。初期例はA 7/7、B 5/7、悪化2、修正候補4。候補を2回適用すると7/7に回復。
- python test_browser.py: Chromium実HTML直接読込、フィルタ、修正2回、JSON実ダウンロード、旧結果無効化、不正入力、リセット、390px横溢れなし、JS例外・HTTP(S)要求0。file URLは管理者制限により直接読込で代替。他ブラウザ・実広告は未検証。
- 専用ブランチ613項目名と関連6 READMEを確認。IgnoreGateは.gitignore、WordGuardはパズル校正で別対象。当初の時計姿勢案はRestingRateと重複するため不採用。全ソース比較は未実施。
