# Crest Weaver — 倍音位相によるピーク低減
2026-12-31 / MVP 1.0。index.htmlをブラウザで開く。外部依存・登録・通信なし。自作の合成音のみ。

## 対象・選定理由・差別化仮説
DTM制作者、ウェーブテーブル音源制作者、音響教育者。国内のデジマートはSerumの倍音編集・単周期波形を紹介し、makou's peepholeは成分位相調整の手間を指摘。海外ではCMUの教材が単周期テーブルの扱いを解説し、マルチサインのクレストファクター最小化研究も存在する。振幅スペクトル固定でピークを減らす位相探索、等RMS比較、単周期WAV/位相CSV出力を一体化する差別化仮説。市場規模・有料需要・競合全機能は未検証。
- https://www.digimart.net/magazine/article/2020113004108.html
- https://www.makou.com/phase-adjustment-between-multiple-oscillators/
- https://www.cs.cmu.edu/~15322/book/ch03/04.html
- https://pubmed.ncbi.nlm.nih.gov/25832418/

## モデル・操作
1〜16次の振幅0〜100（全ゼロ不可）を入力し探索。cosの加算波形、振幅固定、位相22.5度刻み、3初期値・4巡の座標降下、512点で候補探索、8192点で最終比較（元の全位相0も候補）。RMS=sqrt(sum(a²)/2)。連続波形のピーク上界は8192点の最大絶対値に sum(a*k²)*(2π/8192)²/8 を加える（理想実数演算の線形補間誤差上界）。初期例8等振幅: CF 4.000→1.659、標本ピーク低減7.65dB。A/Bは共通ゲイン、220Hz・2秒のフェード付き試聴、2048点単周期PCM16 mono WAV（48kHz）、位相CSV。量子化前のスペクトル/RMSが同一であり聴感同一は保証しない。大域最適、実機のTrue Peak・非線形処理、音源別インポート互換性は未検証。

## 検証・重複
node test.cjs: 80生成条件（DFT振幅、RMS、密標本ピーク上界、WAV）と固定10検査に合格。python browser_test.py: ChromiumでHTML直接注入、A/B音声再生開始・停止、WAV/CSV実ダウンロード、入力無効化、プリセット、390px幅、HTTP/JS例外ゼロを確認。実聴、他ブラウザ、実機読込、利用者評価は未検証。専用ブランチ892項目名と関連README8件を確認。FM FingerprintはFM設定の逆探索、本作は振幅固定の加算合成位相探索。ペダル同時発音数案はVoice Tail Budget等との近接のため見送り。全コードの網羅比較は未実施。直接Git通信はDNSエラーのためGitHub連携で保存を試行。
