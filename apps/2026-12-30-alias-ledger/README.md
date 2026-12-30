# Alias Ledger — 折り返し倍音台帳
2026-12-30 / MVP 1.0。index.html をブラウザで開く。外部依存・登録・録音・追加APIなし。

## 対象・選定理由・差別化仮説
DTM制作者、シンセ音源開発者、音響教育者。国内のFrieve Digital Sampling Visualizerは波形・再構成の体験、g200kgのDTM用語辞典はシンセの折り返し問題を説明。海外のMcGill Digital Audio Workbench、mmmt-tools Virtual Analog & Aliasingは可視化や試聴を提供する。隣接需要の手掛かりであり、利用者数・支払意思・市場規模は未確認。差別化仮説は、元倍音の次数から出力周波数への来歴、位相符号、帯域内成分との衝突、相殺込みの残差をレート別に監査しCSVで比較できること。競合全機能や世界初の主張ではない。
- 国内: https://frieve-a.github.io/sound_toolbox/digital_sampling_visualizer/ ; https://www.g200kg.com/jp/docs/dic/alias.html
- 海外: https://idmil.github.io/DigitalAudioWorkbench/ ; https://mmmt-tools.com/synth-virtualanalog

## 操作・モデル
基音50–3500整数Hz、最大1–128次、鋸歯状・矩形・三角の有限正弦級数、仮想8/16/22.05/44.1/48 kHz。元周波数をレートで剰余化し、Nyquist超の剰余を反射して振幅符号を反転。DC・Nyquistに一致する位相0の正弦は消失。同一周波数の振幅を符号付きで加算。残差RMS/帯域内RMS、衝突数、必要最低整数レート、各次数、レート比較、CSVを表示。初期例1000Hz・16kHz・32次鋸歯状: 残差比16.05%、衝突7、折返し21次、消失4次。帯域制限、折返し込み、残差のみを共通ゲインで1.5秒試聴。端末Nyquist以上の成分は試聴から除外する。実音源の測定、実フィルタ・PolyBLEP・非線形処理、聴感や等ラウドネス、無限級数は対象外。保護楽曲・録音不使用。

## 検証・重複監査
node test.cjs: 185/185ケース合格（180条件×20サンプル点の直接正弦級数照合、固定・異常5件）。python browser_test.py: ChromiumでHTML直接注入、初期値、系列変更、異常入力、初期化、CSV33行、3試聴モードの開始・停止/終了、390px幅、JS例外・HTTP(S)要求なしを確認。実聴・他ブラウザ・最大負荷・教育効果は未検証。既存apps 872項目名と関連READMEを確認。Mask Witnessとの重複を避け当初のマスキング案を棄却。Crossfoldはステムのモノ合算、本作はサンプリングによる倍音の折返し。全既存ソースの網羅比較は未実施。直接Git通信はDNS失敗、GitHub連携で専用ブランチに保存を試行。
