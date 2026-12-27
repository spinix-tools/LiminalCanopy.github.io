# Take Grid — サンプル録音監査 / MVP 1.0
2026-12-28。`index.html` をブラウザで開く。登録・外部依存・外部通信・永続保存なし。

## 対象・選定理由・差別化仮説
自作Kontakt/Decent Sampler音源の制作者、効果音作家、小規模録音スタジオ。国内の制作解説と販売例（下記）は奏法・ベロシティ・ラウンドロビンを組み合わせた録音作業の実在を示す。海外のDecent Samplerはファイル名からマッピング、SampleRobotは自動録音・マッピングを提供。録音前に決めた枠と実際のファイル名を独立照合して、不足・重複・計画外を分離し、再録音用リストを出すことが差別化仮説。競合の全機能、市場規模、支払意思は未検証。

- 国内: https://store.miroc.co.jp/magazine/paradise/segawa_shoten_37
- 国内販売例: https://booth.pm/ja/items/3368884
- 海外: https://decentsampler-developers-guide.readthedocs.io/en/latest/the-preset-editor.html
- 海外: https://samplerobot.com/pages/samplerobot
- 海外の連携動向（2026-08-29）: https://samplerobot.com/blogs/news/samplerobot-7-goes-decent-sampler

## 機能と制約
奏法・MIDIノート・ベロシティ・RR数の直積（最大4096枠）を、最大10000件のファイル名と比較。`hit_n60_v40_rr1.wav` 形式。大文字小文字と先頭ゼロは同一枠。複数候補を重複枠として扱い、欠損CSVと監査JSONを出力。CSVの拡張子は再録音用の便宜的なwav。ファイル選択時も名前のみ参照。音声内容、実ファイル存在、音程、録音品質、サンプラー内での発音、意図的な複数マイク、奏法ごとの異なる計画は検証しない。個人名を入力しないこと。

## 検証
`node test.cjs`: 313/313合格（生成した個数との照合300、固定・不正入力・上限13）。Chromium (390px)で初期例24枠/一意20/不足3/重複1、絞り込み、CSV/JSONダウンロード、ファイル選択、結果無効化、不正入力、復元、横溢れなし、JS例外・HTTP通信なしを確認。file URLは環境ポリシーで拒否され、HTML直接挿入で検証。実録音・他ブラウザ未検証。

## 重複確認
会話内の直近7案とは対象・機能が異なる。GitHub既定ブランチの round robin / velocity layer / sampler 検索は各0件。専用ブランチの全一覧取得は失敗したため、全過去案との重複排除は未完了。
