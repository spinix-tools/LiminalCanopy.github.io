# Bounce Dither — 再量子化の世代監査
2027-01-01 / MVP v1.0. `index.html` をブラウザで開く。インストール・登録・ネット接続不要。

## 対象・市場・差別化
DTM制作者、マスタリング学習者、音響講師。日本のArchitekton Audioは量子化誤差とディザを解説し、BenriLabはコーデック比較・差分試聴を提供する。海外のToolSorcerer、AudioWrench、Reytoolには単回量子化やディザ比較の競合がある。需要の傍証であって市場規模・支払意思・ヒットは未検証。今回の差別化仮説は、同一の元信号を複数世代書き出したときの誤差蓄積を、最終のみ量子化／全世代TPDF／中間PCMディザなし・最終TPDF／全世代ディザなしの4経路で比較すること。
- https://architekton-audio.com/quantization/
- https://benrilab.com/app/audio-codec-comparison/
- https://www.toolsorcerer.com/audio_bit_depth_dither_lab
- https://audiowrench.com/tools/bit-depth-converter
- https://reytool.com/audio-dither-noise-shaping-lab/

## 操作・モデル
4/8/12/16 bit、1〜12世代、減衰1倍・1/2倍・1/4倍、入力レベル、3種の合成信号、再現可能な乱数シードを選択して再計算。中間PCM世代は減衰→丸め量子化（TPDFは独立一様乱数2個の差を1 LSB単位で加算）→逆ゲイン。最終世代は減衰なし。浮動小数の経路は中間の可逆処理を省略。世代別誤差RMS、最終誤差と元信号のPearson相関、丸め後の範囲超過数を比較。試聴はピーク0.15以下、差分音は最大20 dB増幅。WAVは24 kHzモノラルPCM16容器（低ビット深度の量子化値も正確に保持）、CSVは全経路・世代。

## 検証と限界
`node test.cjs`: 192条件（4ビット深度×4世代数×3減衰×4シード）と3追加条件、計195/195合格。量子化格子、誤差RMS、最終経路参照計算、再現性、無音、WAV、異常入力。初回に負のゼロの不一致を修正。VM版は時間超過したため通常の関数評価へ変更し、生成条件の信号長を512サンプルに短縮。`python test_browser.py`: ChromiumのHTML直接読み込みで再計算、旧結果無効化、異常入力、試聴開始停止、WAV/CSV実保存と内容、390px幅、JS例外・HTTP要求0件を確認。初期設定の最終誤差dBFS: final -48.22 / every -34.99 / mixed -45.35 / none -48.48。実聴、実DAW、実素材、他ブラウザ、知覚上の品質は未検証。誤差RMSや相関だけで聴感の優劣は決められない。ノイズシェーピング、SRC、実音源読込なし。専用ブランチ929項目名とDitherLedger READMEを確認（天体写真用）。全既存コードとの非重複は未保証。既存録音・個人情報不要、外部APIや有料サービスなし。
