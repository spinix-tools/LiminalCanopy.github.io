# PatchHold / DMX再パッチ計画
2026-12-14 | v1.0

## 目的・市場
小劇場、学校の舞台照明、ライブハウス、レンタル機材担当者向け。器具交換やDMXモード変更後、既存アドレスをできるだけ維持して重複を解消する。
- 日本: [Panasonic 舞台照明](https://www2.panasonic.biz/jp/lighting/plam/manual/plan/stage/) は多ch灯体の実務を説明。[サウンドハウス](https://www.soundhouse.co.jp/material/dmx/) は灯体・卓のアドレス照合を説明。
- 海外: [QLC+](https://docs.qlcplus.org/v5/fixtures-and-functions/fixture-browser) は空き位置提案・重複警告、[ETC](https://www.etcconnect.com/webdocs/controls/mosaicdesigner/Content/Help/Reference/patch/patch.htm) はドラッグ移動・競合解除。[Babylon Labs](https://babylonlabs.tech/tools/dmx-address-calculator) は順次割付とCSV出力。日本語の[Stack Online Tools](https://stackonlinetools.com/ja/calculators/dmx-universe-patch) は重複・空き枠検査。
- 差別化仮説: 固定アドレスを守り、行順を維持する条件で、変更灯体数→開始差の絶対値合計を厳密最小化する独立ツール。競合の全機能・市場規模・支払意思は未検証。
- 重複調査: 既存appsの678名称を確認。DMX・照明 アドレス・PatchHoldのコミット検索各0件。全コード比較は未実施。

## 使用方法
index.htmlをブラウザで開く。1行ずつ「名前,開始,幅,固定(0/1)」を入力し計算。行順が希望するアドレス順。最大100行、1〜512ch。変更リスト、占有図、JSONを出力。不成立も表示する。外部通信・API・登録不要。
DPは各灯体の終了アドレスごとの最小コストを保持し、前行のprefix minimumを利用。変更1件の重みを全移動量の最大値より大きくするため辞書式最適化となる。時間・空間O(n×512)。例では重複9ch→0、変更3灯体、開始差合計13ch。

## テスト・制限
- `node test.cjs`: 独立全列挙1000ケース、固定例5、異常入力7合格。初回はサンプルの期待値9を誤記し、手計算で13に訂正して再試験。
- `python test_browser.py` (Playwright/Chromium): 画面、JSONダウンロード、旧結果無効化、不成立、異常値、HTML文字列、390px幅を検査。JS例外・外部HTTP要求0。環境のfile URL制限のためHTML直接ロード。
- 単一ユニバース、連続ch、順序固定、固定灯体は動かさない。任意順序・共有アドレス・複数パッチ点・実際の変更手順・実機・既存ショーファイルの互換性は対象外。変更前後の機器設定と卓の照合が必要。制御・電源・安全を保証しない。
