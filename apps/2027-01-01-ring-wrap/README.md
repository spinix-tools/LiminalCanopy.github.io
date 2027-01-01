# Ring Wrap — 残響折返し / 2027-01-01

`index.html` をブラウザで開く。ゲーム音楽、BGM、ループ素材制作者向け。1周＋自然減衰の16bit PCM WAVを取り込み、周期を指定し、複数周にまたがる余韻を全て先頭側へ折り返す。直接カットとの共通ゲインA/B試聴、ピークと追加余韻の可視化、必要時のみ−1 dBFSへの減衰、WAV保存。合成デモ付き。音源は利用権のあるもののみ、通信・登録・永続保存なし。

## 市場・差別化仮説
日本のSleepfreaksは残響処理、Cotorano Audioはゲーム音楽の残響折返しを解説。海外のLoopsmithはゲーム向けループ作成・試聴・実装を提供、REAPER Blogは手作業での定常ループ制作を解説。2027-01-01検索。差別化は周期を固定した任意長の余韻の多周折返しとクリッピング前のピーク監査、オフラインWAV出力を一体化すること。需要の定性的根拠であり、市場規模・購入意向・世界初は未証明。
- https://sleepfreaks-dtm.com/dtm-mix-technique/reverb-teq/
- https://bgm.cotorano.com/blog/intro-and-loop-game-music-structure/
- https://www.austinhaynesmusic.com/hear-the-loop
- https://www.youtube.com/watch?v=ahsbmzAqXUM

## モデルと制約
周期Nフレーム、有限長の入力xについて y[i]=sum(x[i+kN]) (k>=0、素材範囲内)。チャンネルごとに線形加算。最大周回数はceil(素材長/N)で、無音も含む構造上の最大。末尾余韻が十分に収録されていること、先頭が正しいループ開始点であることが前提。周期は秒から最近接フレームに丸める。モノ/ステレオ、PCM16、8–96 kHz、20MB以内。非線形・時変エフェクト、ループ点探索、波形の段差除去、メタデータ保存、聴感評価は対象外。補正オフで過大振幅はPCM出力時に飽和。試聴は両条件共通の安全ゲイン。出力WAVは量子化を伴う。

## 検証
`node test.cjs`: 500乱数条件を独立した位相別直接加算と照合、PCM往復誤差・5境界/異常条件合格。`python browser-test.py`: ChromiumでHTML直接読込、再生開始/停止、WAV実ダウンロード、ステレオPCM取り込み/出力、無効入力、390px幅、外部HTTP・JS例外なしを確認。合成デモ: 1秒周期、3秒素材、3周重なり、直接−3.16 dBFS、折返し+1.78 dBFS、補正後−1.00 dBFS（量子化前）。実聴、実DAW、他ブラウザ、最大負荷は未検証。専用ブランチ920項目名と関連README5件を確認。Tail Ledgerは残響エネルギー推定、Stem Seamは境界段差最適化、Ring Wrapは波形そのものの折返しと出力。全既存ソースの意味的重複比較は未実施。
