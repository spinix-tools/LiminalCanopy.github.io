# MorseWindow / CW練習音の尺設計
2026-12-03 · MVP · 日本語UI · 単独HTML

**対象・選定理由:** アマチュア無線のCW学習者・講師、音声教材制作者。国内の[MorseLink](https://morse-link.com/)は速度調整付き練習と有料プランを提供。海外の[CW Academy](https://cwops.org/wp-content/uploads/2025/04/Fundamental-Curriculum-v1.13.htm)は文字速度と実効速度を分けた時間指定の練習を採用。[DMBI](https://dmbreault.com/cw-speed-calculator.html)はPARIS基準の間隔計算、[Morse Code World](https://morsecode.world/international/trainer/trainer.html)は練習音生成を提供。需要の定性的根拠であり、市場規模・支払意思は未検証。

**差別化仮説:** 速度から時間を求めるだけでなく、任意の欧文練習文・固定文字速度・希望尺から文字間と単語間を逆算し、ぴったりの長さのWAVを出力する。講座の時間枠に合わせる用途。競合に同機能がないとの断定はしない。専用ブランチ403ディレクトリ名を確認し、両面印刷案は既存DuplexGauge/Deltaと重複するため不採用。音声ループ案も既存LoopGauge/Portと重複するため不採用。全ソース照合は未実施。

**操作:** index.htmlをブラウザで開く。A–Z、0–9、空白（160文字以下）、文字速度5〜40 WPM、目標尺0.1〜180秒、400〜900Hzを指定。文字内の短点・長点・間隔は固定、文字間と単語間を3:7で延長。開始音から最後の音の終端までの時間を計算し、試聴・WAV・JSON保存。通常間隔より短い尺は拒否。単一文字の場合は通常尺のみ可。外部依存・通信・録音・無線送信なし。

**テスト:** `node test.cjs` は250合成ケースで時間・間隔・WAVヘッダー・無音境界を検証、PARIS基準例・不正入力7件も合格。`python test_browser.py` はChromiumで生成・音声メタデータ・実ダウンロード・無効化・不成立・リセット・390px幅を検証。JS例外/HTTP要求0件。HTMLインライン読み込みで検証。初期例は通常7.380秒→20.000秒、20 WPMの文字速度を維持、PARIS換算7.41 WPM。16kHz/16bit/mono、端点丸め誤差は半サンプル以内（理論上）。実音の聴取品質・学習効果・実機送信・他ブラウザ・和文・市場規模は未検証。固定尺を優先するため、PARIS換算実効速度は実際の素材の語数/分とは異なる。
