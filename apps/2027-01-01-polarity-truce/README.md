# Polarity Truce — 固定極性の最悪区間最適化
2027-01-01 / MVP 1.0。index.html をブラウザで開く。登録・外部通信・追加APIなし。

対象: マルチマイク録音、ドラム録音、DTMミックス、音響教育。国内Rock oNのAuto-Align 2紹介とMonoCheck紹介、海外Sound Radix Auto-Align 2（2026-12-29 v2.2.3）は位相・極性調整の既存需要を示す定性的根拠。差別化仮説: 時間補正や周波数別補正をせず、反転禁止チャンネル・反転数上限のもと、全区間共通の極性を全列挙して最悪区間のエネルギー比を最大化し、全予算の結果を比較。利用者数・売上・競合の全機能・独自性は未検証。
- https://www.miroc.co.jp/product_info/sound-radix_auto-align-2/
- https://projectofnapskint.com/monocheck/
- https://www.soundradix.com/products/auto-align/

使用: 合成デモまたは利用権のある同期済みモノPCM16 RIFF WAV 2〜8本（8〜48kHz、同じ長さ・レート、30秒以下、合計24MiB以下）。等分区間ごとにGram行列Gを計算し、符号ベクトルsについて s^T G s / trace(G) を評価。最大単独エネルギーの−30dB未満を除外。最悪値→平均→反転数少→マスク順（数値許容1e-10）。dB表示下限−120。試聴は共通ゲイン0.3/N、CSV出力。合成例は最悪−16.53→+0.37dB、Mic Bのみ反転。比率は単独エネルギー総和基準なので0dB超も可能。音質・物理的極性・位相補正・同期・ラウドネス・実機は保証しない。

検証: node test.cjs 300生成条件の1499予算比較を直接波形合算と照合、固定5件合格。python test_browser.py Chromium HTML直接読込でデモ、予算変更、再生開始停止、CSV実ダウンロード、合成PCM WAV入力、権利チェック解除、390px、HTTP通信・JS例外なし。実聴・他ブラウザ・最大サイズ未検証。専用ブランチ916項目名・関連README11件を確認。Mono DeltaはA/B差、Crossfoldは交差項分解、MonoMarginは左右配合、Stem Witnessは基準とのヌル差。全ソース網羅比較ではない。入力は端末内処理のみ。既存楽曲・録音不使用。
