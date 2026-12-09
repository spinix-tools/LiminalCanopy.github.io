# FretRepeat / 音程の再測定ラボ
2026-12-09 / MVP / 単体HTML。index.htmlをブラウザで開く。架空のサンプル付き。登録、マイク、外部通信、永続保存なし。

## 対象・選定理由・差別化仮説
ギター・ベース奏者、修理技術者、楽器教室。国内では島村楽器がオクターブ調整と全ポジションの確認を説明し、PITCHがセント測定を提供。海外ではWaveTunerの有料フレットマップ、Lumitunerの測定記録がある。需要の定性的根拠であり、市場規模・支払意思は未確認。
- https://history.gt/electric/about/index.html
- https://raito.studio/ja/pitch/
- https://wavearc.si/en/wavetuner
- https://tune.lumituner.com/
差別化：チューナーの代替ではなく、手持ちのチューナーの測定値を反復・前後比較する。開放弦の変動と読み値誤差を明示して改善・悪化・未決を区別する。競合の全機能との比較は未実施。
重複確認：専用ブランチ552項目の名称、fret/intonation/guitar intonationのコミット検索、CapoRoute・ChordWitnessのREADMEと会話履歴を確認。直接の重複なし。全コードは未比較。

## 使用法・制限
同一音律・基準ピッチで各期待音名からのセント差を測定。A/B（調整前後）,弦番号,フレット,開放前,押弦,開放後の形式で1行ずつ入力（最大2000行）。比較、区間図、許容差判定、JSON保存。押弦時の開放弦相当ずれが前後値の間にあることを仮定し、各読み値±uを含める。反復の区間包絡は統計的信頼区間ではない。実機診断・原因特定・修理指示・未測定箇所の保証はしない。

## テスト
node test.cjs: 独立端点列挙500/500、サンプル、境界、2000行、不正入力8件合格。
python test_browser.py: Chromium（Playwright、/usr/bin/chromium）で同一HTMLを直接読み込み、操作・JSON実ダウンロード・旧結果無効化・不正入力・初期化・390px幅を検査。JS例外・HTTP要求0。file URL、他ブラウザ、実機測定、実需要は未検証。
