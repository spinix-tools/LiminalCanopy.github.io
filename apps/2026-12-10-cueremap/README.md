# CueRemap — DMX値移行監査
2026-12-10 · MVP · 単体HTML、登録・通信なし。index.html をブラウザで開く。

## 対象・選定理由・競合
舞台照明担当者、ライブハウス、レンタル機材担当者。灯体・モード交換で、同じスロットの値が別属性を操作する可能性がある。日本語資料と海外の灯体交換機能は実務需要の傍証。利用者数・検索量・支払意思は未検証。
- 日本: [Panasonic](https://www2.panasonic.biz/jp/cec/LF/manual/ChangeLightsToFixturetypes.html) の属性とDMX割付、[SoundSwitch](https://support.soundswitch.com/ja-JP/support/solutions/articles/69000844507-%E3%83%95%E3%82%A3%E3%82%AF%E3%82%B9%E3%83%81%E3%83%A3%E3%83%BC%E3%81%AE%E4%BD%9C%E6%88%90%E4%BE%8B%EF%BC%9A-rgb%E3%83%91%E3%83%BC%E3%82%AB%E3%83%B3%E3%83%A9%E3%82%A4%E3%83%88%E3%81%AE%E3%83%95%E3%82%A3%E3%82%AF%E3%82%B9%E3%83%81%E3%83%A3%E3%83%BC%E3%81%AE%E4%BD%9C%E6%88%90) のプロファイル作成。
- 海外: [Avolites](https://manual.avolites.com/docs/next/patching/changing-the-patch/) は灯体交換・属性マッピング、[DMXDesktop](https://www.dmxdesktop.com/knowledgebase/profile-builder) はプロファイル編集、[FixtureBridge](https://infotechlab.app.br/fixturebridge/en/) は形式間変換とチャンネル比較を提供。
- 差別化仮説: 卓やプロファイルファイル形式から独立し、旧キューの生バイト流用と属性単位再符号化を数値比較する。新規属性は未決定として残す。無料の変更前検算から専門検索流入を狙う。競合全機能の調査・独占性・市場規模は未検証。
- 重複検査: apps 587項目名と関連READMEを確認。RollHandoffと重複するラベル案は棄却。PatchKeepはDMX開始アドレスの移動最小化、本作は灯体内の値・ビット幅・方向の移行監査。全ソースは未照合。

## 操作・モデル
旧/新プロファイル各行を ID,coarse,fine(なし0),方向(+/-) で入力。キュー行は ID,byte1,byte2,...。IDが等しい連続線形属性だけ対応。8bit=0..255、16bit=0..65535（coarse*256+fine）、逆方向は最大値から減算。旧値の正規化比率を新ビット幅へ最近接丸め。旧のみ・新のみ・未定義位置を報告し、新規/未定義値をnullで残す。誤差はpp。各64属性・512スロット・100キュー、JSON保存。架空3キューで流用最大100pp、再符号化最大0.194pp。実際の光量・角度・色域・反応曲線・離散機能・制御チャンネル・キュー追跡・アドレス割当・卓形式の取込は対象外。実機制御や安全保証ではない。属性IDと方向・対応する物理範囲は使用者が確認すること。

## テスト（実行済み）
- node test.cjs: 600参照ケース、固定サンプル、11不正入力、比較不能2件、64属性/512スロット/100キュー合格。
- python test_browser.py: ChromiumでHTML直接読込、キュー選択、JSON実ダウンロード、入力変更時の無効化、不正入力、比較不能、初期化、390px幅、JS例外/外部HTTP要求0件。スクリーンショットはローカル配布ZIPに収録。file URL、他ブラウザ、実機・実データ未検証。
- アプリは依存なし。テストのみNode.jsとPython Playwright/Chromium。追加API課金・入力の外部送信・保存なし（手動JSON出力を除く）。
