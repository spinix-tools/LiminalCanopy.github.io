# Velocity Bridge — MIDI鍵盤のタッチ補正比較
2026-12-29 / MVP v1.0。index.html をブラウザで開く。外部依存・登録・通信なし。

## 対象・選定理由・差別化仮説
複数のMIDI鍵盤を使うDTM制作者、鍵盤奏者、音源開発者。国内のPianoteq補正ガイド、海外のVelCal・Abletonには既に補正機能がある。2026年のMIDI Association/AMEI Piano Profileにも速度照合の開発ツールが紹介される。補正の需要を示す定性的資料で、売上・支払意思は未調査。特定音源への補正や鍵盤内の個別キー補正ではなく、2台の対応打鍵から単調LUTを作り、別の打鍵で誤差を検証して採否を判断する、DAW非依存の補助ツールを仮説とした。競合全機能の独自性は未検証。
- 国内: https://support.minet.jp/portal/ja/kb/articles/pianoteq-keyboard-calibration-assistant ; https://booth.pm/ja/items/9045265
- 海外: https://github.com/SH4DOWSIX/VelCal ; https://www.ableton.com/en/manual/live-midi-effect-reference/ ; https://midi.org/midi-association-and-amei-release-the-piano-profile-and-implementation-guide
- 重複: 専用ブランチapps一覧、Layer Guard（サンプル層維持）、Bend Census（チャンネル割当）、Band Ladder（EQ聴取）等のREADMEを確認。全コード比較は未実施。

## 操作・モデル
A=基準、B=補正対象。対応する打鍵を同じ順番で学習・検証欄に入力（各最大2000、学習4ペア以上、Bに異なる値2種類以上）。Web MIDI対応環境では許可後に選択入力から正のNote Onを追記できる。重複Bを重み付き集約、PAVAで単調非減少の最小二乗回帰、観測点間を線形補間・整数丸め、範囲外は端点固定。0は0のまま。検証データは学習に使わず、MAEとペア別誤差差・範囲外件数を提示。128値のCSVを保存（DAW直接読込・自動ルーティングなし）。サンプルは合成数値で17.40→0.60。実機性能ではない。実際の力・音量・音色の同等性は保証しない。学習と検証で別の打鍵を使うことはユーザーが管理する。MIDI値は一時メモリのみ、録音・外部送信・個人情報収集なし。

## テスト（実施済み）
`node test.cjs` 313件合格（独立した連続区間分割の全列挙との比較300件、境界・異常・合成例13件）。初回は合成例の期待値を手計算と照合し訂正。`python test_browser.py` ChromiumのHTML直接注入で初期結果、CSV実ダウンロード、異常入力、リセット、検証なし、390px横溢れなし、JS例外・HTTP通信ゼロを確認。file://遷移は管理制限。Web MIDI実機、他ブラウザ、DAW適用、実演奏・市場効果は未検証。
