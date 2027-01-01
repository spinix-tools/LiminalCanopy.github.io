# Latch Lens — ペダル選択性ラボ
2027-01-01 / MVP v1.0。index.html をブラウザで開く。外部依存なし。

## 対象・選定理由・差別化仮説
ピアノ作編曲家、DTM制作者、ペダリング学習者。国内ではSONICWIREがCC64の和音交代時の濁りを解説、g200kgがCC66の選択保持、CASIOがペダルのMIDI送信を説明。海外ではKey Viewが保持音を表示、miditoolがCC64編集と転写修復、midivizがCC64自動生成を提供。今回は各音の目標消音時刻を入力し、CC64とCC66を各一回だけ使う条件で、最適な踏み込み・解除時刻を同じ損失尺度で比較する。既存DAW・実機操作の補助として訴求する仮説。市場規模・支払意思・競合全機能は未確認。
- https://sonicwire.com/news/blog/2023/09/dtm_piano
- https://www.g200kg.com/jp/docs/dic/sostenutopedal.html
- https://www.casio.com/jp/support/electronic-musical-instruments/faq/article/00/12/46/48/
- https://usecreativeflowtools.com/help/key-view/pedal-test/
- https://github.com/mmontag/miditool
- https://zz85.github.io/midiviz/pedal/

## 操作・モデル
1行に音高,打鍵,離鍵,目標消音（整数ステップ、1/4拍）。最大32音、0〜64ステップ、音高重複禁止。CC64は踏んでいる間の離鍵を保持、CC66は踏んだ瞬間の押鍵音のみ保持。同時刻の処理順は打鍵→ペダル→離鍵。ペダルなしも候補とし、0〜最大目標までの整数区間を全探索。不足ステップ＋重み×超過ステップを最小化。同点なら短いペダル区間、さらに同点なら最初の探索候補。最大目標以後に解除しても損失は改善しない。初期例の損失はなし10、CC64 7、CC66 0。比較図、三角波による目標・結果の試聴、CSV出力。CSVは操作計画でありMIDIファイルではない。

## 検証・制約
node test.cjs: 400最適化条件、38,794区間を独立イベントシミュレーションと照合、異常入力7件と初期例を検証。python test_browser.py: ChromiumにHTML直接読み込み、入力・表示切替・音声スケジュール/停止・CSVダウンロード・不正入力・リセット・390px幅・ページ例外/外部HTTP要求ゼロを確認。実聴、実ピアノ、DAW、他ブラウザ、教育効果は未検証。半ペダル、実際の減衰・共鳴、複数操作、同音再打鍵、MIDI入出力、複数チャンネル非対応。試聴は音長モデルであり実機音色の再現ではない。
既存apps 927項目名と関連README 8件を確認。PedalProofは末尾残留監査、Pedal CartographerはCC64列最適化、Pedal Windowはハープの時間窓。全ソースの網羅比較は未実施。サンプルは自作の音符列。外部通信・録音・登録・追加課金なし。
