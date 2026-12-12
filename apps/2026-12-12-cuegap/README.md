# CueGap — 音声ガイド配置 / Audio description slot planner
2026-12-12 · MVP · index.html をブラウザで開く（ビルド不要）。

## 対象・選定理由
映像の音声ガイド制作者、教育動画・広報担当、小規模制作会社。日本のNPO MASCは書き起こし・台本・監修・当事者確認を含む制作工程を紹介。デジタル庁は2026-06-01改定の広報向けアクセシビリティガイドを掲載。海外のRescribe (UIST 2020) は台詞間の限られた時間に解説を収める難しさを報告している。これらは課題の存在を示すが、市場規模・支払意思・利用実績の検証ではない。

## 競合・差別化仮説
- NPO MASC（国内制作サービス） https://www.npo-masc.org/production
- デジタル庁（国内需要の背景） https://www.digital.go.jp/resources/standard_guidelines
- Rescribe（自動短縮・配置支援） https://machinelearning.apple.com/research/rescribe-authoring-and-automatically-editing-audio-descriptions
- Microsoft AI Audio Descriptions（動画解析・編集・音声生成） https://github.com/microsoft/ai-audio-descriptions
- Dubformer Studio（自動・手動台本、音声生成） https://changelog.dubformer.ai/help/articles/9719078-audio-description

既存技術と重なるが、映像をアップロードせず、人が定めた保護区間・候補の時刻窓・実測長・優先度から、台本順を保存した最適配置と未採用理由を明示する軽量な事前監査に特化。日本語検索と英語圏の制作工程への組み込みが流入仮説。需要検証は未実施。

## 使い方・仕様
保護区間は `開始,終了`、候補は `最早開始,最遅終了,長さ,優先度,台本`。空行可。秒は0.1秒刻み、映像長3600秒以下、保護区間200件・候補40件まで。半開区間、保護区間の前後余白を統合し、候補は入力順・分割不可。優先度合計を最大化、同点なら配置数を最大化。各スコアで最早終了状態だけ保持する動的計画法。後続候補の可能性は早い終了時刻で劣化しない。JSONの時間単位は0.1秒。入力変更後は再計算が必要。

サンプル：全4候補は単独配置可能だが同時には不可。最適計画は3件・優先度20/23。余白1秒では2件。音声・重要度の自動判定、読み上げ、動画編集、規格適合性は対象外。入力は端末内のみ。外部API、分析通信、登録機能なし。

## テスト（実行済み）
- `node test.cjs`：独立した全開始時刻列挙300件、異常入力7件、サンプル、最大規模合格。
- `python test_browser.py`：Chromiumでサンプル、余白変更、旧結果無効化、JSONダウンロード、異常入力、HTML非実行、390px幅、JS例外・HTTP要求なしを確認。PlaywrightとChromiumはテストのみ必要。実映像・支援技術・他ブラウザは未検証。
- 重複確認：過去の会話の案とは異なる。対象リポジトリの audio description / narration / CueGap / caption / GapCue のコミット検索は各0件。apps一覧取得失敗のため全既存作品の照合は未完了。
