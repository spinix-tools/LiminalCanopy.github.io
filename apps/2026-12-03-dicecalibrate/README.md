# DiceCalibrate / ダイスの逆設計
2026-12-03 — ゲーム試作向け・依存ライブラリ不要。index.html をブラウザで開く。

## ターゲット・選定理由
同人ボードゲーム・TRPGの設計者、確率の教材を作る教師。日本のゲームマーケット2025春は延べ27,000人・1,187出展団体、海外のSPIEL Essen 2025は220,000人・948出展者。設計者への接点があるが、アプリ需要・支払意向の実測ではない。
- 国内: https://tgiw.info/2025/05/gm2025s-report1.html
- 海外: https://www.spielwarenmesse-group.com/en/latest/press/detail/spiel-essen-worlds-largest-game-fair-breaks-visitor-record-after-four-sold-out-days/
- 競合 AnyDice: https://www.anydice.com/docs/dice/ （任意ダイスの確率計算）
- 競合 LuckPicker: https://luckpicker.com/custom-dice-builder/ （面・重み指定、確率表示）

## 差別化仮説・実装
確率の順計算ではなく、最大8件の目標成功率（2個の出目の合計≧下限）から6面の数字を逆算。固定面を保持し、重み付き絶対誤差を最小化、同点なら変更面数を最小化。0〜9の面の多重集合を最大5,005件列挙し、元の面をできるだけ保持して復元。提案反映・分布表示・JSON保存。独立な等確率の面を仮定。UIは日本語。物理的偏り、ゲームの面白さ、収益性は未検証。賭博用途ではなくゲーム試作・教育用。

## テスト結果
node test.cjs: 独立した順序付き全探索200/200、境界2/2、不正入力6/6。python test_browser.py: Chromiumで初期値、JSON保存、反映、変更時の無効化、不正入力、リセット、5,005候補、390px幅、JS例外・外部要求0件を確認（set_content）。初回のリセット不具合を修正し再試験合格。
サンプル: 固定面1・6を保持し、1,2,3,4,5,6 → 1,5,7,4,5,6。加重平均絶対誤差13.75 → 1.11ポイント。2面変更。架空条件。

## 重複・制約
会話内の既存案と目的が異なる。GitHubコミット検索 dice / ダイス / probability は0件、appsディレクトリの取得は非対応。全アプリの照合は未実施。外部API・有料サービス・個人情報収集なし。
