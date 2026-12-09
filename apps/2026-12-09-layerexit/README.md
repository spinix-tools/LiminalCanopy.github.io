# LayerExit / レイヤー帰還検査 v1.0
2026-12-09。単体HTML・登録不要。index.html をブラウザで開く。

## ターゲット・市場・選定理由
自作キーボード愛好家、QMK/VIA利用者、キット開発者。日本のメーカー資料や2026年のVIAレイヤー可視化事例が設定需要を示す。海外のQMK公式文書はレイヤーから戻れなくなる問題を明記。既存の編集・可視化製品と併用する事前検査を選定。利用者数・市場規模・支払意思は未検証。
- 国内: https://bit-trade-one.co.jp/selfmadekb/softwaremanual/ （レイヤー設定）
- 国内: https://blog.janjan.net/2026/01/18/via-keymap-layer-view-app-vol-1-2/ （可視化）
- 海外: https://docs.qmk.fm/feature_layers （帰還不能、優先順位、TG/TO）
- 競合: https://usevia.app/design （配置編集・実機設定）
- 競合: https://docs.qmk.fm/newbs_building_firmware_configurator （編集・ファームウェア生成）

## 差別化仮説・操作
各層のキーを空白区切り、層ごとに改行して入力。TG(n), TO(n), TRNS, NO, K:名前を使用。高位の有効層から透過を解決し、幅優先探索と逆グラフ探索で到達状態・最短到達/帰還キー列・帰還不能状態・未到達層・通常出力の到達性を算出。仮想キー操作、問題/修正例、JSON保存を実装。サンプルは4到達状態中2帰還不能、TO(0)の追加後は0。競合の全機能は未確認で、独占的新規性は主張しない。無料公開と実ユーザーの問題再現率で需要検証する案。

## 制約・重複確認
固定ベース層0、追加層7以下、64キー以下、単独タップのみ。K:はアプリ独自の通常出力表記。MO/LT/OSL/DF、長押し・コンボ・マクロ・実機独自処理、実ファイルの自動取込は非対応。未対応トークンは拒否。USB書き込み・外部送信・永続保存・有料APIなし。専用ブランチ561項目の名前、関連README（KeyScope、CapLedger、CapShare等）、QMK/keymap/layer toggle/LayerExitのコミット検索を確認。索引移植案はFolioRelay/FolioShiftとの重複で棄却。キー配列の物理互換性・ショートカット競合とは別用途。全ソースの網羅比較は未実施。

## テスト
node test.cjs: 300生成グラフを独立Floyd-Warshall最短距離と照合、経路再実行、固定例・不正入力・8層64キー最大128状態、計7400アサーション合格。python test_browser.py: Chromiumで操作、問題/修正例、絞り込み、JSON実保存、入力変更時無効化、不正入力、390px幅、JS例外/外部HTTP要求0件。file URLは環境ポリシーにより拒否されたので同一HTMLをset_contentで検証。実機・他ブラウザ・通常出力最短経路の独立網羅検証は未実施。
